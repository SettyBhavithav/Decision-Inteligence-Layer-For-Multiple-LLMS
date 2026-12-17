"""Read-only check: compare final result files, checkpoints and the combined summary."""
import json, os, sys
ROOT = sys.argv[1]
R = os.path.join(ROOT, "Datasets of previouspaper", "results", "real_external_validation")
S = json.load(open(os.path.join(R, "combined_comparison", "multi_suite_external_validation_summary.json"), encoding="utf-8"))
suites = ["homogeneous_llama11b", "homogeneous_nemotron30b", "heterogeneous_mixed"]
for s in suites:
    for b in ["gsm8k", "hotpotqa", "humaneval", "mmlu"]:
        for c in ["baseline", "dils"]:
            f = json.load(open(os.path.join(R, s, f"{b}_{c}.json"), encoding="utf-8"))
            ck = json.load(open(os.path.join(R, s, f"{b}_checkpoint.json"), encoding="utf-8")).get(c, [])
            sm = S.get(s, {}).get(b, {}).get(c, [])
            key = lambda L: [(x["task_id"], bool(x["correct"])) for x in L]
            print(s, b, c, "n=", len(f), "correct=", sum(x["correct"] for x in f),
                  "| ckpt n=", len(ck), "corr=", sum(x["correct"] for x in ck), "same=", key(f) == key(ck),
                  "| summ n=", len(sm), "corr=", sum(x["correct"] for x in sm), "same=", key(f) == key(sm),
                  "| ids_unique=", len(set(x['task_id'] for x in f)), "models=", sorted(set(x.get("model") for x in f)),
                  "rev/ver=", sorted(set(str(x.get("reviewer_model", x.get("verifier_model"))) for x in f)),
                  "errors=", sum(1 for x in f if x.get("error")))
