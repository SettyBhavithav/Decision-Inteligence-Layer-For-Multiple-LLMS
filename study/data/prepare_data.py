"""Build the evaluation item sets (run once; output is committed as data/*.jsonl).

GSM8K and HumanEval come from local copies already in the project (copied, not
modified). HotpotQA (distractor, validation) and MMLU (all, test) are fetched from
the Hugging Face parquet conversions, downloaded to data/raw/:
  hotpotqa/hotpot_qa  refs/convert/parquet/distractor/validation/0000.parquet
  cais/mmlu           refs/convert/parquet/all/test/0000.parquet Sampling uses a fixed seed so the sets are
reproducible. Each item is then split into a calibration part (40%) and a test
part (60%) with the same seed; confidence calibrators are fitted only on the
calibration part and every reported number comes from the test part.
"""
import json, random, pathlib
import pandas as pd

SEED = 2026
N = 250
HERE = pathlib.Path(__file__).parent
OLD = HERE.parent.parent / "Datasets of previouspaper" / "raw_data"
RAW = HERE / "raw"


def split(items):
    rng = random.Random(SEED + 1)
    idx = list(range(len(items)))
    rng.shuffle(idx)
    cut = int(0.4 * len(items))
    for k, i in enumerate(idx):
        items[i]["split"] = "calib" if k < cut else "test"
    return items


def save(name, items):
    with open(HERE / f"{name}.jsonl", "w", encoding="utf8") as f:
        for it in split(items):
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    print(name, len(items))


def main():
    rng = random.Random(SEED)
    # GSM8K test (1319)
    g = [json.loads(l) for l in open(OLD / "gsm8k" / "test_full.jsonl", encoding="utf8")]
    pick = sorted(rng.sample(range(len(g)), N))
    save("gsm8k", [dict(id=f"gsm8k-{i}", question=g[i]["question"],
                        answer=g[i]["answer"].split("####")[-1].strip().replace(",", "")) for i in pick])
    # HumanEval: all 164 problems (the benchmark has no more)
    h = [json.loads(l) for l in open(OLD / "humaneval" / "HumanEval.jsonl", encoding="utf8")]
    save("humaneval", [dict(id=x["task_id"], prompt=x["prompt"], test=x["test"], entry_point=x["entry_point"]) for x in h])
    # HotpotQA distractor validation (7405)
    hdf = pd.read_parquet(RAW / "hotpot_distractor_validation.parquet")
    pick = sorted(rng.sample(range(len(hdf)), N))
    hp = [hdf.iloc[i] for i in pick]
    save("hotpotqa", [dict(id=x["id"], question=x["question"], answer=x["answer"], level=x["level"], type=x["type"],
                           context=[[t, "".join(s)] for t, s in zip(list(x["context"]["title"]), list(x["context"]["sentences"]))])
                      for x in hp])
    # MMLU all/test (14042)
    mdf = pd.read_parquet(RAW / "mmlu_all_test.parquet")
    pick = sorted(rng.sample(range(len(mdf)), N))
    mm = [mdf.iloc[i] for i in pick]
    save("mmlu", [dict(id=f"mmlu-{o}", subject=x["subject"], question=x["question"], choices=[str(c) for c in x["choices"]],
                       answer="ABCD"[int(x["answer"])]) for o, x in zip(pick, mm)])


if __name__ == "__main__":
    main()
