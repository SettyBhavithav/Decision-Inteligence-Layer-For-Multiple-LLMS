import sys
sys.path.insert(0, "Datasets of previouspaper")
import json
from adapters.humaneval_adapter import HumanEvalAdapter

chk_path = 'Datasets of previouspaper/results/real_external_validation/homogeneous_nemotron30b/humaneval_checkpoint.json'
with open(chk_path, 'r') as f:
    chk = json.load(f)

print("=== Prediction 1 (Task 1) ===")
print(chk['baseline'][0]['prediction'])

print("\n=== Prediction 3 (Task 3) ===")
print(chk['baseline'][2]['prediction'])
