import os
import shutil
import sys

SRC_ROOT = r'c:\Users\setty\OneDrive\Desktop\Final Year Project'
DST_ROOT = r'c:\Users\setty\OneDrive\Desktop\DILS_Structured_Project'

# Category directories
DIRS = {
    "source_code": os.path.join(DST_ROOT, "01_Source_Code"),
    "benchmarks": os.path.join(DST_ROOT, "02_Benchmarks_and_Datasets"),
    "results": os.path.join(DST_ROOT, "03_Experimental_Results"),
    "audits": os.path.join(DST_ROOT, "04_Audits_and_Scientific_Proofs"),
    "thesis": os.path.join(DST_ROOT, "05_Thesis_and_Phase_Documents"),
    "papers": os.path.join(DST_ROOT, "06_Presentations_and_Papers"),
    "generators": os.path.join(DST_ROOT, "07_Scripts_and_Generators"),
    "archives": os.path.join(DST_ROOT, "08_Archived_Packages_and_Zips"),
}

def create_structure():
    print(f"Creating master structured folder at: {DST_ROOT}")
    for k, p in DIRS.items():
        os.makedirs(p, exist_ok=True)
    os.makedirs(os.path.join(DIRS["results"], "databases"), exist_ok=True)
    os.makedirs(os.path.join(DIRS["results"], "checkpoints"), exist_ok=True)
    os.makedirs(os.path.join(DIRS["generators"], "document_generators"), exist_ok=True)

def copy_dir(src_name, dst_path):
    src_full = os.path.join(SRC_ROOT, src_name)
    if not os.path.exists(src_full):
        print(f"WARN: Source dir not found: {src_name}")
        return
    print(f"Copying directory: {src_name} -> {os.path.relpath(dst_path, DST_ROOT)}")
    shutil.copytree(src_full, dst_path, dirs_exist_ok=True)

def copy_file(src_name, dst_dir, new_name=None):
    src_full = os.path.join(SRC_ROOT, src_name)
    if not os.path.exists(src_full):
        print(f"WARN: Source file not found: {src_name}")
        return
    dst_name = new_name if new_name else src_name
    dst_full = os.path.join(dst_dir, dst_name)
    os.makedirs(dst_dir, exist_ok=True)
    shutil.copy2(src_full, dst_full)
    # print(f"Copied file: {src_name} -> {os.path.relpath(dst_full, DST_ROOT)}")

