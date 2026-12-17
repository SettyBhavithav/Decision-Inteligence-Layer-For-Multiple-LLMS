"""
Check that every result number written in the prose of source/paper.md matches results.json.
Each entry: (exact phrase that must appear in paper.md, value computed from results.json, expected text).
Run: python fact_check.py <journal_paper folder>
"""
import json, os, sys

JP = sys.argv[1]
P = open(os.path.join(JP, "source", "paper.md"), encoding="utf-8").read()
R = json.load(open(os.path.join(JP, "analysis", "output", "results.json"), encoding="utf-8"))
o, pb, g, cd, cost, mech = R["overall"], R["pooled_by_benchmark"], R["gate_supervision_mode"], R["dils_confidence_diagnostics"], R["cost_by_benchmark"], R["gain_mechanism"]["overall"]
cells = R["cells"]
F = json.load(open(os.path.join(JP, "analysis", "output", "project_facts.json"), encoding="utf-8"))
f1 = lambda x: f"{100 * x:.1f}%"
f3 = lambda x: f"{x:.3f}"

checks = [
    ("220 paired task runs", o["n_pairs"], 220),
    ("DILS answered 154 correctly against 139", (o["dils_correct"], o["baseline_correct"]), (154, 139)),
    ("(70.0% versus 63.2%)", (f1(o["dils_acc"]), f1(o["baseline_acc"])), ("70.0%", "63.2%")),
    ("with 22 tasks moving from wrong to right and 7 from right to wrong", (o["gain"], o["loss"]), (22, 7)),
    ("gives $p = 0.008|p = 0.008$", f3(o["mcnemar_exact_p_pooled"]), "0.008"),
    ("the smallest p-value was 0.180", f3(min(c["mcnemar_exact_p"] for c in cells.values())), "0.180"),
    ("seven of the eleven cells and tied in the other four",
     (sum(c["dils_correct"] > c["baseline_correct"] for c in cells.values()), sum(c["dils_correct"] == c["baseline_correct"] for c in cells.values()), len(cells)), (7, 4, 11)),
    ("it never had a lower count", sum(c["dils_correct"] < c["baseline_correct"] for c in cells.values()), 0),
    ("On GSM8K, accuracy rose from 80.0% to 90.0%", (f1(pb["gsm8k"]["baseline_acc"]), f1(pb["gsm8k"]["dils_acc"])), ("80.0%", "90.0%")),
    ("from 47.5% to 60.0%", (f1(pb["hotpotqa"]["baseline_acc"]), f1(pb["hotpotqa"]["dils_acc"])), ("47.5%", "60.0%")),
    ("from 58.3% to 65.0%, with no losses", (f1(pb["humaneval"]["baseline_acc"]), f1(pb["humaneval"]["dils_acc"]), pb["humaneval"]["loss"]), ("58.3%", "65.0%", 0)),
    ("stayed at 61.7%, with two gains offset by two losses", (f1(pb["mmlu"]["baseline_acc"]), f1(pb["mmlu"]["dils_acc"]), pb["mmlu"]["gain"], pb["mmlu"]["loss"]), ("61.7%", "61.7%", 2, 2)),
    ("Of the 22 gains, 15 followed a retry and 7 did not", (mech["gain_after_retry"], mech["gain_without_retry"]), (15, 7)),
    ("All 7 retry-free gains were on GSM8K", R["gain_mechanism"]["by_benchmark"]["gsm8k"].get("gain_without_retry"), 7),
    ("In 5 of the 22 gains", mech["gain_where_baseline_lacked_final_answer_line"], 5),
    ("Of the 7 losses, 5 followed a retry and 2 did not", (mech["loss_after_retry"], mech["loss_without_retry"]), (5, 2)),
    ("all 9 gains followed a retry", R["gain_mechanism"]["by_benchmark"]["hotpotqa"]["gain_after_retry"], 9),
    ("rejected 32 of the 40 first candidates", sum(c["retried"] for c in cells.values() if c["benchmark"] == "hotpotqa"), 32),
    ("The verifier rejected 30 answers, of which 24 were in fact wrong and 6 were right", (g["gate_rejected"], g["gate_rejected_initial_wrong"], g["gate_rejected_initial_right"]), (30, 24, 6)),
    ("Of the 48 wrong answers that reached it, it caught 24 and let the other 24 through", (g["initial_wrong_total"], g["gate_rejected_initial_wrong"], g["gate_accepted_initial_wrong"]), (48, 24, 24)),
    ("Recovery turned 6 of the 24", g["gain_wrong_to_right"], 6),
    ("2 of the 6 wrongly rejected answers", g["loss_right_to_wrong"], 2),
    ("17 of its 18 rejections were correct", (g["by_benchmark"]["humaneval"]["gate_rejected_initial_wrong"], g["by_benchmark"]["humaneval"]["gate_rejected"]), (17, 18)),
    ("only 7 of 12 rejections were correct and 16 wrong answers were accepted", (g["by_benchmark"]["mmlu"]["gate_rejected_initial_wrong"], g["by_benchmark"]["mmlu"]["gate_rejected"], g["by_benchmark"]["mmlu"]["gate_accepted_initial_wrong"]), (7, 12, 16)),
    ("on the 219 DILS runs that completed", cd["n"], 219),
    ("between 0.795 and 0.95, with a mean of 0.915", (f"{cd['min_conf']:.3f}", f"{cd['max_conf']:.2f}", f3(cd["mean_conf"])), ("0.795", "0.95", "0.915")),
    ("the accuracy of the same runs was 0.703", f3(cd["accuracy"]), "0.703"),
    ("The expected calibration error is 0.212, the Brier score 0.252, and the AUROC 0.560", (f3(cd["ece_10bin"]), f3(cd["brier"]), f3(cd["auroc"])), ("0.212", "0.252", "0.560")),
    ("(expected calibration error 0.212)", f3(cd["ece_10bin"]), "0.212"),
    ("On HumanEval the AUROC fell to 0.347", f3(cd["per_benchmark"]["humaneval"]["auroc"]), "0.347"),
    ("The low ECE on GSM8K (0.010)", f3(cd["per_benchmark"]["gsm8k"]["ece_10bin"]), "0.010"),
    ("(AUROC 0.606)", f3(cd["per_benchmark"]["gsm8k"]["auroc"]), "0.606"),
    ("added on average 1.3 and 1.2 logged calls and about 18 and 25 seconds", (f"{cost['humaneval']['dils_logged_calls']:.1f}", f"{cost['mmlu']['dils_logged_calls']:.1f}", round(cost["humaneval"]["dils_latency_s"]), round(cost["mmlu"]["dils_latency_s"])), ("1.3", "1.2", 18, 25)),
    ("(27.9 versus 38.9 seconds)", (f"{cost['gsm8k']['dils_latency_s']:.1f}", f"{cost['gsm8k']['baseline_latency_s']:.1f}"), ("27.9", "38.9")),
    ("only 20% of GSM8K runs needed a retry", f"{100 * cost['gsm8k']['retry_rate']:.0f}%", "20%"),
    ("where 80% of runs were retried", f"{100 * cost['hotpotqa']['retry_rate']:.0f}%", "80%"),
    ("(116.0 versus 80.1 seconds) and used 2.8 calls against 2.0", (f"{cost['hotpotqa']['dils_latency_s']:.1f}", f"{cost['hotpotqa']['baseline_latency_s']:.1f}", f"{cost['hotpotqa']['dils_logged_calls']:.1f}", f"{cost['hotpotqa']['baseline_calls']:.1f}"), ("116.0", "80.1", "2.8", "2.0")),
    ("Both gave 14 correct answers for the baseline and 15 for DILS", (cells["heterogeneous_mixed/humaneval"]["baseline_correct"], cells["homogeneous_llama11b/humaneval"]["baseline_correct"], cells["heterogeneous_mixed/humaneval"]["dils_correct"], cells["homogeneous_llama11b/humaneval"]["dils_correct"]), (14, 14, 15, 15)),
    ("differed on 2 of 20 tasks in each condition", (20 - R["repeat_humaneval_llama"]["baseline"]["same_outcome_tasks"], 20 - R["repeat_humaneval_llama"]["dils"]["same_outcome_tasks"]), (2, 2)),
    ("11 benchmark-configuration cells, 220 paired task runs and 440 scored executions", (len(cells), o["n_pairs"], 2 * o["n_pairs"]), (11, 220, 440)),
    ("all 440 stored outcomes in the evaluated cells were reproduced exactly", len(R["rescore_mismatches"]), 0),
    ("increased it in seven, with an overall gain of about seven percentage points", round(100 * (o["dils_acc"] - o["baseline_acc"])), 7),
    ("four gains and no losses", (pb["humaneval"]["gain"], pb["humaneval"]["loss"]), (4, 0)),
    ("In the runs reported here the gate skipped verification only 11 times",
     sum(c["verification_status"].get("ACCEPT_CONFIDENT", 0) for c in cells.values()), 11),
    # ---- project-level facts (analysis/project_facts.py) ----
    ("The defaults are $\\theta_a = 0.65|θₐ = 0.65$", all(F["framework_params_confirmed"].values()), True),
    ("The agents package contains 83 source files and the decision-layer package 65", (F["agent_python_files"], F["decision_layer_python_files"]), (83, 65)),
    ("99 unit-test functions in 19 test files", (F["test_functions"], F["test_files"]), (99, 19)),
    ("The database keeps four tables", len(F["database_tables"]), 4),
    ("this happened once in 440 executions", (F["harness_api_errors"], F["harness_executions"], F["harness_failure_returns_empty"]), (1, 440, True)),
    ("executed eight tasks with three seeds under each of seven model configurations, and every configuration reported 100% success",
     (F["dev_benchmark_tasks_per_seed"], F["dev_benchmark_real_configs"], F["dev_benchmark_all_success_1.0"], F["dev_runner_success_is_status"]), (8, 7, True, True)),
    ("Of the 7,895 calls attempted in that run, 1,742 were rejected with HTTP 429 (rate limited) and 1,036 failed at the network level",
     (F["dev_api_calls_total"], F["dev_api_http429"], F["dev_api_network_failures"]), (7895, 1742, 1036)),
    ("A fallback registry logged 1,706 failure events during the run, among them 354 request-validation errors from one model",
     (F["dev_fallback_events_in_run"], F["dev_fallback_reasons"].get("422"), len(F["dev_fallback_422_models"])), (1706, 354, 1)),
    ("holds 247 entries whose stored response is the placeholder text", (F["dev_cache_placeholder_entries"], F["fallback_placeholder_text_present"]), (247, True)),
    ("record mean latencies below 0.1 seconds per task", F["stored_ablation_max_latency_s"] < 0.1, True),
]
bad = 0
for phrase, got, want in checks:
    present = phrase in P
    ok = present and got == want
    bad += not ok
    print(("OK  " if ok else "FAIL"), phrase[:70], "| computed:", got, "| text says:", want, "" if present else "| PHRASE MISSING")
print(f"\n{len(checks) - bad}/{len(checks)} checks passed")
sys.exit(1 if bad else 0)
