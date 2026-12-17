import os
import shutil
import datetime

base_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project"
final_dir = os.path.join(base_dir, "DILS_FINALIZATION")

subdirs = [
    "audit", "corrected_code", "benchmark", "ground_truth", "experiments",
    "raw_results", "processed_results", "statistics", "figures", "tables",
    "reports", "reproducibility", "manuscript", "archive_previous_results"
]

for sd in subdirs:
    os.makedirs(os.path.join(final_dir, sd), exist_ok=True)

# 1. Create CHANGELOG.md
changelog_path = os.path.join(final_dir, "audit", "CHANGELOG.md")
with open(changelog_path, "w", encoding="utf-8") as f:
    f.write(f"""# DILS Project Finalization Changelog

**Created Date:** {datetime.datetime.now().isoformat()}  
**Repository:** `c:\\Users\\setty\\OneDrive\\Desktop\\Final Year Project\\DILS_FINALIZATION`  

---

## Change Log Entries

### [{datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] PHASE 0: Safe Working Copy Initialized
- Created directory structure under `DILS_FINALIZATION/`.
- Archived historical results, previous TXT reports, and evaluation logs to `DILS_FINALIZATION/archive_previous_results/`.
- Preserved historical source files without deletion or silent mutation.
""")

# 2. Archive previous results into archive_previous_results/
archive_dir = os.path.join(final_dir, "archive_previous_results")

files_to_archive = [
    "DILS_Exhaustive_Raw_Data_and_Math_Audit.txt",
    "DILS_Framework_Defense_and_Ablation_Report.txt",
    "DILS_Master_Experimental_Audit_Report.txt",
    "DILS_Q1_IEEE_Transactions_Manuscript.docx",
    "FINAL_STATUS.md",
    "FINAL_RESULTS.json",
    "FINAL_RESULTS.csv"
]

for fname in files_to_archive:
    src = os.path.join(base_dir, fname)
    if os.path.exists(src):
        shutil.copy(src, os.path.join(archive_dir, fname))

print("PHASE 0 Initialization complete. DILS_FINALIZATION directory established.")
