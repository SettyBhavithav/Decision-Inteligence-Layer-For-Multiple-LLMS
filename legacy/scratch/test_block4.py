import sys
sys.path.insert(0, "Datasets of previouspaper")
import json
import re

chk_path = 'Datasets of previouspaper/results/real_external_validation/homogeneous_nemotron30b/humaneval_checkpoint.json'
with open(chk_path, 'r') as f:
    chk = json.load(f)
with open('Datasets of previouspaper/raw_data/humaneval/selected_20.json', 'r') as f:
    tasks = json.load(f)

t3 = tasks[2]
p3 = chk['baseline'][2]['prediction']
entry = t3['entry_point']

matches = re.findall(r'```(?:python)?\s*([\s\S]*?)```', p3, re.IGNORECASE)
found = None
for m in reversed(matches):
    if f"def {entry}" in m:
        found = m.strip()
        break

print("Found function implementation:")
print(found[:300])

from adapters.humaneval_adapter import HumanEvalAdapter
test_code = t3.get("test", "")
typing_header = "from typing import List, Dict, Tuple, Optional, Any, Union\nimport math\n"
full_program = f"{typing_header}\n{found}\n\n{test_code}\ncheck({entry})\n"

import subprocess, tempfile, os
with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, encoding="utf-8") as temp:
    temp_path = temp.name
    temp.write(full_program)

proc = subprocess.run([sys.executable, temp_path], capture_output=True, text=True, timeout=5)
os.remove(temp_path)
print("Returncode:", proc.returncode)
print("Stderr:", proc.stderr)
