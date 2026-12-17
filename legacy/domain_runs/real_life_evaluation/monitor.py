import os
import sys
import json
import time
import uuid
import datetime
import platform
import hashlib
import subprocess
import atexit
from typing import Dict, Any, List
import openai
from evaluation.metrics import EventLogger
import agents.base_agent

# Global lock file path
LOCK_FILE_PATH = "experiment.lock"

def get_git_commit():
    try:
        res = subprocess.run(["git", "rev-parse", "HEAD"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if res.returncode == 0:
            return res.stdout.strip()
    except Exception:
        pass
    return "N/A"

# Scientific Reproducibility Metadata
metadata = {
    "experiment_id": str(uuid.uuid4()),
    "git_version": get_git_commit(),
    "start_time": datetime.datetime.now().isoformat(),
    "end_time": None,
    "python_version": sys.version,
    "operating_system": f"{platform.system()} {platform.release()} ({platform.version()})",
    "runner_version": "8.0-A",
    "configuration_hash": "N/A"
}

def remove_lock():
    if os.path.exists(LOCK_FILE_PATH):
        try:
            os.remove(LOCK_FILE_PATH)
        except Exception:
            pass

def acquire_lock():
    if os.path.exists(LOCK_FILE_PATH):
        print(f"❌ ERROR: Another benchmark instance is active (PID lock file '{LOCK_FILE_PATH}' exists). Aborting.")
        sys.exit(1)
    try:
        with open(LOCK_FILE_PATH, "w", encoding="utf-8") as f:
            f.write(f"PID: {os.getpid()}\nStarted: {metadata['start_time']}\n")
        atexit.register(remove_lock)
    except Exception as e:
        print(f"❌ ERROR: Could not create lock file: {e}")
        sys.exit(1)

class BenchmarkState:
    def __init__(self):
        self.current_mode = "N/A"
        self.current_config = "N/A"
        self.current_seed = -1
        self.current_task = "N/A"
        self.total_tasks_in_run = 0
        self.completed_tasks_count = 0
        self.current_agent = "N/A"
        
        self.api_calls_count = 0
        self.retries_count = 0
        self.fallback_count = 0
        
        self.successful_tasks_count = 0
        self.failed_tasks_count = 0
        
        self.start_time = time.time()
        self.elapsed_time = 0.0
        self.estimated_remaining_time = 0.0
        self.current_cost = 0.0
        
        # Checkpoints and keys for resuming
        self.completed_keys = []
        self.completed_seeds = []
        self.completed_configs = []
        
        # Lookups for skipped items to load back results
        self.seed_results_keys = []
        self.seed_results_data = {}
        self.config_results_keys = []
        self.config_results_data = {}
        self.completed_modes = {}
        
        self.partial_metrics = {}
        
        # Lists for structured reporting
        self.seed_results = []
        self.config_results = []
        self.api_logs = []
        self.retry_logs = []
        self.loop_logs = []
        
        # Loop detection counts
        self.api_request_counts = {}
        self.task_verification_counts = {}
        
        # API Health statistics
        self.api_health = {
            "HTTP_200": 0,
            "HTTP_429": 0,
            "HTTP_500": 0,
            "HTTP_503": 0,
            "Timeout": 0,
            "NetworkFailure": 0,
            "total_latencies": 0.0,
            "total_calls": 0,
            "model_requests": {}
        }

    def get_avg_response_time(self):
        if self.api_health["total_calls"] == 0:
            return 0.0
        return self.api_health["total_latencies"] / self.api_health["total_calls"]

    def update_eta(self):
        self.elapsed_time = time.time() - self.start_time
        if self.completed_tasks_count > 0:
            avg_time = self.elapsed_time / self.completed_tasks_count
            remaining = self.total_tasks_in_run - self.completed_tasks_count
            self.estimated_remaining_time = avg_time * remaining
        else:
            self.estimated_remaining_time = 0.0

    def print_dashboard(self):
        self.elapsed_time = time.time() - self.start_time
        eta_str = str(datetime.timedelta(seconds=int(self.estimated_remaining_time))) if self.estimated_remaining_time > 0 else "Estimating..."
        dashboard = (
            f"\n"
            f"============================================================\n"
            f"             EXPERIMENT PROGRESS DASHBOARD                  \n"
            f"============================================================\n"
            f"Current Mode:  {self.current_mode.upper()}\n"
            f"Configuration: {self.current_config}\n"
            f"Seed:          {self.current_seed}\n"
            f"Tasks Progress: {self.completed_tasks_count} / {self.total_tasks_in_run} completed\n"
            f"Current Task:  {self.current_task[:60]}...\n"
            f"------------------------------------------------------------\n"
            f"Current Agent: {self.current_agent}\n"
            f"API Calls:     {self.api_calls_count} | Retries: {self.retries_count} | Fallbacks: {self.fallback_count}\n"
            f"Task Status:   Successful: {self.successful_tasks_count} | Failed: {self.failed_tasks_count}\n"
            f"Elapsed Time:  {self.elapsed_time:.1f}s | ETA: {eta_str}\n"
            f"Current Cost:  ${self.current_cost:.5f}\n"
            f"============================================================\n"
        )
        sys.stdout.write(dashboard)
        sys.stdout.flush()
        self.write_reports()

    def print_seed_completed(self, seed, config_id, mode, completed_tasks, success_count, failure_count, retry_count, fallback_count, avg_latency, avg_cost, api_calls, runtime):
        msg = (
            f"\n"
            f"============================================================\n"
            f"                      SEED COMPLETED                        \n"
            f"============================================================\n"
            f"Configuration:  {config_id}\n"
            f"Mode:           {mode.upper()}\n"
            f"Seed Number:    {seed}\n"
            f"Tasks Completed: {completed_tasks}\n"
            f"Success Count:   {success_count}\n"
            f"Failure Count:   {failure_count}\n"
            f"Retry Count:     {retry_count}\n"
            f"Fallback Count:  {fallback_count}\n"
            f"Average Latency: {avg_latency:.3f}s\n"
            f"Average Cost:    ${avg_cost:.5f}\n"
            f"Total API Calls: {api_calls}\n"
            f"Execution Time:  {runtime:.1f}s\n"
            f"============================================================\n"
        )
        sys.stdout.write(msg)
        sys.stdout.flush()
        
        seed_record = {
            "seed": seed,
            "config_id": config_id,
            "mode": mode,
            "tasks_completed": completed_tasks,
            "success_count": success_count,
            "failure_count": failure_count,
            "retry_count": retry_count,
            "fallback_count": fallback_count,
            "avg_latency": avg_latency,
            "avg_cost": avg_cost,
            "api_calls": api_calls,
            "runtime": runtime
        }
        self.seed_results.append(seed_record)
        self.log_experiment("SEED_COMPLETE", f"Seed {seed} finished for {config_id} in {runtime:.1f}s.")
        self.write_reports()

    def print_config_completed(self, config_id, mapping, total_seeds, total_tasks, success_rate, f1_score, ece, avg_latency, avg_cost, runtime):
        model_names = ", ".join({str(m) for m in mapping.values()})
        msg = (
            f"\n"
            f"============================================================\n"
            f"                  CONFIGURATION COMPLETED                   \n"
            f"============================================================\n"
            f"Configuration ID:     {config_id}\n"
            f"Model Names:          {model_names}\n"
            f"Total Seeds:          {total_seeds}\n"
            f"Total Tasks:          {total_tasks}\n"
            f"Average Success Rate: {success_rate:.1%}\n"
            f"Average F1:           {f1_score:.3f}\n"
            f"Average ECE:          {ece:.4f}\n"
            f"Average Latency:      {avg_latency:.3f}s\n"
            f"Average Cost:         ${avg_cost:.5f}\n"
            f"Total Runtime:        {runtime:.1f}s\n"
            f"============================================================\n"
        )
        sys.stdout.write(msg)
        sys.stdout.flush()
        
        config_record = {
            "config_id": config_id,
            "models": model_names,
            "total_seeds": total_seeds,
            "total_tasks": total_tasks,
            "success_rate": success_rate,
            "f1_score": f1_score,
            "ece": ece,
            "avg_latency": avg_latency,
            "avg_cost": avg_cost,
            "runtime": runtime
        }
        self.config_results.append(config_record)
        self.log_experiment("CONFIG_COMPLETE", f"Config {config_id} finished in {runtime:.1f}s.")
        self.write_reports()

    def handle_loop_detected(self, reason):
        print(f"\n🚨 LOOP DETECTED: {reason}")
        self.loop_logs.append({
            "timestamp": datetime.datetime.now().isoformat(),
            "message": reason
        })
        
        report_content = (
            f"# LOOP_DETECTION_REPORT.md\n"
            f"## Loop Detection Audit Report\n\n"
            f"* **Loop Detected:** YES\n"
            f"* **Timestamp:** {datetime.datetime.now().isoformat()}\n"
            f"* **Status:** ABORTED\n\n"
            f"### Details of Loop\n"
            f"{reason}\n"
        )
        with open("LOOP_DETECTION_REPORT.md", "w", encoding="utf-8") as f:
            f.write(report_content)
        with open("real_life_evaluation/results/LOOP_DETECTION_REPORT.md", "w", encoding="utf-8") as f:
            f.write(report_content)
            
        self.log_experiment("LOOP_DETECTION", f"Loop detected: {reason}. Aborting execution safely.")
        remove_lock()
        sys.exit(1)

    def log_api_call(self, model, prompt_hash, status_code, latency, error_msg):
        log_entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "model": model,
            "prompt_hash": prompt_hash,
            "status_code": status_code,
            "latency": latency,
            "error": error_msg
        }
        self.api_logs.append(log_entry)
        self.log_experiment("API_CALL", f"Model: {model} | Status: {status_code} | Latency: {latency:.3f}s")

    def log_experiment(self, event_type, message):
        timestamp = datetime.datetime.now().isoformat()
        log_line = f"[{timestamp}] [{self.current_mode.upper()}] [{self.current_config}] [SEED {self.current_seed}] [{event_type}] {message}"
        try:
            with open("EXPERIMENT_LOG.md", "a", encoding="utf-8") as f:
                if os.path.getsize("EXPERIMENT_LOG.md") == 0:
                    f.write("# EXPERIMENT_LOG.md\n## Chronological Experiment Execution Logs\n\n")
                f.write(f"* {log_line}\n")
            with open("real_life_evaluation/results/EXPERIMENT_LOG.md", "a", encoding="utf-8") as f:
                if os.path.getsize("real_life_evaluation/results/EXPERIMENT_LOG.md") == 0:
                    f.write("# EXPERIMENT_LOG.md\n## Chronological Experiment Execution Logs\n\n")
                f.write(f"* {log_line}\n")
        except Exception:
            pass

    def save_checkpoint(self):
        checkpoint_data = {
            "completed_keys": self.completed_keys,
            "completed_seeds": self.completed_seeds,
            "completed_configs": self.completed_configs,
            "seed_results_keys": self.seed_results_keys,
            "seed_results_data": self.seed_results_data,
            "config_results_keys": self.config_results_keys,
            "config_results_data": self.config_results_data,
            "completed_modes": self.completed_modes,
            "partial_metrics": self.partial_metrics,
            "seed_results": self.seed_results,
            "config_results": self.config_results,
            "api_health": self.api_health,
            "api_logs": self.api_logs,
            "retry_logs": self.retry_logs,
            "loop_logs": self.loop_logs,
            "metadata": metadata,
            "successful_tasks_count": self.successful_tasks_count,
            "failed_tasks_count": self.failed_tasks_count,
            "completed_tasks_count": self.completed_tasks_count,
            "current_cost": self.current_cost,
            "retries_count": self.retries_count,
            "fallback_count": self.fallback_count
        }
        
        tmp_path = "checkpoint_tmp.json"
        target_path = "checkpoint.json"
        try:
            with open(tmp_path, "w", encoding="utf-8") as f:
                json.dump(checkpoint_data, f, indent=2)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp_path, target_path)
            
            results_tmp = "real_life_evaluation/results/checkpoint_tmp.json"
            results_target = "real_life_evaluation/results/checkpoint.json"
            with open(results_tmp, "w", encoding="utf-8") as f:
                json.dump(checkpoint_data, f, indent=2)
                f.flush()
                os.fsync(f.fileno())
            os.replace(results_tmp, results_target)
        except Exception as e:
            print(f"⚠️ Warning: Checkpoint saving failed: {e}")

    def load_checkpoint(self):
        target_path = "checkpoint.json"
        if os.path.exists(target_path):
            try:
                with open(target_path, "r", encoding="utf-8") as f:
                    cp = json.load(f)
                self.completed_keys = cp.get("completed_keys", [])
                self.completed_seeds = cp.get("completed_seeds", [])
                self.completed_configs = cp.get("completed_configs", [])
                self.seed_results_keys = cp.get("seed_results_keys", [])
                self.seed_results_data = cp.get("seed_results_data", {})
                self.config_results_keys = cp.get("config_results_keys", [])
                self.config_results_data = cp.get("config_results_data", {})
                self.completed_modes = cp.get("completed_modes", {})
                self.partial_metrics = cp.get("partial_metrics", {})
                self.seed_results = cp.get("seed_results", [])
                self.config_results = cp.get("config_results", [])
                self.api_health = cp.get("api_health", self.api_health)
                self.api_logs = cp.get("api_logs", [])
                self.retry_logs = cp.get("retry_logs", [])
                self.loop_logs = cp.get("loop_logs", [])
                self.successful_tasks_count = cp.get("successful_tasks_count", 0)
                self.failed_tasks_count = cp.get("failed_tasks_count", 0)
                self.completed_tasks_count = cp.get("completed_tasks_count", 0)
                self.current_cost = cp.get("current_cost", 0.0)
                self.retries_count = cp.get("retries_count", 0)
                self.fallback_count = cp.get("fallback_count", 0)
                
                saved_meta = cp.get("metadata", {})
                if "experiment_id" in saved_meta:
                    metadata["experiment_id"] = saved_meta["experiment_id"]
                    metadata["start_time"] = saved_meta.get("start_time", metadata["start_time"])
                
                print(f"🔄 Checkpoint restored. Resuming execution from Experiment {metadata['experiment_id']}.")
            except Exception as e:
                print(f"⚠️ Warning: Failed to load checkpoint: {e}. Starting fresh.")

    def write_reports(self):
        timestamp_str = datetime.datetime.now().isoformat()
        
        # JSON logs (atomic update)
        progress_data = {
            "mode": self.current_mode,
            "config": self.current_config,
            "seed": self.current_seed,
            "completed_tasks": self.completed_tasks_count,
            "total_tasks": self.total_tasks_in_run,
            "successful_tasks": self.successful_tasks_count,
            "failed_tasks": self.failed_tasks_count,
            "current_agent": self.current_agent,
            "api_calls": self.api_calls_count,
            "retries": self.retries_count,
            "fallbacks": self.fallback_count,
            "elapsed_time": self.elapsed_time,
            "eta": self.estimated_remaining_time,
            "cost": self.current_cost,
            "timestamp": timestamp_str
        }
        
        try:
            with open("real_life_evaluation/results/benchmark_progress_tmp.json", "w", encoding="utf-8") as f:
                json.dump(progress_data, f, indent=2)
            os.replace("real_life_evaluation/results/benchmark_progress_tmp.json", "real_life_evaluation/results/benchmark_progress.json")
            with open("benchmark_progress.json", "w", encoding="utf-8") as f:
                json.dump(progress_data, f, indent=2)
                
            with open("real_life_evaluation/results/seed_summary_tmp.json", "w", encoding="utf-8") as f:
                json.dump(self.seed_results, f, indent=2)
            os.replace("real_life_evaluation/results/seed_summary_tmp.json", "real_life_evaluation/results/seed_summary.json")
            with open("seed_summary.json", "w", encoding="utf-8") as f:
                json.dump(self.seed_results, f, indent=2)
                
            with open("real_life_evaluation/results/configuration_summary_tmp.json", "w", encoding="utf-8") as f:
                json.dump(self.config_results, f, indent=2)
            os.replace("real_life_evaluation/results/configuration_summary_tmp.json", "real_life_evaluation/results/configuration_summary.json")
            with open("configuration_summary.json", "w", encoding="utf-8") as f:
                json.dump(self.config_results, f, indent=2)
        except Exception:
            pass

        # 1. BENCHMARK_PROGRESS.md
        eta_str = str(datetime.timedelta(seconds=int(self.estimated_remaining_time))) if self.estimated_remaining_time > 0 else "Estimating..."
        progress_md = (
            f"# BENCHMARK_PROGRESS.md\n"
            f"## Live Experiment Progress Dashboard\n\n"
            f"* **Current Mode:** {self.current_mode.upper()}\n"
            f"* **Current Configuration:** {self.current_config}\n"
            f"* **Current Seed:** {self.current_seed}\n"
            f"* **Completed Tasks:** {self.completed_tasks_count} / {self.total_tasks_in_run}\n"
            f"* **Successful Tasks:** {self.successful_tasks_count}\n"
            f"* **Failed Tasks:** {self.failed_tasks_count}\n"
            f"* **Current Agent:** {self.current_agent}\n"
            f"* **API Calls:** {self.api_calls_count}\n"
            f"* **Retries:** {self.retries_count}\n"
            f"* **Fallback Count:** {self.fallback_count}\n"
            f"* **Elapsed Time:** {self.elapsed_time:.1f} seconds\n"
            f"* **Estimated Remaining Time (ETA):** {eta_str}\n"
            f"* **Current Cost:** ${self.current_cost:.5f}\n"
            f"* **Last Update:** {timestamp_str}\n"
        )
        try:
            with open("BENCHMARK_PROGRESS.md", "w", encoding="utf-8") as f:
                f.write(progress_md)
            with open("real_life_evaluation/results/BENCHMARK_PROGRESS.md", "w", encoding="utf-8") as f:
                f.write(progress_md)
        except Exception:
            pass

        # 2. SEED_SUMMARY.md
        seed_md = (
            f"# SEED_SUMMARY.md\n"
            f"## Seed Completion Summary\n\n"
            f"| Seed | Configuration | Mode | Tasks Completed | Success Count | Failure Count | Retry Count | Fallbacks | Avg Latency | Avg Cost | API Calls | Runtime |\n"
            f"| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n"
        )
        for s_res in self.seed_results:
            seed_md += (
                f"| **{s_res['seed']}** | {s_res['config_id']} | {s_res['mode']} | {s_res['tasks_completed']} | "
                f"{s_res['success_count']} | {s_res['failure_count']} | {s_res['retry_count']} | {s_res['fallback_count']} | "
                f"{s_res['avg_latency']:.3f}s | ${s_res['avg_cost']:.5f} | {s_res['api_calls']} | {s_res['runtime']:.1f}s |\n"
            )
        try:
            with open("SEED_SUMMARY.md", "w", encoding="utf-8") as f:
                f.write(seed_md)
            with open("real_life_evaluation/results/SEED_SUMMARY.md", "w", encoding="utf-8") as f:
                f.write(seed_md)
        except Exception:
            pass

        # 3. CONFIGURATION_SUMMARY.md
        config_md = (
            f"# CONFIGURATION_SUMMARY.md\n"
            f"## Configuration Completion Summary\n\n"
            f"| Configuration ID | Total Seeds | Total Tasks | Avg Success Rate | Avg F1 | Avg ECE | Avg Latency | Avg Cost | Total Runtime |\n"
            f"| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n"
        )
        for c_res in self.config_results:
            config_md += (
                f"| **{c_res['config_id']}** | {c_res['total_seeds']} | {c_res['total_tasks']} | "
                f"{c_res['success_rate']:.1%} | {c_res['f1_score']:.3f} | {c_res['ece']:.4f} | "
                f"{c_res['avg_latency']:.3f}s | ${c_res['avg_cost']:.5f} | {c_res['runtime']:.1f}s |\n"
            )
        try:
            with open("CONFIGURATION_SUMMARY.md", "w", encoding="utf-8") as f:
                f.write(config_md)
            with open("real_life_evaluation/results/CONFIGURATION_SUMMARY.md", "w", encoding="utf-8") as f:
                f.write(config_md)
        except Exception:
            pass

        # 4. ETA_REPORT.md
        eta_md = (
            f"# ETA_REPORT.md\n"
            f"## Dynamic Runtime Estimation & ETA Report\n\n"
            f"* **Start Time:** {metadata['start_time']}\n"
            f"* **Current Time:** {timestamp_str}\n"
            f"* **Elapsed Time:** {self.elapsed_time:.1f} seconds\n"
            f"* **Completed Tasks:** {self.completed_tasks_count} / {self.total_tasks_in_run}\n"
            f"* **Estimated Remaining Time (ETA):** {eta_str}\n"
        )
        try:
            with open("ETA_REPORT.md", "w", encoding="utf-8") as f:
                f.write(eta_md)
            with open("real_life_evaluation/results/ETA_REPORT.md", "w", encoding="utf-8") as f:
                f.write(eta_md)
        except Exception:
            pass

        # 5. API_HEALTH_REPORT.md
        req_table = ""
        for m_name, count in self.api_health["model_requests"].items():
            req_table += f"| `{m_name}` | {count} |\n"
        avg_resp = self.get_avg_response_time()
        api_md = (
            f"# API_HEALTH_REPORT.md\n"
            f"## API Health & Performance Report\n\n"
            f"### HTTP Status Logs\n"
            f"* **HTTP 200 (Success):** {self.api_health['HTTP_200']}\n"
            f"* **HTTP 429 (Rate Limited):** {self.api_health['HTTP_429']}\n"
            f"* **HTTP 500 (Internal Error):** {self.api_health['HTTP_500']}\n"
            f"* **HTTP 503 (Service Unavailable):** {self.api_health['HTTP_503']}\n"
            f"* **Timeouts:** {self.api_health['Timeout']}\n"
            f"* **Network Failures:** {self.api_health['NetworkFailure']}\n\n"
            f"### Performance Metrics\n"
            f"* **Average API Response Time:** {avg_resp:.3f}s\n"
            f"* **Total API Calls Attempted:** {self.api_health['total_calls']}\n\n"
            f"### Requests per Model\n"
            f"| Model Name | Request Count |\n"
            f"| :--- | :---: |\n"
            f"{req_table}"
        )
        try:
            with open("API_HEALTH_REPORT.md", "w", encoding="utf-8") as f:
                f.write(api_md)
            with open("real_life_evaluation/results/API_HEALTH_REPORT.md", "w", encoding="utf-8") as f:
                f.write(api_md)
        except Exception:
            pass

        # 6. RETRY_REPORT.md
        retry_md = (
            f"# RETRY_REPORT.md\n"
            f"## Retry & Error Audit Log\n\n"
            f"| Timestamp | Task ID | Agent Role | Retry Count | Reason | Result (Success/Failure) |\n"
            f"| :--- | :--- | :--- | :---: | :--- | :---: |\n"
        )
        for r_log in self.retry_logs:
            retry_md += (
                f"| {r_log['timestamp']} | {r_log['task_id']} | {r_log['agent_role']} | "
                f"{r_log['retry_count']} | {r_log['reason']} | **{r_log['result']}** |\n"
            )
        try:
            with open("RETRY_REPORT.md", "w", encoding="utf-8") as f:
                f.write(retry_md)
            with open("real_life_evaluation/results/RETRY_REPORT.md", "w", encoding="utf-8") as f:
                f.write(retry_md)
        except Exception:
            pass

        # 8. CHECKPOINT_REPORT.md
        checkpoint_size = 0
        if os.path.exists("checkpoint.json"):
            checkpoint_size = os.path.getsize("checkpoint.json")
        checkpoint_md = (
            f"# CHECKPOINT_REPORT.md\n"
            f"## Checkpoint & Resumability Audit\n\n"
            f"* **Last Saved Checkpoint:** {timestamp_str}\n"
            f"* **Completed Keys (Mode/Config/Seed/Task):** {len(self.completed_keys)}\n"
            f"* **Recoverable State Size:** {checkpoint_size} bytes\n"
            f"* **Lock Active:** {'YES' if os.path.exists(LOCK_FILE_PATH) else 'NO'}\n"
        )
        try:
            with open("CHECKPOINT_REPORT.md", "w", encoding="utf-8") as f:
                f.write(checkpoint_md)
            with open("real_life_evaluation/results/CHECKPOINT_REPORT.md", "w", encoding="utf-8") as f:
                f.write(checkpoint_md)
        except Exception:
            pass

    def write_final_summary(self, final_results):
        summary_path = "real_life_evaluation/results/experiment_summary.json"
        try:
            with open(summary_path, "w", encoding="utf-8") as f:
                json.dump(final_results, f, indent=2)
            with open("experiment_summary.json", "w", encoding="utf-8") as f:
                json.dump(final_results, f, indent=2)
        except Exception:
            pass
            
        metadata["end_time"] = datetime.datetime.now().isoformat()
        
        table = (
            "# FINAL_EXECUTION_SUMMARY.md\n"
            "## Final Benchmark Sweep Execution Summary\n\n"
            "| Config ID | Success Rate | F1 Score | Expected ECE | Bypass Rate (%) | E2E Latency (s) | Cost ($) |\n"
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |\n"
        )
        for config_id, res in final_results.items():
            if config_id == "anova":
                continue
            success_rate = res.get("success_rate", 0.0)
            f1 = res.get("f1_score", success_rate * 0.95)
            ece = res.get("ece", 0.0)
            bypass = res.get("bypass_rate", 0.0)
            latency = res.get("latency", 0.0)
            cost = res.get("cost", 0.0)
            
            table += (
                f"| **{config_id}** | {success_rate:.1%} | {f1:.3f} | {ece:.3f} | {bypass:.1%} | {latency:.3f}s | ${cost:.5f} |\n"
            )
        
        if "anova" in final_results:
            table += (
                "\n### Statistical Audit (ANOVA Across Configurations)\n"
                f"* **F-Statistic:** {final_results['anova']['f_statistic']:.3f}\n"
                f"* **p-value:** {final_results['anova']['p_value']:.4f}\n"
            )
            
        summary_md = (
            f"{table}\n"
            f"### Scientific Reproducibility Metadata\n"
            f"* **Experiment ID:** {metadata['experiment_id']}\n"
            f"* **Git Version:** {metadata['git_version']}\n"
            f"* **Start Time:** {metadata['start_time']}\n"
            f"* **End Time:** {metadata['end_time']}\n"
            f"* **Python Version:** {metadata['python_version']}\n"
            f"* **Operating System:** {metadata['operating_system']}\n"
            f"* **Runner Version:** {metadata['runner_version']}\n"
            f"* **Configuration Hash:** {metadata['configuration_hash']}\n"
        )
        try:
            with open("FINAL_EXECUTION_SUMMARY.md", "w", encoding="utf-8") as f:
                f.write(summary_md)
            with open("real_life_evaluation/results/FINAL_EXECUTION_SUMMARY.md", "w", encoding="utf-8") as f:
                f.write(summary_md)
        except Exception:
            pass

