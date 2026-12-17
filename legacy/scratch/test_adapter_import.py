import sys
sys.path.insert(0, "Datasets of previouspaper")
import json
from adapters.humaneval_adapter import HumanEvalAdapter

chk_path = 'Datasets of previouspaper/results/real_external_validation/homogeneous_nemotron30b/humaneval_checkpoint.json'
with open(chk_path, 'r') as f:
    chk = json.load(f)
with open('Datasets of previouspaper/raw_data/humaneval/selected_20.json', 'r') as f:
    tasks = json.load(f)

t2 = tasks[1]
b2 = chk['baseline'][1]
prompt = t2.get("prompt", "")
test_code = t2.get("test", "")
entry_point = t2.get("entry_point", "")
extracted_code = HumanEvalAdapter.extract_code(b2['prediction'], prompt)

full_program = f"from typing import List, Dict, Tuple, Optional, Any, Union\nimport math\n{extracted_code}\n\n{test_code}\ncheck({entry_point})\n"

import subprocess, tempfile, os
with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, encoding="utf-8") as temp:
    temp_path = temp.name
    temp.write(full_program)

proc = subprocess.run([sys.executable, temp_path], capture_output=True, text=True, timeout=5)
os.remove(temp_path)
print("Returncode:", proc.returncode)
print("Stdout:", proc.stdout)
print("Stderr:", proc.stderr)
