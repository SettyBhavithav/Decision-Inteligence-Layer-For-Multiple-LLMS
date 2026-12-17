"""Heterogeneous extension: a DIFFERENT model reviews the worker model's answer.

For every item and every (worker, reviewer) pair below, the reviewer gets exactly the same review
prompt as in the homogeneous study (tasks.review_msgs), but with the WORKER's chain-of-thought answer.
Everything else (worker answer, 5 self-consistency samples, retry) is reused unchanged from the
homogeneous run, so the only thing that differs between homogeneous and heterogeneous DILS is
who reviews. analysis replays the same DILS policy with the reviewer swapped.

Worker answers are read from the call cache (logs/calls/<worker>.jsonl); this script never calls
the worker. It can therefore run while the main run is still going: it reviews whatever worker
answers exist, waits, and picks up new ones until every item is covered.

Pairs (each model is worker once and reviewer once, every pair crosses companies):
  nemotron-3.5-lightning-30b <- minimax-m3.1-flash
  minimax-m3.1-flash         <- nemotron-3-ultra
  nemotron-3-ultra           <- step-5-preview
  step-5-preview             <- nemotron-3.5-lightning-30b
MiniMax is throttled by NVIDIA, so the pair where it reviews start only after the
main run has finished (full_log.txt contains "ALL FINISHED"), to avoid slowing the main run.

Output: logs/hetero/<worker>__<reviewer>.jsonl, one line per item: dataset, id, review call key,
verdict, reviewer's corrected answer, whether that answer is correct, call cost. Review calls are
cached in logs/calls/<reviewer>.jsonl like every other call.

Usage: python src/collect_hetero.py            (loops until done)
       python src/collect_hetero.py --once     (one round, for testing)
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import llm  # noqa: E402
import tasks as T  # noqa: E402

ROOT = llm.ROOT
OUT = ROOT / "logs" / "hetero"
PAIRS = [("minimax-m3.1-flash", "nemotron-3-ultra"),
         ("step-5-preview", "nemotron-3.5-lightning-30b"),
         ("nemotron-3.5-lightning-30b", "minimax-m3.1-flash"),
         ("nemotron-3-ultra", "step-5-preview")]
THROTTLED = {"minimax-m3.1-flash"}
MAIN_LOG = ROOT / "full_log.txt"


def main_finished():
    try:
        return "ALL FINISHED" in MAIN_LOG.read_text(encoding="utf8", errors="ignore")
    except FileNotFoundError:
        return False


def worker_cot(model):
    """key -> text of every successful cached call of the worker model (fresh read each round)."""
    out = {}
    f = llm.LOG_DIR / f"{model}.jsonl"
    if f.exists():
        for line in open(f, encoding="utf8"):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not r.get("error"):
                out[r["key"]] = (r["text"], r.get("finish_reason"))
    return out


def done_ids(path):
    s = set()
    if path.exists():
        for line in open(path, encoding="utf8"):
            try:
                r = json.loads(line)
                s.add((r["dataset"], r["id"]))
            except (json.JSONDecodeError, KeyError):
                pass
    return s


def review_one(worker, reviewer, ds, it, cand):
    rec = llm.chat(reviewer, T.review_msgs(ds, it, cand), temperature=0.0, max_tokens=4096, sample=0,
                   tag=f"hetero:{worker}:{ds}:{it['id']}:review")
    if rec.get("error"):
        return None  # not written, so the next round retries it
    verdict = T.review_verdict(rec["text"])
    fix = T.extract(ds, rec["text"], it) if verdict == "incorrect" else None
    return dict(worker=worker, reviewer=reviewer, dataset=ds, id=it["id"], split=it["split"],
                review_key=rec["key"], verdict=verdict, has_fix=fix is not None,
                fix=(fix if ds != "humaneval" else None),
                fix_correct=(T.score(ds, it, fix) if fix is not None else 0),
                call=dict(pt=rec.get("prompt_tokens") or 0, ct=rec.get("completion_tokens") or 0,
                          lat=rec.get("latency_s") or 0.0, provider=rec.get("provider")))


def one_round(items, workers):
    OUT.mkdir(parents=True, exist_ok=True)
    finished_main = main_finished()
    jobs, remaining = [], 0
    for w, r in PAIRS:
        path = OUT / f"{w}__{r}.jsonl"
        have = done_ids(path)
        if r in THROTTLED and not finished_main:
            remaining += sum(1 for ds, it in items if (ds, it["id"]) not in have)
            continue
        cots = worker_cot(w)
        for ds, it in items:
            if (ds, it["id"]) in have:
                continue
            key = llm._key(w, T.cot_msgs(ds, it), 0.0, 4096, 0)
            big = llm._key(w, T.cot_msgs(ds, it), 0.0, 16384, 0)  # same rule as collect.py: empty/cut -> 16k answer
            if key not in cots:
                remaining += 1  # worker has not answered this item yet
                continue
            text, fin = cots[key]
            if not text.strip() or fin == "length":
                if big not in cots:
                    remaining += 1  # waiting for the 16k re-ask from the main run
                    continue
                text = cots[big][0]
            jobs.append((w, r, ds, it, text, path))
    n_ok = 0
    if jobs:
        with cf.ThreadPoolExecutor(workers) as ex:
            futs = {ex.submit(review_one, w, r, ds, it, c): p for w, r, ds, it, c, p in jobs}
            for f in cf.as_completed(futs):
                res = f.result()
                if res is None:
                    remaining += 1
                    continue
                with llm._lock:
                    with open(futs[f], "a", encoding="utf8") as fh:
                        fh.write(json.dumps(res, ensure_ascii=False) + "\n")
                n_ok += 1
    return len(jobs), n_ok, remaining


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--workers", type=int, default=24)
    ap.add_argument("--rpm", type=float, default=20,
                    help="requests/min per key for THIS process (the main run uses 35; together they stay under NVIDIA's limit)")
    a = ap.parse_args()
    llm._rpm["nvidia"] = a.rpm
    items = [(ds, it) for ds in T.DATASETS for it in T.load(ds)]
    print(f"heterogeneous reviews: {len(PAIRS)} pairs x {len(items)} items, {a.rpm:.0f} req/min per key", flush=True)
    while True:
        t0 = time.strftime("%H:%M:%S")
        n_jobs, n_ok, remaining = one_round(items, a.workers)
        prog = ", ".join(f"{w}<-{r} {len(done_ids(OUT / f'{w}__{r}.jsonl'))}" for w, r in PAIRS)
        print(f"{t0} round: {n_ok}/{n_jobs} reviews written, {remaining} still waiting | {prog}", flush=True)
        if remaining == 0 or a.once:
            break
        if n_jobs == 0:
            time.sleep(600)  # nothing new to review yet: wait for the main run
    print("HETERO FINISHED" if remaining == 0 else "round done", flush=True)


if __name__ == "__main__":
    main()