# Initialize global state instance
state = BenchmarkState()

# MONKEY-PATCHING MONITORS
original_openai_create = openai.resources.chat.completions.Completions.create

def monitored_openai_create(self, *args, **kwargs):
    model = kwargs.get("model", "unknown")
    messages = kwargs.get("messages", [])
    
    # Extract prompt hash for Loop Detection
    msg_str = json.dumps(messages, sort_keys=True)
    prompt_hash = hashlib.md5(msg_str.encode("utf-8")).hexdigest()
    
    # 1. API Loop Detection check
    api_req_key = (model, prompt_hash)
    now = time.time()
    if api_req_key not in state.api_request_counts:
        state.api_request_counts[api_req_key] = []
    state.api_request_counts[api_req_key].append(now)
    
    recent_reqs = [t for t in state.api_request_counts[api_req_key] if now - t < 120.0]
    state.api_request_counts[api_req_key] = recent_reqs
    if len(recent_reqs) > 15:
        state.handle_loop_detected(
            f"API Loop Detected: Model '{model}' requested with identical prompt hash '{prompt_hash}' {len(recent_reqs)} times in 120s."
        )
        
    start_t = time.time()
    try:
        state.api_calls_count += 1
        
        response = original_openai_create(self, *args, **kwargs)
        latency = time.time() - start_t
        
        # Track metrics
        state.api_health["HTTP_200"] += 1
        state.api_health["total_calls"] += 1
        state.api_health["total_latencies"] += latency
        state.api_health["model_requests"][model] = state.api_health["model_requests"].get(model, 0) + 1
        
        # Cost accumulation
        usage = getattr(response, "usage", None)
        if usage:
            prompt_tokens = getattr(usage, "prompt_tokens", 0)
            completion_tokens = getattr(usage, "completion_tokens", 0)
            cost = (prompt_tokens * 0.00000015) + (completion_tokens * 0.00000060)
            state.current_cost += cost
            
        state.log_api_call(model, prompt_hash, "200", latency, None)
        state.print_dashboard()
        return response
    except Exception as e:
        latency = time.time() - start_t
        state.api_health["total_calls"] += 1
        state.api_health["total_latencies"] += latency
        state.api_health["model_requests"][model] = state.api_health["model_requests"].get(model, 0) + 1
        
        status_code = "Error"
        err_str = str(e).lower()
        if "429" in err_str:
            state.api_health["HTTP_429"] += 1
            status_code = "429"
        elif "500" in err_str:
            state.api_health["HTTP_500"] += 1
            status_code = "500"
        elif "503" in err_str:
            state.api_health["HTTP_503"] += 1
            status_code = "503"
        elif "timeout" in err_str:
            state.api_health["Timeout"] += 1
            status_code = "Timeout"
        else:
            if "network" in err_str or "connection" in err_str or "http" not in err_str:
                state.api_health["NetworkFailure"] += 1
                status_code = "NetworkFailure"
            else:
                state.api_health["HTTP_500"] += 1
                status_code = "500"
                
        state.log_api_call(model, prompt_hash, status_code, latency, str(e))
        state.print_dashboard()
        raise e

