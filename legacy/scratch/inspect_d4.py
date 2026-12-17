import sys
sys.path.insert(0, "Datasets of previouspaper")
import json
from agents.verification_agent import VerificationAgent

with open("Datasets of previouspaper/results/real_external_validation/homogeneous_llama11b/humaneval_checkpoint.json", "r") as f:
    chk = json.load(f)

d4 = chk["dils"][3]
print("Prediction code:")
print(d4["prediction"])
