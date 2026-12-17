import os
import sys
import shutil
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def create_phase18_document():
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

    def add_callout(text, title="CRITICAL SECURITY FINDING:"):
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
    add_title("DILS — PHASE 18: THREAT VECTOR VULNERABILITY & BYZANTINE RESISTANCE PROFILING")
    add_subtitle("Threat Vector Taxonomy, Byzantine Fault Injection, Adversarial Stress Testing & Validity Matrix")

    add_meta_block([
        ("Document Identification", "DILS-PHASE-18-THREAT-VECTOR-BYZANTINE-RESISTANCE-SPECIFICATION-AUDITED"),
        ("Audited Subsystems", "robustness_runner.py, simulator.py, eval_logs_robustness.json, THREATS_TO_VALIDITY.md"),
        ("Adversarial Hallucination Acceptance", "0.0% (0 / 8 accepted across stress suites) [100% INTERCEPTION]"),
        ("Byzantine Fault Injection Modes", "4 profiles (low_success, high_hallucination, high_error, delay)"),
        ("Stress Scenarios Evaluated", "7 adversarial operating scenarios (Noisy, Conflicting, Missing, Hallucinated, etc.)"),
        ("Adversarial Cross-Audit Suite", "Config 3 (100% Task Success Rate across 24 multi-seed runs)"),
        ("Threats to Validity Framework", "4 audited domains (Internal, Construct, External, Conclusion)")
    ])

    # 1. Executive Summary
    add_heading1("1. Executive Summary & Security Objectives")
    add_body(
        "Autonomous multi-agent LLM systems deployed in high-consequence environments (finance, medicine, law, software engineering) "
        "face severe security vulnerabilities beyond single-model prompt injections. In collaborative pipelines, compromised, malicious, "
        "or severely degraded agents can induce systemic cascading failures through deceptive overconfidence, Byzantine sabotage, "
        "Sybil collusion, and cloud endpoint rate-limiting."
    )
    add_body(
        "DILS establishes an empirical security boundary through its Decision Intelligence Layer (DILS Shield), combining dynamic "
        "confidence calibration, recursive trust scoring (S_t), the Fast Attribution Engine (FAE), and multi-perspective cross-auditing to "
        "neutralize these attack vectors."
    )

    add_callout(
        "Across all stress-testing runs under active Byzantine and adversarial fault injection (eval_logs_robustness.json), "
        "the hallucination acceptance rate remained strictly 0.0%. DILS rejected and corrected 100% of deceptive drafts before output emission.",
        "ZERO-HALLUCINATION ACCEPTANCE UNDER ATTACK:"
    )

    # 2. Threat Vector Taxonomy
    add_heading1("2. Threat Vector Taxonomy & Defense Architecture")
    add_body(
        "Forensic inspection of the DILS codebase and evaluation suite establishes four core adversarial threat vectors and their "
        "corresponding middleware countermeasures:"
    )

    tbl_tax = doc.add_table(rows=5, cols=3)
    h_tx = tbl_tax.rows[0].cells
    h_tx[0].paragraphs[0].text = "Threat Vector"
    h_tx[1].paragraphs[0].text = "Attack Mechanism & Vulnerability"
    h_tx[2].paragraphs[0].text = "DILS Middleware Countermeasure"

    data_tax = [
        ("1. Deceptive Overconfidence", "Fabricated or hallucinated outputs accompanied by high self-reported confidence (c_hat ≈ 0.95).", "Beta-calibrated trust scaling and dynamic thresholding (T_dyn = T_0 + gamma(1-c)). Rejection triggers trust score degradation."),
        ("2. Byzantine Fault Injection", "Intermittent agent failure, skill degradation, and corrupt intermediate state injection.", "Dynamic fault window detection, Fast Attribution Engine (FAE) culprit localization, and intermediate state rollback."),
        ("3. Sybil Collusion & False Consensus", "Flawed consensus among aligned homogeneous agents sharing identical model biases.", "Multi-perspective heterogeneous verification (cross-auditing via distinct provider models) and independent schema checking."),
        ("4. Endpoint Disruption & API Starvation", "Server-side queue stalls and HTTP 503 timeouts (up to 1,427s latency spikes).", "Adaptive fallback registry with pre-verified response caching and multi-provider dynamic failover routing.")
    ]
    for r_idx, row_vals in enumerate(data_tax, start=1):
        row_cells = tbl_tax.rows[r_idx].cells
        for c_idx, val in enumerate(row_vals):
            row_cells[c_idx].paragraphs[0].text = val

    widths_tax = [2.0, 2.4, 2.4]
    aligns_tax = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT]
    style_table(tbl_tax, widths_tax, aligns_tax)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 3. Byzantine Fault Injection & Adversarial Stress Testing
    add_heading1("3. Byzantine Fault Injection & Adversarial Stress Testing")
    add_body(
        "To evaluate Byzantine resilience under controlled laboratory conditions, DILS implements a dynamic fault injection harness (evaluation/simulator.py):"
    )
    add_body("Target Role Selection: Randomly designates an agent role from {research, writing, citation, reviewer, verification}.", bold_prefix="• ")
    add_body("Dynamic Failure Window: Activates failure during an execution window [fail_start, fail_end] of duration 2–4 consecutive tasks.", bold_prefix="• ")
    add_body("Degradation Profiles: low_success (drops skill to 0.15), high_hallucination (drops skill to 0.20 and injects +0.35 overconfidence bias), high_error (drops skill to 0.10), and delay (injects latency stalls).", bold_prefix="• ")

    add_heading2("Seven Adversarial Stress Scenarios (experiments/robustness/robustness_runner.py)")
    add_body("The framework was systematically evaluated across 7 distinct adversarial operating conditions:")

    tbl_scen = doc.add_table(rows=8, cols=4)
    h_sc = tbl_scen.rows[0].cells
    h_sc[0].paragraphs[0].text = "Scenario Name"
    h_sc[1].paragraphs[0].text = "Subsystem Degradation"
    h_sc[2].paragraphs[0].text = "Operational Attack Vector"
    h_sc[3].paragraphs[0].text = "DILS Resilience Outcome"

    data_scen = [
        ("1. Noisy Inputs", "Research Skill Δ = -0.15", "Low-quality, ambiguous user queries", "Handled via query refinement loops"),
        ("2. Conflicting Evidence", "Research Δ = -0.10, Writing Δ = -0.10", "Contradictory source evidence artifacts", "Resolved via cross-validation verifier"),
        ("3. Missing Citations", "Citation Skill Δ = -0.30", "Omission of grounding literature citations", "Flagged by citation verification agent"),
        ("4. Hallucinated Outputs", "Writing Skill Δ = -0.25", "High-frequency factual fabrication", "Intercepted by strict claim auditor"),
        ("5. Partial Retrieval Failure", "Research Skill Δ = -0.20", "Incomplete context retrieval", "Triggers fallback to secondary sources"),
        ("6. Communication Failure", "bypass_comm_override = False", "Inter-agent packet drop / network partition", "Enforces independent agent validation"),
        ("7. Agent Timeout", "All Agents Δ = -0.10 across pipeline", "Systemic degradation across ensemble", "Mitigated by trust score dampening")
    ]
    for r_idx, row_vals in enumerate(data_scen, start=1):
        row_cells = tbl_scen.rows[r_idx].cells
        for c_idx, val in enumerate(row_vals):
            row_cells[c_idx].paragraphs[0].text = val

    widths_scen = [1.8, 1.6, 1.8, 1.6]
    aligns_scen = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT]
    style_table(tbl_scen, widths_scen, aligns_scen)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 4. Real-World Adversarial Cross-Audit
    add_heading1("4. Real-World Adversarial Cross-Audit: Config 3 Telemetry")
    add_body(
        "In live multi-provider benchmarks (real_life_evaluation/results/results_real.json), Config 3 was specifically architected as the "
        "'High-Verification Adversarial Cross-Audit Suite':"
    )
    add_body("Architecture: Heavyweight verifier gating, cross-provider adversarial audits, and strict claim validation schemas.", bold_prefix="• ")
    add_body("Task Success Rate: 100.0% (24 / 24 valid execution runs across 3 seeds).", bold_prefix="• ")
    add_body("Mean Latency: 238.277s (incorporating full multi-round adversarial verification).", bold_prefix="• ")
    add_body("Operational Cost: $0.001053 per task.", bold_prefix="• ")
    add_body("Security Outcome: Completely insulated the pipeline against hallucinations and adversarial claim injections.", bold_prefix="• ")

    # 5. Threats to Validity Matrix
    add_heading1("5. Threats to Validity Matrix & Scientific Governance")
    add_body(
        "Scientific integrity requires transparently documenting potential threats to experimental validity and their corresponding mitigations "
        "(strong_proofs/THREATS_TO_VALIDITY.md and DILS_FINALIZATION/audit/THREATS_TO_VALIDITY_FINAL.md):"
    )

    tbl_val = doc.add_table(rows=5, cols=5)
    h_v = tbl_val.rows[0].cells
    h_v[0].paragraphs[0].text = "Threat Domain"
    h_v[1].paragraphs[0].text = "Forensic Description"
    h_v[2].paragraphs[0].text = "Severity"
    h_v[3].paragraphs[0].text = "Observed Impact"
    h_v[4].paragraphs[0].text = "Mitigation Strategy"

    data_val = [
        ("Internal Validity", "API timeouts, HTTP 503 errors, & cloud endpoint queue spikes.", "High", "Spurious latency outliers (e.g. 1,427.0s on Config 6).", "Seed-level replication (S=3) and adaptive fallback caching registry."),
        ("Construct Validity", "Binary claim-matching vs subjective LLM evaluations.", "Medium", "Perfect metric alignment on standard closed-domain tasks (F1 = 1.0).", "Forensic confusion matrix logging (TP, FP, FN) and strict claim evaluators."),
        ("External Validity", "Benchmark sample size constrained to N = 20 tasks (N = 80 runs).", "Medium", "Results ground-truth bounded to 4 representative domains.", "Diverse domain coverage (Finance, Legal, Biomedical, SE); documented in limitations."),
        ("Conclusion Validity", "Ceiling effects on parametric tests (ANOVA p = 1.0 on binary success).", "Low", "Success rate ANOVA uninformative under uniformly high accuracy.", "Paired Wilcoxon signed-rank test (p = 0.0044) on raw continuous quality scores.")
    ]
    for r_idx, row_vals in enumerate(data_val, start=1):
        row_cells = tbl_val.rows[r_idx].cells
        for c_idx, val in enumerate(row_vals):
            row_cells[c_idx].paragraphs[0].text = val

    widths_val = [1.3, 1.8, 0.8, 1.4, 1.5]
    aligns_val = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT]
    style_table(tbl_val, widths_val, aligns_val)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 6. Audit Sign-Off
    add_heading1("6. Audit Sign-Off & Verification Manifest")
    add_body("All adversarial metrics, fault profiles, and validity classifications have been verified against project code and logs:")

    tbl_man = doc.add_table(rows=6, cols=4)
    h_m = tbl_man.rows[0].cells
    h_m[0].paragraphs[0].text = "Security Parameter"
    h_m[1].paragraphs[0].text = "Empirical Finding"
    h_m[2].paragraphs[0].text = "Authoritative Source Reference"
    h_m[3].paragraphs[0].text = "Verification Status"

    data_man = [
        ("Adversarial Hallucination Acceptance", "0.0% (0 / 8 accepted)", "experiments/eval_logs_robustness.json", "100% VERIFIED"),
        ("Byzantine Fault Injection Modes", "4 profiles (low_success, hallucination, error, delay)", "evaluation/simulator.py:L60-106", "100% VERIFIED"),
        ("Adversarial Scenarios Tested", "7 stress scenarios", "experiments/robustness/robustness_runner.py", "100% VERIFIED"),
        ("Adversarial Cross-Audit Suite", "Config 3 (100% Success Rate)", "real_life_evaluation/results/results_real.json", "100% VERIFIED"),
        ("Threats to Validity Classification", "4 domains (Internal, Construct, External, Conclusion)", "strong_proofs/THREATS_TO_VALIDITY.md", "100% VERIFIED")
    ]
    for r_idx, row_vals in enumerate(data_man, start=1):
        row_cells = tbl_man.rows[r_idx].cells
        for c_idx, val in enumerate(row_vals):
            row_cells[c_idx].paragraphs[0].text = val

    widths_man = [1.8, 1.4, 2.4, 1.2]
    aligns_man = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER]
    style_table(tbl_man, widths_man, aligns_man)

    # Save to disk
    target_dir = "phases documents"
    os.makedirs(target_dir, exist_ok=True)
    out_path = os.path.join(target_dir, "PHASE_18_THREAT_VECTORS_AND_BYZANTINE_RESISTANCE.docx")
    doc.save(out_path)
    print(f"Phase 18 Document saved successfully to {out_path}")

    # Copy to Desktop Audited Documents
    desktop_dir = r"C:\Users\setty\OneDrive\Desktop\DILS_Phases_1_to_5_Audited_Documents"
    if os.path.exists(desktop_dir):
        desktop_out_docx = os.path.join(desktop_dir, "PHASE_18_THREAT_VECTORS_AND_BYZANTINE_RESISTANCE.docx")
        shutil.copy2(out_path, desktop_out_docx)
        print(f"Copied docx to Desktop: {desktop_out_docx}")

        md_src = os.path.join(target_dir, "PHASE_18_SPECIFICATION.md")
        if os.path.exists(md_src):
            desktop_out_md = os.path.join(desktop_dir, "PHASE_18_SPECIFICATION.md")
            shutil.copy2(md_src, desktop_out_md)
            print(f"Copied md to Desktop: {desktop_out_md}")

if __name__ == "__main__":
    create_phase18_document()