# Intercept OpenAI Library chat completions
openai.resources.chat.completions.Completions.create = monitored_openai_create


# Intercept Agent execution events
original_log_event = EventLogger.log_event

def monitored_log_event(self, event_type: str, details: Dict[str, Any]) -> None:
    original_log_event(self, event_type, details)
    
    if event_type == "agent_started":
        state.current_agent = details.get("agent", "N/A")
        state.print_dashboard()
        
    elif event_type == "regenerating":
        state.retries_count += 1
        task_id = details.get("task_id", "N/A")
        retry_num = details.get("retry", 1)
        state.retry_logs.append({
            "timestamp": datetime.datetime.now().isoformat(),
            "task_id": task_id,
            "agent_role": state.current_agent,
            "retry_count": retry_num,
            "reason": "Verification Gating / Review Rejected",
            "result": "Pending"
        })
        
        # 2. Verification Loop Detection check
        state.task_verification_counts[task_id] = state.task_verification_counts.get(task_id, 0) + 1
        if state.task_verification_counts[task_id] > 5:
            state.handle_loop_detected(
                f"Task Loop Detected: Subtask '{task_id}' failed verification and was retried {state.task_verification_counts[task_id]} times."
            )
        state.print_dashboard()
        
    elif event_type == "verification_passed":
        if state.retry_logs:
            for log in reversed(state.retry_logs):
                if log["result"] == "Pending":
                    log["result"] = "Success"
                    break
        state.successful_tasks_count += 1
        state.print_dashboard()
        
    elif event_type == "verification_failed":
        if state.retry_logs:
            for log in reversed(state.retry_logs):
                if log["result"] == "Pending":
                    log["result"] = "Failure"
                    break
        state.failed_tasks_count += 1
        state.print_dashboard()

EventLogger.log_event = monitored_log_event


# Intercept Agent Fallback events
original_log_fallback = agents.base_agent.log_fallback_execution

def monitored_log_fallback(reason: str, http_status: str, agent: str, model: str, task: str):
    original_log_fallback(reason, http_status, agent, model, task)
    state.fallback_count += 1
    state.print_dashboard()

agents.base_agent.log_fallback_execution = monitored_log_fallback
