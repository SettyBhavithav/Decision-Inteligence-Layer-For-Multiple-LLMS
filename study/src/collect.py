"""Run every LLM call the study needs and write one scored record per (model, item).

For each model and item the same 11 calls are made, so every method below is
compared on exactly the same items, model and outputs:

  direct   1 call, T=0, answer only                         -> single-model baseline
  cot      1 call, T=0, step by step                        -> CoT baseline, DILS worker
  sc1..5   5 calls, T=0.7, step by step                     -> self-consistency baseline,
                                                               DILS confidence signal
  debate   2 calls, T=0: agents sc1 and sc2 each see the other's answer and revise
                                                            -> multi-agent debate baseline
  review   1 call, T=0: the model reviews the cot answer    -> worker-reviewer baseline,
                                                               DILS VERIFY step
  retry    1 call, T=0: solve again after a flag            -> DILS RETRY/REGENERATE step

review and retry are run for every item, but a method is only charged for the
calls its own policy actually uses (see dils.py). Running them for all items lets
the ablations be replayed on identical outputs instead of being re-sampled.

Usage:
  python src/collect.py --models nemotron-3.5-lightning-30b --datasets gsm8k --limit 3
  python src/collect.py --estimate        # print call volume, make no calls
Re-running is free for calls already in logs/calls (they are cached).
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures as cf
import json
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import llm  # noqa: E402
import tasks as T  # noqa: E402

ROOT = llm.ROOT
OUT = ROOT / "logs" / "items"
K_SC = 5
CALLS_PER_ITEM = 1 + 1 + K_SC + 2 + 1 + 1
# Gemma 3 12B and 4B return 404 on NIM, GLM 5.3 Flash timed out and Kimi K3.1 was overloaded (checked 2026-12-14).
# Mistral Large 4 was retired by NVIDIA on 2026-12-15 09:00 UTC (every call returns 410 Gone), part-way
# through the first full run, so it is dropped. Its 12 pilot items are kept in archive/mistral_large_4_retired.
# Inkling 2 Small (Thinking Machines) replaces it as the 4th model (tested live 2026-12-16; Kimi K3.1 Pro and
# GLM 5.3 Flash returned 404, all Mistral and Gemma 4 endpoints returned 410).
# Inkling 2 Small was then blocked by NVIDIA (every call refused with 429 from 2026-12-16 06:08, all 4 keys,
# still blocked at 09:39) after 211 of 914 items, so it is replaced by Step 5 Preview (StepFun): pilot of 132
# calls on 2026-12-16, 0 refusals, 0 empty answers. Inkling's partial items are kept in archive/inkling_2_small_blocked.
DEFAULT_MODELS = ["nemotron-3.5-lightning-30b", "minimax-m3.1-flash", "nemotron-3-ultra", "step-5-preview"]


def _ans(ds, it, rec):
    return T.extract(ds, rec["text"], it) if not rec.get("error") else None


def _call_summary(rec):
    return dict(key=rec["key"], pt=rec.get("prompt_tokens") or 0, ct=rec.get("completion_tokens") or 0,
                lat=rec.get("latency_s") or 0.0, err=bool(rec.get("error")), provider=rec.get("provider"))


def run_item(model, ds, it):
    def C(msgs, tag, temp=0.0, sample=0):
        # Rule applied to every model, method and call alike, and decided only by the output, never by
        # correctness: if the answer came back empty or was cut off at the 4,096-token budget (models that
        # reason before answering can spend the whole budget thinking), the same request is made once more
        # with a 16,384-token budget and that answer is used. Both calls are logged and charged.
        rec = llm.chat(model, msgs, temperature=temp, sample=sample, tag=f"{ds}:{it['id']}:{tag}", max_tokens=4096)
        if not rec.get("error") and (not (rec.get("text") or "").strip() or rec.get("finish_reason") == "length"):
            big = llm.chat(model, msgs, temperature=temp, sample=sample, tag=f"{ds}:{it['id']}:{tag}:16k",
                           max_tokens=16384)
            if not big.get("error"):
                big = dict(big, prompt_tokens=(big.get("prompt_tokens") or 0) + (rec.get("prompt_tokens") or 0),
                           completion_tokens=(big.get("completion_tokens") or 0) + (rec.get("completion_tokens") or 0),
                           latency_s=(big.get("latency_s") or 0) + (rec.get("latency_s") or 0))
                return big
        return rec
    # independent calls run in parallel; the dependent ones wait for what they need
    with cf.ThreadPoolExecutor(7) as ex:
        f = {"direct": ex.submit(C, T.direct_msgs(ds, it), "direct"),
             "cot": ex.submit(C, T.cot_msgs(ds, it), "cot")}
        for k in range(1, K_SC + 1):
            f[f"sc{k}"] = ex.submit(C, T.cot_msgs(ds, it), f"sc{k}", 0.7, k)
        calls = {k: v.result() for k, v in f.items()}
        a, b, c = calls["sc1"]["text"], calls["sc2"]["text"], calls["cot"]["text"]
        f = {"debate_a": ex.submit(C, T.debate_msgs(ds, it, a, b), "debate_a"),
             "debate_b": ex.submit(C, T.debate_msgs(ds, it, b, a), "debate_b"),
             "review": ex.submit(C, T.review_msgs(ds, it, c), "review"),
             "retry": ex.submit(C, T.retry_msgs(ds, it, c), "retry")}
        calls.update({k: v.result() for k, v in f.items()})

    ans = {k: _ans(ds, it, r) for k, r in calls.items()}
    verdict = T.review_verdict(calls["review"]["text"])
    # the reviewer's corrected answer, if it gave one
    ans["review_fix"] = ans["review"] if verdict == "incorrect" else None

    sig = {k: T.signature(ds, it, ans[k]) for k in ["cot"] + [f"sc{i}" for i in range(1, K_SC + 1)]}
    votes = collections.Counter(s for k, s in sig.items() if k != "cot" and s is not None)
    sc_major_sig = votes.most_common(1)[0][0] if votes else None
    sc_major = next((ans[f"sc{i}"] for i in range(1, K_SC + 1) if sig[f"sc{i}"] == sc_major_sig), None)
    agreement = (sum(1 for i in range(1, K_SC + 1) if sig[f"sc{i}"] is not None and sig[f"sc{i}"] == sig["cot"]) / K_SC
                 if sig["cot"] is not None else 0.0)
    # debate: majority of the two revised answers; on a tie keep agent A
    deb = ans["debate_a"] if ans["debate_a"] is not None else ans["debate_b"]

    correct = {k: T.score(ds, it, v) for k, v in
               dict(direct=ans["direct"], cot=ans["cot"], sc=sc_major, debate=deb,
                    review_fix=ans["review_fix"], retry=ans["retry"]).items()}
    rec = dict(model=model, dataset=ds, id=it["id"], split=it["split"],
               agreement=agreement, sc_votes=votes.most_common(1)[0][1] / K_SC if votes else 0.0,
               verdict=verdict, has_fix=ans["review_fix"] is not None, correct=correct,
               answers={k: (v if ds != "humaneval" else None) for k, v in ans.items()},
               hotpot_f1=({k: T.f1(ans[k], it["answer"]) for k in ("direct", "cot", "retry")} if ds == "hotpotqa" else None),
               calls={k: _call_summary(r) for k, r in calls.items()})
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", default=DEFAULT_MODELS)
    ap.add_argument("--datasets", nargs="+", default=T.DATASETS)
    ap.add_argument("--limit", type=int, default=None, help="items per dataset (pilot)")
    ap.add_argument("--workers", type=int, default=24,
                    help="items in flight PER MODEL (each model has its own lane, so a throttled model "
                         "cannot hold up the others; each item runs up to 7 calls at once)")
    ap.add_argument("--estimate", action="store_true")
    a = ap.parse_args()

    jobs = []
    for ds in a.datasets:
        items = T.load(ds)
        if a.limit:  # pilot: take test items first so the pilot is a subset of the real run
            items = sorted(items, key=lambda x: x["split"] != "test")[: a.limit]
        jobs += [(m, ds, it) for m in a.models for it in items]
    n_calls = len(jobs) * CALLS_PER_ITEM
    print(f"{len(jobs)} (model, item) pairs x {CALLS_PER_ITEM} calls = {n_calls} API calls")
    if a.estimate:
        return

    OUT.mkdir(parents=True, exist_ok=True)
    results = collections.defaultdict(list)
    t_start = time.time()
    print(f"started {time.strftime('%H:%M:%S')}, {len(llm.PROVIDERS['nvidia']['keys'])} NVIDIA keys, "
          f"limit {llm._rpm['nvidia']:.0f} requests/min per key", flush=True)
    lanes = {m: cf.ThreadPoolExecutor(a.workers) for m in a.models}
    try:
        futs = {lanes[j[0]].submit(run_item, *j): j for j in jobs}
        for i, f in enumerate(cf.as_completed(futs), 1):
            m, ds, it = futs[f]
            r = f.result()
            results[(m, ds)].append(r)
            if i % 10 == 0 or i == len(jobs):
                mins = (time.time() - t_start) / 60
                left = mins / i * (len(jobs) - i)
                print(f"  {i}/{len(jobs)} items done  {time.strftime('%H:%M:%S')}  "
                      f"elapsed {mins:.0f} min, about {left:.0f} min left", flush=True)
            if i % 100 == 0:  # per-model progress, so a stuck model is visible in the log
                done = collections.Counter(m for (m, _), rs in results.items() for _ in rs)
                print("    per model: " + ", ".join(f"{m} {done[m]}" for m in a.models), flush=True)
    finally:
        for ex in lanes.values():
            ex.shutdown(wait=True)
    for (m, ds), recs in results.items():
        d = OUT / m
        d.mkdir(parents=True, exist_ok=True)
        old = {}
        p = d / f"{ds}.jsonl"
        if p.exists():
            old = {json.loads(l)["id"]: json.loads(l) for l in open(p, encoding="utf8")}
        old.update({r["id"]: r for r in recs})
        with open(p, "w", encoding="utf8") as f:
            for r in old.values():
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    errs = sum(c["err"] for rs in results.values() for r in rs for c in r["calls"].values())
    print(f"done. failed calls (scored as wrong): {errs}")
    # exit code tells run_until_done.bat whether another pass is needed (failed calls are not cached, so a new pass retries them)
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
