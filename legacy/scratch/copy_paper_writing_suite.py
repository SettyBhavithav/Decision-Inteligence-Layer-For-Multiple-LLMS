import os
import shutil

src_root = r"c:\Users\setty\OneDrive\Desktop\Final Year Project"
desktop = r"c:\Users\setty\OneDrive\Desktop"
dest_root = r"c:\Users\setty\OneDrive\Desktop\DILS_Paper_Writing_and_Phases_Files"
artifacts_dir = r"C:\Users\setty\.gemini\antigravity-ide\brain\2f55686a-9956-4ee1-b9a4-027a3178d723"

# Subdirectories to create in destination
subdirs = {
    "phases": os.path.join(dest_root, "01_All_Phases_Documents_and_Specifications"),
    "manuscripts": os.path.join(dest_root, "02_Research_Paper_Manuscripts_and_Drafts"),
    "literature": os.path.join(dest_root, "03_Cited_Base_Papers_and_Literature"),
    "audits_proofs": os.path.join(dest_root, "04_Publication_Audits_Math_Proofs_and_Methodology"),
    "results": os.path.join(dest_root, "05_Master_Empirical_Results_and_Ablation_Tables"),
    "visuals": os.path.join(dest_root, "06_Presentations_Architecture_Diagrams_and_Visuals"),
    "all_markdown_reports": os.path.join(dest_root, "07_Comprehensive_Markdown_Reports_Archive")
}

for s in subdirs.values():
    os.makedirs(s, exist_ok=True)

allowed_exts = {'.docx', '.pdf', '.md', '.txt', '.csv', '.json', '.pptx', '.png', '.jpg', '.jpeg', '.svg'}
forbidden_exts = {'.py', '.pyc', '.sh', '.bat', '.ps1', '.ts', '.js', '.css', '.html', '.log', '.git'}

copied_counts = {k: 0 for k in subdirs.keys()}
copied_files = []

def copy_file(src, dst_dir, category, subfolder=""):
    if not os.path.isfile(src):
        return
    ext = os.path.splitext(src)[1].lower()
    if ext not in allowed_exts or ext in forbidden_exts:
        return
    
    target_dir = os.path.join(subdirs[category], subfolder)
    os.makedirs(target_dir, exist_ok=True)
    dst = os.path.join(target_dir, os.path.basename(src))
    shutil.copy2(src, dst)
    copied_counts[category] += 1
    copied_files.append((category, os.path.relpath(dst, dest_root)))

def copy_dir(src_dir, category, subfolder=""):
    if not os.path.exists(src_dir):
        return
    for root, dirs, files in os.walk(src_dir):
        # skip virtual envs or git
        dirs[:] = [d for d in dirs if d not in ['.venv', '.git', '__pycache__', 'node_modules']]
        rel_to_src = os.path.relpath(root, src_dir)
        target_sub = os.path.join(subfolder, rel_to_src) if rel_to_src != "." else subfolder
        for f in files:
            src_file = os.path.join(root, f)
            copy_file(src_file, None, category, target_sub)

print("Starting categorized copying of paper and phase documents...")

# 1. PHASES
print("Copying phase files...")
copy_dir(os.path.join(src_root, "phases documents"), "phases", "phases_documents")
copy_dir(os.path.join(src_root, "DILS_Final_Thesis_Deliverables"), "phases", "thesis_deliverables")
# Root phase files
for f in os.listdir(src_root):
    if "phase" in f.lower() and os.path.splitext(f)[1].lower() in allowed_exts:
        copy_file(os.path.join(src_root, f), None, "phases", "root_phase_specs")
if os.path.exists(os.path.join(src_root, "DILS_FINALIZATION", "DILS_PHASES_21_TO_31_MASTER_DOCUMENT.md")):
    copy_file(os.path.join(src_root, "DILS_FINALIZATION", "DILS_PHASES_21_TO_31_MASTER_DOCUMENT.md"), None, "phases", "master_specs")
# Desktop loose phase files
for f in os.listdir(desktop):
    if f.startswith("PHASE_") and os.path.splitext(f)[1].lower() in allowed_exts:
        copy_file(os.path.join(desktop, f), None, "phases", "desktop_phase_specs")

# 2. MANUSCRIPTS & PAPER DRAFTS
print("Copying manuscripts & drafts...")
manuscript_files = [
    os.path.join(src_root, "DILS_Q1_IEEE_Transactions_Manuscript.docx"),
    os.path.join(src_root, "models used for agents.docx"),
    os.path.join(desktop, "DILS_Reference_Papers_and_Improvements.docx"),
    os.path.join(desktop, "q1_journal_comprehensive_report.md"),
    os.path.join(desktop, "DILS_Complete_Project_Summary.pdf"),
    os.path.join(desktop, "Decision Intelligence Layer for Multi.pdf")
]
for mf in manuscript_files:
    if os.path.exists(mf):
        copy_file(mf, None, "manuscripts")

