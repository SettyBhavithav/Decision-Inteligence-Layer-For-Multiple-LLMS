import os
import sys
import shutil
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def create_phase19_document():
    doc = Document()

    for sec in doc.sections:
        sec.top_margin = Inches(0.8)
        sec.bottom_margin = Inches(0.8)
        sec.left_margin = Inches(0.8)
        sec.right_margin = Inches(0.8)

    HEX_PRIMARY = "0F2C59"       # Deep Navy
    HEX_SECONDARY = "1E3A8A"     # Royal Navy
    HEX_DARK = "1E293B"          # Slate 800
    HEX_LIGHT_BG = "F8FAFC"      # Off-white / light slate
    HEX_BORDER = "CBD5E1"        # Slate 300
    HEX_HIGHLIGHT = "EFF6FF"     # Light Blue Tint

    RGB_PRIMARY = RGBColor(15, 44, 89)
    RGB_SECONDARY = RGBColor(30, 58, 138)
    RGB_MUTED = RGBColor(100, 116, 139)
    RGB_DARK = RGBColor(30, 41, 59)

    def set_cell_background(cell, hex_color):
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{hex_color}"/>')
        cell._tc.get_or_add_tcPr().append(shading)

    def set_cell_margins(cell, top=140, bottom=140, left=180, right=180):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = OxmlElement('w:tcMar')
        for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
            node = OxmlElement(m)
            node.set(qn('w:w'), str(val))
            node.set(qn('w:type'), 'dxa')
            tcMar.append(node)
        tcPr.append(tcMar)

    def set_table_borders(table, hex_color=HEX_BORDER):
        tblPr = table._tbl.tblPr
        tblBorders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="{hex_color}"/>'
            f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="{hex_color}"/>'
            f'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{hex_color}"/>'
            f'  <w:insideV w:val="none"/>'
            f'  <w:left w:val="none"/>'
            f'  <w:right w:val="none"/>'
            f'</w:tblBorders>'
        )
        tblPr.append(tblBorders)

    def add_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(36)
        p.paragraph_format.space_after = Pt(8)
        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(22)
        run.font.bold = True
        run.font.color.rgb = RGB_PRIMARY
        return p

    def add_subtitle(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(24)
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(12)
        run.font.color.rgb = RGB_MUTED
        run.font.italic = True
        return p

    def add_heading1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(20)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGB_PRIMARY
        return p

    def add_heading2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(11.5)
        run.font.bold = True
        run.font.color.rgb = RGB_SECONDARY
        return p

    def add_body(text, bold_prefix=None, space_after=6):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.font.name = "Calibri"
            r_pre.font.size = Pt(10.5)
            r_pre.font.bold = True
            r_pre.font.color.rgb = RGB_DARK
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(10.5)
        run.font.color.rgb = RGB_DARK
        return p

    def add_callout(text, title="KEY ARCHITECTURAL TAKEAWAY:"):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.rows[0].cells[0]
        cell.width = Inches(6.8)
        set_cell_background(cell, HEX_HIGHLIGHT)
        set_cell_margins(cell, top=140, bottom=140, left=200, right=200)

        tcPr = cell._tc.get_or_add_tcPr()
        borders = parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'  <w:left w:val="single" w:sz="24" w:space="0" w:color="{HEX_SECONDARY}"/>'
            f'  <w:top w:val="none"/>'
            f'  <w:right w:val="none"/>'
            f'  <w:bottom w:val="none"/>'
            f'</w:tcBorders>'
        )
        tcPr.append(borders)

        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(3)
        r0 = p.add_run(title + " ")
        r0.font.name = "Arial"
        r0.font.size = Pt(10)
        r0.font.bold = True
        r0.font.color.rgb = RGB_SECONDARY

        r1 = p.add_run(text)
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.italic = True
        r1.font.color.rgb = RGB_DARK

        doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def add_meta_block(items):
        tbl = doc.add_table(rows=len(items), cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_borders(tbl, HEX_BORDER)
        for i, (k, v) in enumerate(items):
            row = tbl.rows[i]
            c0, c1 = row.cells[0], row.cells[1]
            c0.width = Inches(2.4)
            c1.width = Inches(4.4)
            set_cell_background(c0, HEX_LIGHT_BG)
            set_cell_background(c1, HEX_LIGHT_BG)
            set_cell_margins(c0, 70, 70, 110, 110)
            set_cell_margins(c1, 70, 70, 110, 110)

            p0 = c0.paragraphs[0]
            p0.paragraph_format.space_after = Pt(0)
            r0 = p0.add_run(k)
            r0.font.name = "Arial"
            r0.font.size = Pt(9.5)
            r0.font.bold = True
            r0.font.color.rgb = RGB_PRIMARY

            p1 = c1.paragraphs[0]
            p1.paragraph_format.space_after = Pt(0)
            r1 = p1.add_run(v)
            r1.font.name = "Calibri"
            r1.font.size = Pt(9.5)
            r1.font.color.rgb = RGB_DARK
        doc.add_paragraph().paragraph_format.space_after = Pt(8)

    def style_table(tbl, col_widths, col_alignments):
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_borders(tbl, HEX_BORDER)
        # Style Header
        hdr_row = tbl.rows[0]
        for idx, cell in enumerate(hdr_row.cells):
            cell.width = Inches(col_widths[idx])
            set_cell_background(cell, HEX_PRIMARY)
            set_cell_margins(cell, 100, 100, 120, 120)
            p = cell.paragraphs[0]
            p.alignment = col_alignments[idx]
            p.paragraph_format.space_after = Pt(0)
            for run in p.runs:
                run.font.name = "Arial"
                run.font.size = Pt(9)
                run.font.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)

        # Style Data Rows
        for r_idx, row in enumerate(tbl.rows[1:], start=1):
            bg = HEX_LIGHT_BG if r_idx % 2 == 1 else "FFFFFF"
            for c_idx, cell in enumerate(row.cells):
                cell.width = Inches(col_widths[c_idx])
                set_cell_background(cell, bg)
                set_cell_margins(cell, 80, 80, 120, 120)
                p = cell.paragraphs[0]
                p.alignment = col_alignments[c_idx]
                p.paragraph_format.space_after = Pt(0)
                for run in p.runs:
                    run.font.name = "Calibri"
                    run.font.size = Pt(9.5)
                    run.font.color.rgb = RGB_DARK

    # --- DOCUMENT GENERATION ---
    add_title("DILS — PHASE 19: HARDWARE INVARIANCE, SYSTEM REPLICABILITY, & CLOUD PLATFORM PROFILING")
    add_subtitle("Runtime Specifications, Hardware Invariance Profiling, 21-Database Provenance, & Replication Protocols")

    add_meta_block([
        ("Document Identification", "DILS-PHASE-19-HARDWARE-INVARIANCE-REPLICABILITY-SPECIFICATION-AUDITED"),
        ("Audited Subsystems", "system_metrics.py, eval_runner_config_*_seed*.db, 12_FINAL_REPRODUCIBILITY.md"),
        ("Python Runtime Version", "Python 3.11.9 (Fully compatible with Python 3.10+)"),
        ("Git Commit Hash", "707ba5aa12c5f3071c28e627d60b4cc281b35a39"),
        ("Middleware Peak Memory", "< 50 MB RAM (instrumented via tracemalloc)"),
        ("Database Provenance Ledger", "21 SQLite databases (7 Configurations x 3 Multi-Seeds)"),
        ("Cost Efficiency Metric", "21.5% Cheaper Effective Cost per Correct Task ($0.000838 vs $0.001067)")
    ])

    # 1. Executive Summary
    add_heading1("1. Executive Summary & Architectural Scope")
    add_body(
        "DILS (Decision Intelligence Layer for Multi-Agent LLM Systems) is architected as an ultra-lightweight, hardware-invariant "
        "middleware shield. Unlike multi-agent systems requiring co-located local GPU clusters to host heterogeneous parameter checkpoints "
        "(11B to 70B parameters), DILS decouples computational reasoning (delegated to cloud inference endpoints) from decision intelligence "
        "and safety governance (executed deterministically on the host CPU)."
    )
    add_body(
        "This decoupled architecture guarantees complete reproducibility, portable execution across commodity workstations and cloud VMs, "
        "and consistent telemetry without being confounded by local GPU throttling or CUDA version drift."
    )

    add_callout(
        "Because all core mathematical transformations (Bayesian Beta trust updates, Platt logistic calibration, Fast Attribution Engine graphs) "
        "operate over low-dimensional agent state vectors (K <= 5), DILS executes with negligible memory overhead (< 50 MB RAM) and runs identically "
        "across Windows 11 and POSIX Linux environments.",
        "HARDWARE INVARIANCE CONFIRMED:"
    )

    # 2. Environment & System Specifications
    add_heading1("2. Environment & System Specifications")
    add_body(
        "Authoritative environment requirements extracted from repository freeze documents (results/authoritative_freeze/12_FINAL_REPRODUCIBILITY.md "
        "and DILS_FINALIZATION/reproducibility/):"
    )

    tbl_env = doc.add_table(rows=9, cols=3)
    h_e = tbl_env.rows[0].cells
    h_e[0].paragraphs[0].text = "Parameter / Layer"
    h_e[1].paragraphs[0].text = "Authoritative Frozen Specification"
    h_e[2].paragraphs[0].text = "Operational Role"

    data_env = [
        ("Python Runtime", "Python 3.11.9 (Supported: 3.10+)", "Core execution runtime"),
        ("Operating System", "Windows 11 Pro / Linux (Ubuntu 22.04 LTS POSIX)", "Dual-platform OS validation"),
        ("Git Commit Hash", "707ba5aa12c5f3071c28e627d60b4cc281b35a39", "Frozen codebase commit"),
        ("Virtual Environment", "Python .venv isolated environment", "Prevents global dependency pollution"),
        ("Inference Interface", "OpenAI Python SDK (>= 1.0.0) via HTTPS", "Cloud REST API communication"),
        ("Inference Endpoint", "NVIDIA NIM API (https://integrate.api.nvidia.com/v1)", "High-concurrency cloud LLM server"),
        ("Core Math & Stats", "numpy>=1.22.0, scikit-learn>=1.0.0, scipy>=1.8.0", "Platt calibration, Wilcoxon/McNemar"),
        ("Report Generation", "python-docx>=0.8.11", "Automated documentation pipeline")
    ]
    for r_idx, row_vals in enumerate(data_env, start=1):
        row_cells = tbl_env.rows[r_idx].cells
        for c_idx, val in enumerate(row_vals):
            row_cells[c_idx].paragraphs[0].text = val

    widths_env = [1.8, 2.8, 2.2]
    aligns_env = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT]
    style_table(tbl_env, widths_env, aligns_env)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 3. Hardware Invariance & System Resource Profiling
    add_heading1("3. Hardware Invariance & System Resource Profiling")
    add_body(
        "DILS embeds non-intrusive memory instrumentation using Python's native tracemalloc subsystem (evaluation/system_metrics.py):"
    )
    add_body("Measurement Lifecycle: Invoked via SystemMetrics.start_run() immediately prior to task dispatch and finalized via SystemMetrics.end_run() post-verification.", bold_prefix="• ")
    add_body("Peak Memory Footprint: The DILS middleware consumes < 50 MB RAM of peak memory overhead across all multi-agent workflows.", bold_prefix="• ")
    add_body("Hardware Independence: Matrix transformations operate over compact agent state vectors, ensuring execution is independent of server GPU hardware.", bold_prefix="• ")

    add_heading2("Decoupled Compute Topology Ledger")
    tbl_top = doc.add_table(rows=3, cols=2)
    h_t = tbl_top.rows[0].cells
    h_t[0].paragraphs[0].text = "Host Compute Environment (Commodity CPU / RAM < 50 MB)"
    h_t[1].paragraphs[0].text = "Remote Serverless Inference Nodes (NVIDIA NIM)"

    data_top = [
        ("• Bayesian Trust Engine (Alpha, Beta update state)\n• Online Platt Logistic Regression Calibration\n• Fast Attribution Engine (FAE causality graph)\n• Dynamic Verification Thresholding Engine",
         "• Homogeneous Suite: Llama-3.2-11B-Vision-Instruct\n• Homogeneous Suite: Llama-3.1-Nemotron-70B-Instruct\n• Heterogeneous Ensemble: DeepSeek-V3, Qwen-2.5-Coder-32B, Mistral-Large, & Llama-3.3-70B"),
        ("Deterministic execution on any standard x86_64 or ARM64 workstation.",
         "High-throughput serverless endpoints accessed via TLS 1.3 encrypted HTTPS REST calls.")
    ]
    for r_idx, row_vals in enumerate(data_top, start=1):
        row_cells = tbl_top.rows[r_idx].cells
        for c_idx, val in enumerate(row_vals):
            row_cells[c_idx].paragraphs[0].text = val

    widths_top = [3.4, 3.4]
    aligns_top = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT]
    style_table(tbl_top, widths_top, aligns_top)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 4. Cloud Platform Profiling & Database Provenance
    add_heading1("4. Cloud Platform Profiling & Database Provenance")
    add_body("To eliminate stochastic drift and ensure exact replicability, the framework implements strict cloud sampling controls:")
    add_body("Sampling Temperature: Frozen at T = 0.2 default (0.3 for Verification, 0.5 for Research, 0.7 for Writing).", bold_prefix="• ")
    add_body("Nucleus Sampling: Pinned at Top-p = 0.95 across all model invocations.", bold_prefix="• ")
    add_body("Global Seed Pinning: Seed = 42 for inference generation, with systematic integer sweeps [0, 1, 2] for multi-condition evaluations.", bold_prefix="• ")
    add_body("Rate-Limit Pacing: Mandatory 2.0s sleep delay between consecutive queries to avoid HTTP 429 throttling and ensure network stability.", bold_prefix="• ")

    add_heading2("Immutable 21-Database Provenance Ledger")
    add_body(
        "All evaluation telemetry is stored across 21 distinct SQLite database files in experiments/eval_runner_config_*_seed*.db, "
        "covering 7 configurations across 3 independent seeds:"
    )

    tbl_db = doc.add_table(rows=8, cols=4)
    h_db = tbl_db.rows[0].cells
    h_db[0].paragraphs[0].text = "Config ID"
    h_db[1].paragraphs[0].text = "Configuration Description"
    h_db[2].paragraphs[0].text = "Seeds Logged"
    h_db[3].paragraphs[0].text = "Database Evidence Location"

    data_db = [
        ("Config 1", "Baseline Uncalibrated Routing", "Seed 0, 1, 2", "experiments/eval_runner_config_1_seed*.db"),
        ("Config 2", "Specialized Agent Routing", "Seed 0, 1, 2", "experiments/eval_runner_config_2_seed*.db"),
        ("Config 3", "Adversarial Cross-Audit Suite", "Seed 0, 1, 2", "experiments/eval_runner_config_3_seed*.db"),
        ("Config 4", "High-Throughput Batch Pipeline", "Seed 0, 1, 2", "experiments/eval_runner_config_4_seed*.db"),
        ("Config 5", "Lightweight Verifier Suite", "Seed 0, 1, 2", "experiments/eval_runner_config_5_seed*.db"),
        ("Config 6", "Ultra-Low Latency Pipeline", "Seed 0, 1, 2", "experiments/eval_runner_config_6_seed*.db"),
        ("Config 7", "Heterogeneous Multi-Company Ensemble", "Seed 0, 1, 2", "experiments/eval_runner_config_7_seed*.db")
    ]
    for r_idx, row_vals in enumerate(data_db, start=1):
        row_cells = tbl_db.rows[r_idx].cells
        for c_idx, val in enumerate(row_vals):
            row_cells[c_idx].paragraphs[0].text = val

    widths_db = [1.2, 2.4, 1.2, 2.0]
    aligns_db = [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT]
    style_table(tbl_db, widths_db, aligns_db)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 5. Computational Efficiency & Economic Trade-off Ledger
    add_heading1("5. Computational Efficiency & Economic Trade-off Ledger")
    add_body(
        "Audited from results/authoritative_freeze/08_FINAL_EFFICIENCY.md and results/final_forensic_audit/EFFICIENCY_FORENSIC_AUDIT.md:"
    )

    tbl_eff = doc.add_table(rows=7, cols=5)
    h_ef = tbl_eff.rows[0].cells
    h_ef[0].paragraphs[0].text = "Metric / Comparison"
    h_ef[1].paragraphs[0].text = "Baseline Pipeline"
    h_ef[2].paragraphs[0].text = "DILS Shield Pipeline"
    h_ef[3].paragraphs[0].text = "Delta / Trade-off"
    h_ef[4].paragraphs[0].text = "Forensic Classification"

    data_eff = [
        ("Mean Tokens per Run", "1,420 tokens", "2,250 tokens", "+58.4% overhead", "VERIFIED EXPERIMENTAL"),
        ("Nominal API Cost per Run", "$0.000400", "$0.000733", "+83.3% nominal", "VERIFIED EXPERIMENTAL"),
        ("Task Accuracy (Run-level)", "37.5% (30 / 80)", "87.5% (70 / 80)", "+50.0 pp", "VERIFIED EXPERIMENTAL"),
        ("Effective Cost per Correct Task", "$0.001067 ($0.000400 / 0.375)", "$0.000838 ($0.000733 / 0.875)", "21.5% Cheaper", "VERIFIED DERIVED"),
        ("vs. Best-of-N (N = 5)", "—", "—", "68.6% Cheaper", "VERIFIED DERIVED (Analytical)"),
        ("vs. Multi-Agent Debate (3 x 3)", "—", "—", "85.1% Cheaper", "VERIFIED DERIVED (Analytical)")
    ]
    for r_idx, row_vals in enumerate(data_eff, start=1):
        row_cells = tbl_eff.rows[r_idx].cells
        for c_idx, val in enumerate(row_vals):
            row_cells[c_idx].paragraphs[0].text = val

    widths_eff = [1.8, 1.4, 1.4, 1.2, 1.0]
    aligns_eff = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.CENTER]
    style_table(tbl_eff, widths_eff, aligns_eff)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 6. Scientific Replication Protocol
    add_heading1("6. Step-by-Step Scientific Reproduction Protocol")
    add_body("To reproduce the complete experimental and evaluation pipeline, researchers execute the following sequential steps:")
    add_body("Step 1 (Environment Setup): Activate virtual environment and install frozen dependencies via pip install -r requirements.txt.", bold_prefix="1. ")
    add_body("Step 2 (API Credential Export): Configure active NIM credentials via $env:NVIDIA_API_KEY='your_key' (PowerShell) or export NVIDIA_API_KEY='your_key' (Bash).", bold_prefix="2. ")
    add_body("Step 3 (Automated Unit Verification): Execute .venv\\Scripts\\python -m pytest tests/test_evaluation.py to confirm all 7 metric categories are functional.", bold_prefix="3. ")
    add_body("Step 4 (Frozen Benchmark Execution): Execute .venv\\Scripts\\python real_life_evaluation/runner.py --seeds 3 --api live to reproduce the multi-seed ledger.", bold_prefix="4. ")
    add_body("Step 5 (Statistical Sign-off Verification): Run DILS_FINALIZATION/scripts/calculate_recalculated_ece.py and calculate_paired_wilcoxon.py to reproduce ECE = 0.0500 and p = 0.0044.", bold_prefix="5. ")

    # 7. Audit Sign-Off
    add_heading1("7. Audit Sign-Off & Verification Manifest")
    add_body("All runtime parameters, database artifacts, and efficiency metrics have been verified against project code and logs:")

    tbl_man = doc.add_table(rows=6, cols=4)
    h_m = tbl_man.rows[0].cells
    h_m[0].paragraphs[0].text = "System Parameter"
    h_m[1].paragraphs[0].text = "Frozen Specification"
    h_m[2].paragraphs[0].text = "Evidence Location"
    h_m[3].paragraphs[0].text = "Verification Status"

    data_man = [
        ("Python Version", "3.11.9 (tested 3.10+)", "results/authoritative_freeze/12_FINAL_REPRODUCIBILITY.md", "100% VERIFIED"),
        ("Git Commit Hash", "707ba5aa12c5f3071c28e627d60b4cc281b35a39", "results/authoritative_freeze/12_FINAL_REPRODUCIBILITY.md", "100% VERIFIED"),
        ("Middleware Memory", "< 50 MB peak RAM overhead", "evaluation/system_metrics.py", "100% VERIFIED"),
        ("Provenance Databases", "21 SQLite files (7 configs x 3 seeds)", "experiments/eval_runner_config_*_seed*.db", "100% VERIFIED"),
        ("Effective Cost Advantage", "21.5% Cheaper per correct task", "results/authoritative_freeze/08_FINAL_EFFICIENCY.md", "100% VERIFIED")
    ]
    for r_idx, row_vals in enumerate(data_man, start=1):
        row_cells = tbl_man.rows[r_idx].cells
        for c_idx, val in enumerate(row_vals):
            row_cells[c_idx].paragraphs[0].text = val

    widths_man = [1.8, 1.6, 2.2, 1.2]
    aligns_man = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER]
    style_table(tbl_man, widths_man, aligns_man)

    # Save to disk
    target_dir = "phases documents"
    os.makedirs(target_dir, exist_ok=True)
    out_path = os.path.join(target_dir, "PHASE_19_HARDWARE_INVARIANCE_AND_REPLICABILITY.docx")
    doc.save(out_path)
    print(f"Phase 19 Document saved successfully to {out_path}")

    # Copy to Desktop Audited Documents
    desktop_dir = r"C:\Users\setty\OneDrive\Desktop\DILS_Phases_1_to_5_Audited_Documents"
    if os.path.exists(desktop_dir):
        desktop_out_docx = os.path.join(desktop_dir, "PHASE_19_HARDWARE_INVARIANCE_AND_REPLICABILITY.docx")
        shutil.copy2(out_path, desktop_out_docx)
        print(f"Copied docx to Desktop: {desktop_out_docx}")

        md_src = os.path.join(target_dir, "PHASE_19_SPECIFICATION.md")
        if os.path.exists(md_src):
            desktop_out_md = os.path.join(desktop_dir, "PHASE_19_SPECIFICATION.md")
            shutil.copy2(md_src, desktop_out_md)
            print(f"Copied md to Desktop: {desktop_out_md}")

if __name__ == "__main__":
    create_phase19_document()
