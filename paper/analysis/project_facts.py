"""
Collect the project-level facts quoted in the paper (framework parameters, test suite size,
development-run telemetry) directly from the project files. Read-only on the project.
Run: python -B project_facts.py "<project root>"
Writes: journal_paper/analysis/output/project_facts.json
"""
import glob, json, os, re, sys
from collections import Counter

ROOT = sys.argv[1]
OUT = os.path.join(ROOT, "journal_paper", "analysis", "output")
J = lambda *p: os.path.join(ROOT, *p)
src = lambda *p: open(J(*p), encoding="utf-8").read()

facts = {}

# ---- Framework parameters, each confirmed by a pattern in the source file ----
param_checks = {
    "trust_initial_0.80": ("decision_layer/trust_engine/trust_engine.py", r"initial_trust: float = 0\.80"),
    "trust_eta_success_0.15": ("decision_layer/trust_engine/trust_engine.py", r"eta_success: float = 0\.15"),
    "trust_eta_failure_0.25": ("decision_layer/trust_engine/trust_engine.py", r"eta_failure: float = 0\.25"),
    "trust_eta_decay_0.02": ("decision_layer/trust_engine/trust_engine.py", r"eta_decay: float = 0\.02"),
    "trust_boost_multiplier": ("decision_layer/trust_engine/trust_engine.py", r"min\(3\.0, 1\.0 \+ 0\.25 \* self\.consecutive_successes\[role\] \+ 0\.50 \* h_i\)"),
    "trust_failure_scaler": ("decision_layer/trust_engine/trust_engine.py", r"0\.5 if consec_fail <= 1 else min\(2\.0, 0\.5 \+ 0\.5 \* consec_fail\)"),
    "trust_idle_reversion_0.05": ("decision_layer/trust_engine/trust_engine.py", r"t_c \+ 0\.05 \* \(h_i - t_c\)"),
    "conf_default_weights": ("decision_layer/confidence_engine/confidence_estimator.py", r"np\.array\(\[0\.7, 0\.2, -0\.05, -0\.1, 0\.05\]\)"),
    "conf_default_bias_0.1": ("decision_layer/confidence_engine/confidence_estimator.py", r"self\.default_b = 0\.1"),
    "conf_min_samples_5": ("decision_layer/confidence_engine/confidence_estimator.py", r"len\(X_train\) < 5"),
    "conf_hedge_penalty_0.1": ("decision_layer/confidence_engine/confidence_estimator.py", r"1\.0 - \(count \* 0\.1\)"),
    "decision_theta_accept_0.65": ("decision_layer/decision_engine/decision_engine.py", r"theta_accept: float = 0\.65"),
    "decision_theta_verify_0.35": ("decision_layer/decision_engine/decision_engine.py", r"theta_verify: float = 0\.35"),
    "decision_high_scale_1.15": ("decision_layer/decision_engine/decision_engine.py", r"min\(0\.95, t_accept \* 1\.15\)"),
    "decision_low_scale_0.90": ("decision_layer/decision_engine/decision_engine.py", r"max\(0\.40, t_accept \* 0\.90\)"),
    "routing_thresholds": ("decision_layer/communication_manager/communication_manager.py", r"bypass_threshold = 0\.78[\s\S]*bypass_threshold = 0\.85[\s\S]*bypass_threshold = 0\.92"),
    "routing_bypass_roles": ("decision_layer/communication_manager/communication_manager.py", r'next_role\.lower\(\) in \["citation", "reviewer"\]'),
    "orchestrator_max_retries_2": ("workflows/graph.py", r"max_retries = 2"),
    "orchestrator_retry_bonus": ("workflows/graph.py", r"if trust_score > 0\.75 or calibrated_conf > 0\.75:\s*current_max_retries \+= 1"),
    "orchestrator_real_mode_label": ("workflows/graph.py", r'else \(decision == "ACCEPT"\)'),
    "attribution_llm_temperature_0.1": ("decision_layer/failure_attribution/failure_attribution.py", r"temperature=0\.1"),
}
facts["framework_params_confirmed"] = {k: bool(re.search(p, src(f))) for k, (f, p) in param_checks.items()}

# ---- Code base size ----
def py_files(d):
    return [p for p in glob.glob(J(d, "**", "*.py"), recursive=True) if "__pycache__" not in p]