copy_dir(os.path.join(src_root, "project word files"), "manuscripts", "project_word_files")

# 3. LITERATURE & BASE PAPERS
print("Copying literature & base papers...")
copy_dir(os.path.join(src_root, "base papers"), "literature", "base_papers")
copy_dir(os.path.join(src_root, "papers"), "literature", "papers_repository")
copy_dir(os.path.join(src_root, "Datasets of previouspaper"), "literature", "datasets_of_previous_papers")
for f in ["paper_dataset_audit.json", "extracted_paper_datasets.json", "scratch_paper_datasets.json"]:
    p = os.path.join(src_root, f)
    if os.path.exists(p):
        copy_file(p, None, "literature", "dataset_audits")

# 4. PUBLICATION AUDITS, PROOFS & METHODOLOGY
print("Copying publication audits & proofs...")
copy_dir(os.path.join(src_root, "DILS_Final_Publication_Package"), "audits_proofs", "publication_package")
copy_dir(os.path.join(src_root, "publication_audit_reports"), "audits_proofs", "publication_audit_reports")
copy_dir(os.path.join(src_root, "AUDIT"), "audits_proofs", "code_and_system_audits")
copy_dir(os.path.join(src_root, "benchmark_audit"), "audits_proofs", "benchmark_audit")
copy_dir(os.path.join(src_root, "strong_proofs"), "audits_proofs", "mathematical_and_empirical_proofs")

root_audits = [
    "DILS_PAPER_READINESS_AUDIT.md",
    "DILS_Master_Experimental_Audit_Report.txt",
    "DILS_Exhaustive_Raw_Data_and_Math_Audit.txt",
    "DILS_Framework_Defense_and_Ablation_Report.txt",
    "DILS_FINAL_EMPIRICAL_EVALUATION_REPORT.md",
    "FINAL_STATUS.md"
]
for ra in root_audits:
    p = os.path.join(src_root, ra)
    if os.path.exists(p):
        copy_file(p, None, "audits_proofs", "master_reports")

for art in ["final_project_summary.md", "mathematical_validation.md", "ablation_analysis.md", "AUDIT.md"]:
    p = os.path.join(artifacts_dir, art)
    if os.path.exists(p):
        copy_file(p, None, "audits_proofs", "artifact_validations")

# 5. MASTER RESULTS & ABLATION TABLES
print("Copying master empirical results & tables...")
result_files = [
    os.path.join(src_root, "FINAL_RESULTS.csv"),
    os.path.join(src_root, "FINAL_RESULTS.json"),
    os.path.join(src_root, "DILS_COMPLETE_MICROSCOPIC_RESULTS_LEDGER.md"),
    os.path.join(src_root, "DILS_END_TO_END_MASTER_TABLES.md"),
    os.path.join(src_root, "benchmark_progress.json"),
    os.path.join(src_root, "configuration_summary.json"),
    os.path.join(src_root, "seed_summary.json"),
    os.path.join(src_root, "experiment_summary.json")
]
for rf in result_files:
    if os.path.exists(rf):
        copy_file(rf, None, "results", "master_tables")

copy_dir(os.path.join(src_root, "DILS_New_Ablation_Capability_Results"), "results", "ablation_capability_results")
copy_dir(os.path.join(src_root, "PUBLICATION_RESULTS"), "results", "publication_results")

# Copy key summary results from final_results (non-code)
copy_dir(os.path.join(src_root, "final_results"), "results", "final_results_data")

# 6. PRESENTATIONS & VISUALS
print("Copying presentations and diagrams...")
copy_dir(os.path.join(src_root, "DILS_PPT_Presentations"), "visuals", "presentations")
diagram = os.path.join(artifacts_dir, "dils_architecture_flowchart_1783518302786.png")
if os.path.exists(diagram):
    copy_file(diagram, None, "visuals", "architecture_diagrams")

# 7. COMPREHENSIVE MARKDOWN REPORTS ARCHIVE
print("Copying markdown reports archive...")
copy_dir(os.path.join(src_root, "MD files copy"), "all_markdown_reports", "markdown_reports_archive")
copy_dir(os.path.join(src_root, "DILS_Organized_Markdown_Reports"), "all_markdown_reports", "organized_reports")

print("\nCopy operation completed successfully!")
for k, count in copied_counts.items():
    print(f" - {k}: {count} files copied")
print(f"Total files copied: {sum(copied_counts.values())}")