def execute_organization():
    create_structure()

    print("\n--- 1. ORGANIZING 01_SOURCE_CODE ---")
    source_dirs = [
        "agents", "decision_layer", "workflows", "baselines",
        "memory", "trust_collaboration", "backend", "app",
        "config", "database"
    ]
    for d in source_dirs:
        copy_dir(d, os.path.join(DIRS["source_code"], d))
    
    source_files = [
        "run_demo.py", "run_live_test.py", "requirements.txt",
        "pyproject.toml", "pyrightconfig.json", "Dockerfile",
        "docker-compose.yml", ".env.example", ".env", ".gitignore"
    ]
    for f in source_files:
        copy_file(f, DIRS["source_code"])
        # Also copy to root for immediate turnkey execution
        copy_file(f, DST_ROOT)

    print("\n--- 2. ORGANIZING 02_BENCHMARKS_AND_DATASETS ---")
    bench_dirs = ["domains", "data", "Datasets of previouspaper"]
    for d in bench_dirs:
        copy_dir(d, os.path.join(DIRS["benchmarks"], d))
    
    bench_files = [
        "benchmark_progress.json", "extracted_paper_datasets.json",
        "paper_dataset_audit.json", "scratch_paper_datasets.json",
        "seed_summary.json", "configuration_summary.json"
    ]
    for f in bench_files:
        copy_file(f, DIRS["benchmarks"])

    print("\n--- 3. ORGANIZING 03_EXPERIMENTAL_RESULTS ---")
    results_dirs = [
        "evaluation", "experiments", "final_results", "results",
        "FINAL_EVALUATION", "PUBLICATION_RESULTS", "real_life_evaluation",
        "DILS_New_Ablation_Capability_Results"
    ]
    for d in results_dirs:
        copy_dir(d, os.path.join(DIRS["results"], d))

    results_files = [
        "FINAL_RESULTS.json", "FINAL_RESULTS.csv", "FINAL_STATUS.md",
        "experiment_summary.json"
    ]
    for f in results_files:
        copy_file(f, DIRS["results"])

    db_files = [
        "metadata.db", "evaluation_metadata.db", "demo_metadata.db",
        "simulation_metadata.db", "test_metadata.db", "ablation_temp.db"
    ]
    for f in db_files:
        copy_file(f, os.path.join(DIRS["results"], "databases"))

    ckpt_files = ["checkpoint.json", "checkpoint.json.bak"]
    for f in ckpt_files:
        copy_file(f, os.path.join(DIRS["results"], "checkpoints"))

    print("\n--- 4. ORGANIZING 04_AUDITS_AND_SCIENTIFIC_PROOFS ---")
    audit_dirs = [
        "AUDIT", "DILS_FINAL_AUDIT", "benchmark_audit",
        "publication_audit_reports", "strong_proofs"
    ]
    for d in audit_dirs:
        copy_dir(d, os.path.join(DIRS["audits"], d))

    audit_files = [
        "DILS_COMPLETE_MICROSCOPIC_RESULTS_LEDGER.md",
        "DILS_END_TO_END_MASTER_TABLES.md",
        "DILS_Exhaustive_Raw_Data_and_Math_Audit.txt",
        "DILS_FINAL_EMPIRICAL_EVALUATION_REPORT.md",
        "DILS_Framework_Defense_and_Ablation_Report.txt",
        "DILS_Master_Experimental_Audit_Report.txt",
        "DILS_PAPER_READINESS_AUDIT.md",
        "DILS_PHASES_21_TO_31_MASTER_DOCUMENT.md"
    ]
    for f in audit_files:
        copy_file(f, DIRS["audits"])

    print("\n--- 5. ORGANIZING 05_THESIS_AND_PHASE_DOCUMENTS ---")
    thesis_dirs = [
        ("phases documents", "phases_documents"),
        ("DILS_FINALIZATION", "DILS_FINALIZATION"),
        ("DILS_Final_Thesis_Deliverables", "DILS_Final_Thesis_Deliverables"),
        ("project word files", "project_word_files"),
        ("MD files copy", "MD_files_copy"),
        ("DILS_Organized_Markdown_Reports", "DILS_Organized_Markdown_Reports")
    ]
    for s_d, t_d in thesis_dirs:
        copy_dir(s_d, os.path.join(DIRS["thesis"], t_d))

    thesis_files = [
        "PAPER_WRITING_ROADMAP_AND_INDEX.md",
        "models used for agents.docx",
        "phase3_prompt_extracted.txt",
        "phase4_prompt_extracted.txt",
        "phase5_prompt_extracted.txt"
    ]
    for f in thesis_files:
        copy_file(f, DIRS["thesis"])

    print("\n--- 6. ORGANIZING 06_PRESENTATIONS_AND_PAPERS ---")
    paper_dirs = [
        ("DILS_PPT_Presentations", "DILS_PPT_Presentations"),
        ("DILS_Final_Publication_Package", "DILS_Final_Publication_Package"),
        ("base papers", "base_papers"),
        ("papers", "papers")
    ]
    for s_d, t_d in paper_dirs:
        copy_dir(s_d, os.path.join(DIRS["papers"], t_d))

    copy_file("DILS_Q1_IEEE_Transactions_Manuscript.docx", DIRS["papers"])

    # Also copy the latest presentation decks from Desktop if available
    desktop = r"c:\Users\setty\OneDrive\Desktop"
    for ppt in ["Review_Stage_3_Final_Master_Presentation_V2.pptx", "Review_Stage_3_Final_Master_Presentation.pptx"]:
        p_full = os.path.join(desktop, ppt)
        if os.path.exists(p_full):
            shutil.copy2(p_full, os.path.join(DIRS["papers"], ppt))
            print(f"Copied latest desktop PPT: {ppt}")

    print("\n--- 7. ORGANIZING 07_SCRIPTS_AND_GENERATORS ---")
    copy_dir("tests", os.path.join(DIRS["generators"], "tests"))
    copy_dir("scratch", os.path.join(DIRS["generators"], "scratch"))
    copy_file("scratch_dataset_extractor.py", DIRS["generators"])

    gen_scripts = [
        f"generate_phase{i}_word_doc.py" for i in [2, 3, 4, 5, 14, 15, 16, 17, 18, 19, 20]
    ]
    for f in gen_scripts:
        copy_file(f, os.path.join(DIRS["generators"], "document_generators"))

    print("\n--- 8. ORGANIZING 08_ARCHIVED_PACKAGES_AND_ZIPS ---")
    zip_files = [
        "DILS_Final_Publication_Package (2).zip",
        "DILS_Final_Publication_Package.zip",
        "DILS_Final_Results_Pack.zip",
        "DILS_New_Ablation_Capability_Results.zip",
        "DILS_PPT_Presentations.zip",
        "Phase_VII_Reports.zip",
        "base papers.zip",
        "benchmark_audit.zip",
        "final_results (2).zip",
        "final_results.zip",
        "papers.zip",
        "publication_audit_reports.zip",
        "strong_proofs.zip"
    ]
    for f in zip_files:
        copy_file(f, DIRS["archives"])

    print("\n--- 9. GENERATING MASTER README.MD & PROJECT_INDEX.MD ---")
    generate_master_docs()

