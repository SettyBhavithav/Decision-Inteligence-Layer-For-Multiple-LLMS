import os
import shutil
import re

base_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project"
desktop_dir = r"c:\Users\setty\OneDrive\Desktop\DILS_Top_10_Deliverables"

os.makedirs(desktop_dir, exist_ok=True)
print(f"Creating top-10 deliverables folder at: {desktop_dir}")

def sanitize_content(content: str) -> str:
    """Sanitize API keys or credentials from file content."""
    # Redact nvapi keys
    content = re.sub(r'nvapi-[A-Za-z0-9_-]+', 'YOUR_NVIDIA_API_KEY_HERE', content)
    # Redact sk-or-v1 keys
    content = re.sub(r'sk-or-v1-[A-Za-z0-9_-]+', 'YOUR_OPENROUTER_API_KEY_HERE', content)
    return content

def safe_copy_file(src: str, dst: str):
    if not os.path.exists(src):
        print(f"Warning: Source file {src} does not exist. Skipping.")
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(src, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()
    sanitized = sanitize_content(content)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(sanitized)
    print(f"Copied & Sanitized: {os.path.basename(src)} -> {dst}")

def safe_copy_tree(src: str, dst: str):
    if not os.path.exists(src):
        print(f"Warning: Source dir {src} does not exist. Skipping.")
        return
    os.makedirs(dst, exist_ok=True)
    for root, dirs, files in os.walk(src):
        # Exclude __pycache__ and .git
        dirs[:] = [d for d in dirs if d not in ["__pycache__", ".git", ".pytest_cache"]]
        for file in files:
            src_file = os.path.join(root, file)
            rel_path = os.path.relpath(src_file, src)
            dst_file = os.path.join(dst, rel_path)
            safe_copy_file(src_file, dst_file)

# 1. Entire evaluation/ folder
safe_copy_tree(os.path.join(base_dir, "evaluation"), os.path.join(desktop_dir, "evaluation"))

# 2. Entire experiments/ folder
safe_copy_tree(os.path.join(base_dir, "experiments"), os.path.join(desktop_dir, "experiments"))

# 3. Entire results/ folder (combining raw results)
safe_copy_tree(os.path.join(base_dir, "FINAL_EVALUATION", "raw_results"), os.path.join(desktop_dir, "results"))

# 4. Entire logs/ folder
safe_copy_tree(os.path.join(base_dir, "FINAL_EVALUATION", "logs"), os.path.join(desktop_dir, "logs"))

# 5. Entire ground_truth/ folder
safe_copy_tree(os.path.join(base_dir, "FINAL_EVALUATION", "ground_truth"), os.path.join(desktop_dir, "ground_truth"))

# 6. agents/base_agent.py
safe_copy_file(os.path.join(base_dir, "agents", "base_agent.py"), os.path.join(desktop_dir, "base_agent.py"))

# 7. verification_agent.py
safe_copy_file(os.path.join(base_dir, "agents", "verification", "verification_agent.py"), os.path.join(desktop_dir, "verification_agent.py"))

# 8. trust_engine.py
safe_copy_file(os.path.join(base_dir, "decision_layer", "trust_engine", "trust_engine.py"), os.path.join(desktop_dir, "trust_engine.py"))

# 9. calibration.py (confidence_estimator.py)
safe_copy_file(os.path.join(base_dir, "decision_layer", "confidence_engine", "confidence_estimator.py"), os.path.join(desktop_dir, "calibration.py"))

# 10. Latest complete project report & thesis files
safe_copy_file(os.path.join(base_dir, "DILS_FINAL_EMPIRICAL_EVALUATION_REPORT.md"), os.path.join(desktop_dir, "DILS_FINAL_EMPIRICAL_EVALUATION_REPORT.md"))
safe_copy_file(os.path.join(base_dir, "FINAL_STATUS.md"), os.path.join(desktop_dir, "FINAL_STATUS.md"))
safe_copy_file(os.path.join(base_dir, "DILS_Q1_IEEE_Transactions_Manuscript.docx"), os.path.join(desktop_dir, "DILS_Q1_IEEE_Transactions_Manuscript.docx"))

print("\nSUCCESS: All 10 prioritized items copied and sanitized to Desktop.")
