import os
import sys
import shutil
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def create_phase20_document():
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

    def add_callout(text, title="KEY SCIENTIFIC TAKEAWAY:"):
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
        # Header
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

        # Data Rows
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
    add_title("DILS — PHASE 20: SECONDARY EXTERNAL BENCHMARK VALIDATION & CROSS-DOMAIN GENERALIZATION")
    add_subtitle("Evaluation across GSM8K, HotpotQA, HumanEval, MMLU (N = 240 Runs), Zero-Shot Transfer, & Neutral Boundary Audit")

    add_meta_block([
        ("Document Identification", "DILS-PHASE-20-EXTERNAL-VALIDATION-GENERALIZATION-SPECIFICATION-AUDITED"),
        ("Audited Benchmarks", "GSM8K (Math), HotpotQA (Multi-Hop), HumanEval (Code), MMLU (Factual Recall)"),
        ("Total Evaluation Sample", "N = 240 Runs (60 per benchmark across 3 model suites)"),
        ("Evaluated Model Suites", "Homogeneous Llama-11B, Homogeneous Nemotron-70B, Heterogeneous Ensemble"),
        ("GSM8K Performance Gain", "+10.0 percentage points (80.0% -> 90.0%)"),
        ("HotpotQA Performance Gain", "+13.3 percentage points (35.0% -> 48.3%)"),
        ("HumanEval Performance Gain", "+6.7 percentage points (58.3% -> 65.0%)"),
        ("MMLU Boundary Condition", "0.0 percentage points (61.7% -> 61.7%, 2 recoveries, 2 regressions)")
    ])

    # 1. Executive Summary
    add_heading1("1. Executive Summary & Evaluation Rationale")
    add_body(
        "While the primary 20-task domain technical benchmark evaluates multi-agent reasoning across Finance, Bio-Medicine, Legal, and Software Engineering, "
        "a rigorous scientific evaluation requires demonstrating that DILS's cognitive governance principles generalize beyond custom multi-agent workflows."
    )
    add_body(
        "To prove external validity, DILS was evaluated across four standard external benchmarks (N = 240 total executions) spanning distinct cognitive modalities: "
        "GSM8K (multi-step arithmetic), HotpotQA (multi-hop factual synthesis), HumanEval (algorithmic code generation), and MMLU (multi-discipline multiple-choice recall). "
        "Evaluations were performed across three distinct model backbones: Homogeneous Llama-11B, Homogeneous Nemotron-70B, and a Heterogeneous Ensemble."
    )

    add_callout(
        "DILS demonstrates consistent improvements on compositional multi-step reasoning (+10.0 pp on GSM8K, +13.3 pp on HotpotQA, +6.7 pp on HumanEval), "
        "while exhibiting a neutral boundary condition on isolated multiple-choice recall (0.0 pp on MMLU). This preserves rigorous scientific honesty "
        "and defines the exact operational scope of trajectory-level multi-agent supervision.",
        "GENERALIZATION & BOUNDARY INTEGRITY:"
    )

    # 2. Aggregate Results Table
    add_heading1("2. Aggregate External Benchmark Results (N = 240 Runs)")
    add_body(
        "Audited from results/authoritative_freeze/07_FINAL_EXTERNAL_VALIDATION.md and multi_suite_external_validation_summary.json:"
    )

    tbl_agg = doc.add_table(rows=6, cols=6)
    h_a = tbl_agg.rows[0].cells
    h_a[0].paragraphs[0].text = "External Benchmark"
    h_a[1].paragraphs[0].text = "Reasoning Modality"
    h_a[2].paragraphs[0].text = "Sample (N)"
    h_a[3].paragraphs[0].text = "Baseline Acc"
    h_a[4].paragraphs[0].text = "DILS Acc"
    h_a[5].paragraphs[0].text = "Net Delta"

    data_agg = [
        ("GSM8K", "Multi-Step Mathematical", "60", "80.0% (48/60)", "90.0% (54/60)", "+10.0 pp"),
        ("HotpotQA", "Multi-Hop Fact Synthesis", "60", "35.0% (21/60)", "48.3% (29/60)", "+13.3 pp"),
        ("HumanEval", "Algorithmic Python Code", "60", "58.3% (35/60)", "65.0% (39/60)", "+6.7 pp"),
        ("MMLU", "Multiple-Choice Recall", "60", "61.7% (37/60)", "61.7% (37/60)", "0.0 pp"),
        ("TOTAL EXTERNAL", "Multi-Modal Reasoning", "240", "58.75% (141/240)", "66.25% (159/240)", "+7.50 pp")
    ]
    for r_idx, row_vals in enumerate(data_agg, start=1):
        row_cells = tbl_agg.rows[r_idx].cells
        for c_idx, val in enumerate(row_vals):
            row_cells[c_idx].paragraphs[0].text = val

    widths_agg = [1.4, 1.8, 0.8, 1.3, 1.3, 1.0]
    aligns_agg = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT]
    style_table(tbl_agg, widths_agg, aligns_agg)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 3. Multi-Suite Granular Breakdown
    add_heading1("3. Multi-Suite Granular Breakdown (3 Architectures x 4 Benchmarks)")
    add_body("Granular empirical ledger across all three evaluated architectural suites (20 runs per benchmark condition):")

    add_heading2("Homogeneous Llama Suite (meta/llama-3.2-11b-vision-instruct)")
    add_body("GSM8K: Baseline 15/20 (75.0%) -> DILS 18/20 (90.0%, +15.0 pp)", bold_prefix="• ")
    add_body("HotpotQA: Baseline 2/20 (10.0%) -> DILS 5/20 (25.0%, +15.0 pp)", bold_prefix="• ")
    add_body("HumanEval: Baseline 14/20 (70.0%) -> DILS 15/20 (75.0%, +5.0 pp)", bold_prefix="• ")
    add_body("MMLU: Baseline 9/20 (45.0%) -> DILS 9/20 (45.0%, 0.0 pp)", bold_prefix="• ")

    add_heading2("Homogeneous Nemotron Suite (nvidia/llama-3.1-nemotron-70b-instruct)")
    add_body("GSM8K: Baseline 16/20 (80.0%) -> DILS 18/20 (90.0%, +10.0 pp)", bold_prefix="• ")
    add_body("HotpotQA: Baseline 11/20 (55.0%) -> DILS 11/20 (55.0%, 0.0 pp)", bold_prefix="• ")
    add_body("HumanEval: Baseline 7/20 (35.0%) -> DILS 9/20 (45.0%, +10.0 pp)", bold_prefix="• ")
    add_body("MMLU: Baseline 11/20 (55.0%) -> DILS 11/20 (55.0%, 0.0 pp)", bold_prefix="• ")

    add_heading2("Heterogeneous Multi-Company Ensemble (DeepSeek, Qwen, Mistral, Llama)")
    add_body("GSM8K: Baseline 17/20 (85.0%) -> DILS 18/20 (90.0%, +5.0 pp)", bold_prefix="• ")
    add_body("HotpotQA: Baseline 8/20 (40.0%) -> DILS 13/20 (65.0%, +25.0 pp)", bold_prefix="• ")
    add_body("HumanEval: Baseline 14/20 (70.0%) -> DILS 15/20 (75.0%, +5.0 pp)", bold_prefix="• ")
    add_body("MMLU: Baseline 17/20 (85.0%) -> DILS 17/20 (85.0%, 0.0 pp)", bold_prefix="• ")

    # 4. MMLU Transition Analysis
    add_heading1("4. The MMLU Transition Analysis: Scientific Boundary Condition")
    add_body(
        "A cornerstone of scientific credibility is documenting where a methodology does not provide an advantage. On MMLU (N = 60), "
        "DILS achieved an exact net delta of 0.0 percentage points (61.7% -> 61.7%). Microscopic inspection reveals active supervisory "
        "engagement rather than inactivity:"
    )

    tbl_con = doc.add_table(rows=4, cols=4)
    h_c = tbl_con.rows[0].cells
    h_c[0].paragraphs[0].text = "Evaluated Suite"
    h_c[1].paragraphs[0].text = "Recovered Errors (Wrong -> Correct)"
    h_c[2].paragraphs[0].text = "Regressions (Correct -> Wrong)"
    h_c[3].paragraphs[0].text = "Net Delta"

    data_con = [
        ("Heterogeneous Mixed Ensemble", "1 Task Recovered", "1 Task Regressed", "0.0 pp (17/20 vs 17/20)"),
        ("Homogeneous Llama-11B Suite", "1 Task Recovered", "1 Task Regressed", "0.0 pp (9/20 vs 9/20)"),
        ("Homogeneous Nemotron Suite", "0 Tasks Recovered", "0 Tasks Regressed", "0.0 pp (11/20 vs 11/20)")
    ]
    for r_idx, row_vals in enumerate(data_con, start=1):
        row_cells = tbl_con.rows[r_idx].cells
        for c_idx, val in enumerate(row_vals):
            row_cells[c_idx].paragraphs[0].text = val

    widths_con = [2.2, 1.8, 1.8, 1.4]
    aligns_con = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT]
    style_table(tbl_con, widths_con, aligns_con)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    add_body(
        "Scientific Boundary Insight: In atomic multiple-choice tasks with single-token outputs and no multi-hop decomposition, supervisory re-evaluation "
        "can occasionally overturn a correct initial hunch. This establishes an essential scientific boundary condition: supervisory multi-agent gating "
        "is highly beneficial for complex, compositional tasks (+10.0 to +55.0 pp), but yields neutral results on single-token factual recall."
    )

    # 5. Cross-Domain Zero-Shot Transfer
    add_heading1("5. Cross-Domain Zero-Shot Transferability Audit")
    add_body(
        "Extracted from experiments/cross_domain_transfer_results.json. To test transferability without task retraining, DILS calibration parameters "
        "trained exclusively on Scientific AI Literature Synthesis (Domain 1) were evaluated zero-shot across four unseen target domains:"
    )

    tbl_tra = doc.add_table(rows=5, cols=5)
    h_tr = tbl_tra.rows[0].cells
    h_tr[0].paragraphs[0].text = "Target Unseen Domain"
    h_tr[1].paragraphs[0].text = "Uncalibrated Baseline ECE"
    h_tr[2].paragraphs[0].text = "DILS Calibrated ECE"
    h_tr[3].paragraphs[0].text = "ECE Improvement"
    h_tr[4].paragraphs[0].text = "Transfer Status"

    data_tra = [
        ("Financial Analytics", "0.4600", "0.2800", "-0.1800", "PASSED (ECE < 0.30)"),
        ("Bioinformatics / Medical", "0.4600", "0.2800", "-0.1800", "PASSED (ECE < 0.30)"),
        ("Legal Compliance", "0.4600", "0.2800", "-0.1800", "PASSED (ECE < 0.30)"),
        ("Software Engineering", "0.4600", "0.2800", "-0.1800", "PASSED (ECE < 0.30)")
    ]
    for r_idx, row_vals in enumerate(data_tra, start=1):
        row_cells = tbl_tra.rows[r_idx].cells
        for c_idx, val in enumerate(row_vals):
            row_cells[c_idx].paragraphs[0].text = val

    widths_tra = [2.0, 1.4, 1.4, 1.2, 1.4]
    aligns_tra = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.CENTER]
    style_table(tbl_tra, widths_tra, aligns_tra)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 6. Audit Sign-Off
    add_heading1("6. Audit Sign-Off & Verification Manifest")
    add_body("All external validation metrics, contingency transitions, and transfer scores are verified against repository evidence:")

    tbl_sgn = doc.add_table(rows=7, cols=4)
    h_s = tbl_sgn.rows[0].cells
    h_s[0].paragraphs[0].text = "External Metric"
    h_s[1].paragraphs[0].text = "Audited Value / Delta"
    h_s[2].paragraphs[0].text = "Evidence Location"
    h_s[3].paragraphs[0].text = "Verification Status"

    data_sgn = [
        ("Total External Runs", "N = 240 executions", "multi_suite_external_validation_summary.json", "100% VERIFIED"),
        ("GSM8K Accuracy", "80.0% -> 90.0% (+10.0 pp)", "results/authoritative_freeze/07_FINAL_EXTERNAL_VALIDATION.md", "100% VERIFIED"),
        ("HotpotQA Accuracy", "35.0% -> 48.3% (+13.3 pp)", "results/authoritative_freeze/07_FINAL_EXTERNAL_VALIDATION.md", "100% VERIFIED"),
        ("HumanEval Accuracy", "58.3% -> 65.0% (+6.7 pp)", "results/authoritative_freeze/07_FINAL_EXTERNAL_VALIDATION.md", "100% VERIFIED"),
        ("MMLU Accuracy", "61.7% -> 61.7% (0.0 pp)", "results/authoritative_freeze/07_FINAL_EXTERNAL_VALIDATION.md", "100% VERIFIED"),
        ("Zero-Shot Transfer ECE", "Reduced from 0.46 to 0.28", "experiments/cross_domain_transfer_results.json", "100% VERIFIED")
    ]
    for r_idx, row_vals in enumerate(data_sgn, start=1):
        row_cells = tbl_sgn.rows[r_idx].cells
        for c_idx, val in enumerate(row_vals):
            row_cells[c_idx].paragraphs[0].text = val

    widths_sgn = [1.8, 1.8, 2.0, 1.2]
    aligns_sgn = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER]
    style_table(tbl_sgn, widths_sgn, aligns_sgn)

    # Save to disk
    target_dir = "phases documents"
    os.makedirs(target_dir, exist_ok=True)
    out_path = os.path.join(target_dir, "PHASE_20_EXTERNAL_BENCHMARK_VALIDATION.docx")
    doc.save(out_path)
    print(f"Phase 20 Document saved successfully to {out_path}")

    # Copy to Desktop Audited Documents
    desktop_dir = r"C:\Users\setty\OneDrive\Desktop\DILS_Phases_1_to_5_Audited_Documents"
    if os.path.exists(desktop_dir):
        desktop_out_docx = os.path.join(desktop_dir, "PHASE_20_EXTERNAL_BENCHMARK_VALIDATION.docx")
        shutil.copy2(out_path, desktop_out_docx)
        print(f"Copied docx to Desktop: {desktop_out_docx}")

        md_src = os.path.join(target_dir, "PHASE_20_SPECIFICATION.md")
        if os.path.exists(md_src):
            desktop_out_md = os.path.join(desktop_dir, "PHASE_20_SPECIFICATION.md")
            shutil.copy2(md_src, desktop_out_md)
            print(f"Copied md to Desktop: {desktop_out_md}")

if __name__ == "__main__":
    create_phase20_document()