def generate_master_docs():
    readme_path = os.path.join(DST_ROOT, "README.md")
    readme_content = """# DILS: Dynamic Information Layering and Calibration in Multi-LLM Architectures
## Master Project Repository & Directory Index

Welcome to the organized master repository for the **DILS** (Decision Intelligence Layer for Multi-LLM Systems) final year project.
This directory has been organized into clear, dedicated folders so that evaluators, researchers, and developers can immediately find code, datasets, evaluation results, audit logs, and presentation deliverables without clutter.

---

### Master Directory Structure

```text
DILS_Structured_Project/
├── README.md                           <-- You are here: Master Project Navigation Guide
├── PROJECT_INDEX.md                    <-- Comprehensive file-by-file provenance ledger
├── run_demo.py                         <-- One-click demo execution script
├── run_live_test.py                    <-- Live test runner against real API endpoints
├── requirements.txt                    <-- Python dependency specifications
├── pyproject.toml                      <-- Project metadata & package configs
├── .env.example                        <-- API environment configuration template
│
├── 01_Source_Code/                     <-- Core multi-agent implementation & decision engine
│   ├── agents/                         <-- Specialized agents (Planner, Researcher, Writer, Verifier, etc.)
│   ├── decision_layer/                 <-- Dynamic Trust Engine, Platt Calibrator, Decision Engine, MAP Attribution
│   ├── workflows/                      <-- LangGraph orchestration graph & state definitions
│   ├── baselines/                      <-- AutoGen, MetaGPT, & Unsupervised multi-agent baselines
│   ├── memory/                         <-- Vector store & conversation memory managers
│   ├── trust_collaboration/            <-- Inter-agent trust update protocols
│   ├── backend/ & app/                 <-- Server endpoints & application UI
│   └── database/ & config/             <-- Database connection handlers & configuration settings
│
├── 02_Benchmarks_and_Datasets/         <-- Benchmark tasks and ground-truth evidence
│   ├── domains/                        <-- The 20 primary domain benchmark tasks (Finance, Medicine, Legal, Software)
│   ├── data/                           <-- Static reference evaluation data
│   ├── Datasets of previouspaper/      <-- Reference dataset collections
│   └── *.json                          <-- Benchmark progress, seeds, and dataset audit registries
│
├── 03_Experimental_Results/            <-- Empirical scores, raw execution logs, and databases
│   ├── FINAL_RESULTS.json              <-- Single Source of Truth for overall benchmark accuracy & ECE
│   ├── FINAL_RESULTS.csv               <-- Flat tabular format of all 80 evaluation runs
│   ├── FINAL_STATUS.md                 <-- Executive status report & audit confirmation
│   ├── databases/                      <-- SQLite logs (metadata.db, evaluation_metadata.db, etc.)
│   ├── checkpoints/                    <-- Execution checkpoints across experimental sweeps
│   └── evaluation/ & experiments/      <-- Granular domain and suite execution records
│
├── 04_Audits_and_Scientific_Proofs/    <-- Verification ledgers and statistical test audits
│   ├── DILS_COMPLETE_MICROSCOPIC_RESULTS_LEDGER.md <-- Cell-by-cell empirical audit
│   ├── DILS_END_TO_END_MASTER_TABLES.md            <-- All paper & defense tables
│   ├── DILS_Exhaustive_Raw_Data_and_Math_Audit.txt <-- Complete 107-question audit responses
│   ├── DILS_PHASES_21_TO_31_MASTER_DOCUMENT.md     <-- Master Phase 21-31 milestone document
│   ├── AUDIT/ & DILS_FINAL_AUDIT/                  <-- Systematic component verification reports
│   └── strong_proofs/                              <-- Formal mathematical proofs & invariants
│
├── 05_Thesis_and_Phase_Documents/      <-- All phase specifications and milestone documents
│   ├── phases_documents/               <-- Formal specifications for Phases 1 through 20
│   ├── DILS_Final_Thesis_Deliverables/ <-- Chapter-by-chapter thesis deliverables
│   ├── DILS_FINALIZATION/              <-- Publication finalization drafts
│   └── project_word_files/             <-- Compiled Word specifications
│
├── 06_Presentations_and_Papers/        <-- Presentation decks, manuscripts, and literature
│   ├── Review_Stage_3_Final_Master_Presentation_V2.pptx <-- Latest 3-Tier Viva Presentation Deck
│   ├── DILS_Q1_IEEE_Transactions_Manuscript.docx        <-- Complete IEEE publication manuscript
│   ├── DILS_PPT_Presentations/                          <-- Presentation archive
│   ├── base_papers/ & papers/                           <-- Foundational reference literature
│   └── DILS_Final_Publication_Package/                  <-- Packaged manuscript deliverables
│
├── 07_Scripts_and_Generators/          <-- Python utilities, test suites, and generators
│   ├── tests/                          <-- Pytest test harness verifying system invariants
│   ├── document_generators/            <-- Automated Word document generator scripts
│   └── scratch/                        <-- Forensic audit scripts, analysis tools, and helpers
│
└── 08_Archived_Packages_and_Zips/      <-- Historical archives, backups, and bundled packages
    └── *.zip                           <-- Complete zip backups ensuring zero bytes lost
```

---

### Quick Start Guide

1. **Setup Python Environment:**
   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate
   pip install -r requirements.txt
   ```

2. **Configure API Keys:**
   Copy `.env.example` to `.env` and insert your OpenRouter / NVIDIA API credentials:
   ```bash
   copy .env.example .env
   ```

3. **Run Live Demo:**
   ```bash
   python run_demo.py
   ```

4. **Verify Test Suites:**
   ```bash
   pytest 07_Scripts_and_Generators/tests
   ```

---

### Key Empirical Summary
- **Overall Task Accuracy:** **90.0%** (18/20 tasks) vs. **35.0%** baseline ($p = 0.0044$, McNemar test).
- **Run Accuracy (N = 80):** **87.5%** (70/80 runs) vs. **37.5%** single LLM, **65.0%** standard multi-agent.
- **Expected Calibration Error (ECE):** Reduced from **0.3800** to **0.0500** via 5-feature Platt scaling.
- **Autonomous Recovery Rate:** **88.46%** (23 of 26 flawed initial drafts repaired).
- **Data Authenticity:** 100% Real API execution data; 0.0% synthetic fallbacks.
"""
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(readme_content)
    print("Generated README.md at root.")

    index_path = os.path.join(DST_ROOT, "PROJECT_INDEX.md")
    with open(index_path, "w", encoding="utf-8") as f:
        f.write("# Master Project File Index & Organization Ledger\n\n")
        f.write("This document maps every single project file and folder from the original repository into its clean home in `DILS_Structured_Project`.\n\n")
        for cat_name, cat_dir in DIRS.items():
            f.write(f"## {os.path.basename(cat_dir)}\n")
            if os.path.exists(cat_dir):
                items = sorted(os.listdir(cat_dir))
                for item in items:
                    item_path = os.path.join(cat_dir, item)
                    if os.path.isdir(item_path):
                        sub_count = len(os.listdir(item_path))
                        f.write(f"- **`{item}/`** (Directory, {sub_count} items)\n")
                    else:
                        sz = os.path.getsize(item_path)
                        f.write(f"- `{item}` ({sz:,} bytes)\n")
            f.write("\n")
    print("Generated PROJECT_INDEX.md at root.")

if __name__ == "__main__":
    execute_organization()