facts["agent_python_files"] = len(py_files("agents"))
facts["decision_layer_python_files"] = len(py_files("decision_layer"))
facts["decision_layer_modules"] = sorted(d for d in os.listdir(J("decision_layer")) if os.path.isdir(J("decision_layer", d)) and d != "__pycache__")
facts["agent_roles"] = sorted(d for d in os.listdir(J("agents")) if os.path.isdir(J("agents", d)) and d != "__pycache__")
tests = sorted(glob.glob(J("tests", "*.py")))
facts["test_files"] = len(tests)
facts["test_functions"] = sum(len(re.findall(r"^\s*def test_", open(t, encoding="utf-8").read(), re.M)) for t in tests)
facts["database_tables"] = re.findall(r"CREATE TABLE IF NOT EXISTS (\w+)", src("database", "connection.py"))
facts["api_endpoints"] = re.findall(r'@app\.(?:get|post)\("([^"]+)"\)', src("backend", "app.py"))

# ---- Development benchmark (real_life_evaluation), 7-8 July 2026 ----
cp = json.load(open(J("real_life_evaluation", "results", "checkpoint.json"), encoding="utf-8"))
real_cfg = {k: v["success_rate"] for k, v in cp["config_results_data"].items() if k.startswith("real|")}
facts["dev_benchmark_tasks_per_seed"] = len([k for k in cp["partial_metrics"] if k.startswith("real|Config 1|0|")])
facts["dev_benchmark_real_configs"] = len(real_cfg)
facts["dev_benchmark_all_success_1.0"] = all(v == 1.0 for v in real_cfg.values())
ah = cp["api_health"]
facts["dev_api_calls_total"] = ah["total_calls"]
facts["dev_api_http200"] = ah["HTTP_200"]
facts["dev_api_http429"] = ah["HTTP_429"]
facts["dev_api_network_failures"] = ah["NetworkFailure"]
runner = src("real_life_evaluation", "runner.py")
facts["dev_runner_success_is_status"] = 'run_succeeded = (result.get("status") == "success")' in runner

fb = json.load(open(J("experiments", "quarantine_pre_hardening_data", "20260724_101001_fallback_registry.json"), encoding="utf-8"))
win = [x for x in fb if "2026-07-07T14:59" <= x["timestamp"] <= "2026-07-08T20:37"]
facts["dev_fallback_events_in_run"] = len(win)
reasons = Counter()
for x in win:
    m = re.search(r"Error code: (\d{3})", x["reason"])
    reasons[m.group(1) if m else ("timeout" if "timed out" in x["reason"].lower() else "other")] += 1
facts["dev_fallback_reasons"] = dict(reasons)
facts["dev_fallback_422_models"] = dict(Counter(x["model"] for x in win if "Error code: 422" in x["reason"]))
qc = json.load(open(J("experiments", "quarantine_pre_hardening_data", "20260724_101001_llm_cache.json"), encoding="utf-8"))
qv = list(qc.values()) if isinstance(qc, dict) else qc
facts["dev_cache_entries"] = len(qv)
facts["dev_cache_placeholder_entries"] = sum("Fallback response due to API timeout" in json.dumps(v) for v in qv)
facts["fallback_placeholder_text_present"] = "Fallback response due to API timeout or invalid key." in src("agents", "base_agent.py")

# ---- Benchmark harness: failed calls return an empty answer (no placeholder) ----
client = src("Datasets of previouspaper", "agents", "real_llm_client.py")
facts["harness_failure_returns_empty"] = '"success": False,\n            "content": "",' in client
errs = 0; n = 0
base = J("Datasets of previouspaper", "results", "real_external_validation")
for f in glob.glob(os.path.join(base, "*", "*_baseline.json")) + glob.glob(os.path.join(base, "*", "*_dils.json")):
    if "homogeneous_llama11b" in f and "hotpotqa" in f:
        continue
    for r in json.load(open(f, encoding="utf-8")):
        n += 1
        errs += bool(r.get("error"))
facts["harness_executions"] = n
facts["harness_api_errors"] = errs

abl = json.load(open(J("DILS_New_Ablation_Capability_Results", "ablation_results.json"), encoding="utf-8"))
facts["stored_ablation_max_latency_s"] = max(float(v["latency"].rstrip("s")) for v in abl.values())

os.makedirs(OUT, exist_ok=True)
json.dump(facts, open(os.path.join(OUT, "project_facts.json"), "w", encoding="utf-8"), indent=2)
print(json.dumps(facts, indent=1))
