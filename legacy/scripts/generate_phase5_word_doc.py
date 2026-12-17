import os
import sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def create_phase5_document():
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
        p.paragraph_format.space_before = Pt(40)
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
        p.paragraph_format.space_after = Pt(30)
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(12)
        run.font.color.rgb = RGB_MUTED
        run.font.italic = True
        return p

    def add_meta_block(items):
        tbl = doc.add_table(rows=len(items), cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_borders(tbl, HEX_BORDER)
        for i, (k, v) in enumerate(items):
            row = tbl.rows[i]
            c0, c1 = row.cells[0], row.cells[1]
            c0.width = Inches(2.2)
            c1.width = Inches(4.6)
            set_cell_background(c0, HEX_LIGHT_BG)
            set_cell_background(c1, HEX_LIGHT_BG)
            set_cell_margins(c0, 80, 80, 120, 120)
            set_cell_margins(c1, 80, 80, 120, 120)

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
        doc.add_paragraph().paragraph_format.space_after = Pt(16)

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGB_PRIMARY
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(11.5)
        run.font.bold = True
        run.font.color.rgb = RGB_SECONDARY
        return p

    def add_p(text, bold_prefix=None, space_after=5):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            br = p.add_run(bold_prefix)
            br.font.name = "Calibri"
            br.font.size = Pt(10)
            br.font.bold = True
            br.font.color.rgb = RGB_DARK
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(10)
        run.font.color.rgb = RGB_DARK
        return p

    def add_bullet(text, bold_prefix=None):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            br = p.add_run(bold_prefix)
            br.font.name = "Calibri"
            br.font.size = Pt(10)
            br.font.bold = True
            br.font.color.rgb = RGB_DARK
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(10)
        run.font.color.rgb = RGB_DARK
        return p

    def add_code_block(code_text):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        cell.width = Inches(6.8)
        set_cell_background(cell, "F1F5F9")
        set_cell_margins(cell, 120, 120, 160, 160)
        set_table_borders(tbl, "CBD5E1")
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        run = p.add_run(code_text)
        run.font.name = "Consolas"
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(15, 23, 42)
        doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # --- COVER / HEADER ---
    add_title("PHASE 5: AGENT INTELLIGENCE SPECIFICATION (AIS)")
    add_subtitle("Formal Operational Roles, Lifecycle Contracts, Communication Envelopes & Memory Protocols")

    metadata_items = [
        ("Project Title:", "Confidence-Calibrated Trust-Aware Dynamic Collaboration Framework (DILS)"),
        ("Document Classification:", "DILS-PHASE-05-AIS-AUDITED"),
        ("Target Venues:", "IEEE Transactions on Neural Networks & Learning Systems (TNNLS) / Q1 Journals"),
        ("Codebase Root:", "c:\\Users\\setty\\OneDrive\\Desktop\\Final Year Project"),
        ("Verification Status:", "Strictly Source-Code Verified (agents/, decision_layer/, workflows/graph.py)"),
        ("Author / Engineering Lead:", "Senior AI/ML Research Engineer & Experimental Auditor")
    ]
    add_meta_block(metadata_items)

    # --- SECTION 1: OBJECTIVE ---
    add_h1("1. Objective & Behavioral Philosophy")
    add_p(
        "The objective of the Agent Intelligence Specification (AIS) is to establish strict computational boundaries, "
        "interaction contracts, memory permissions, and decision authority for every AI agent participating in DILS. "
        "Unlike traditional Multi-Agent Systems (such as unconstrained AutoGen chat loops or rigid MetaGPT SOPs), "
        "DILS enforces mediated collaboration: no agent communicates directly with another agent without passing through "
        "the Decision Intelligence Layer."
    )
    add_bullet("Each agent executes strictly one specialized responsibility, ensuring explainability and modularity.", "Single Responsibility Principle: ")
    add_bullet("Every agent self-reports a raw confidence estimate which is mathematically calibrated via Platt Scaling.", "Confidence Awareness: ")
    add_bullet("Agents do not possess equal authority; their influence is dynamically weighted by their historical Bayesian trust score.", "Trust-Weighted Authority: ")
    add_bullet("Any failing or low-confidence response triggers an in-flight retry loop before propagating down the pipeline.", "In-Flight Recovery: ")

    # --- SECTION 2: CORE AGENT PROFILES ---
    add_h1("2. Core Agent Specifications")
    add_p("The framework defines six specialized core agents coordinated by the FrameworkOrchestrator:")

    agents_data = [
        ("Planner Agent", "agents/planner/", "Read-Only", "Decomposes complex user queries into ordered subtask graphs, assesses difficulty, and selects executing agents."),
        ("Research Agent", "agents/research/", "Read & Write", "Extracts factual domain evidence, retrieves knowledge chunks, and gathers empirical data."),
        ("Writing Agent", "agents/writing/", "Read & Write", "Synthesizes research evidence into professional, structured drafts adhering to domain formatting rules."),
        ("Citation Agent", "agents/citation/", "Read-Only", "Validates bibliographic references, cross-references citations against source evidence, and formats IEEE/APA citations."),
        ("Reviewer Agent", "agents/reviewer/", "Read-Only", "Performs adversarial critique, identifies logical flaws, detects omissions, and provides actionable revision feedback."),
        ("Verification Agent", "agents/verification/", "Read-Only", "Conducts Natural Language Inference (NLI) fact-matching against ground truth to detect hallucinations.")
    ]

    tbl_agents = doc.add_table(rows=len(agents_data) + 1, cols=4)
    tbl_agents.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_agents, HEX_BORDER)

    a_hdrs = ["Agent Persona", "Implementation Path", "Memory Access", "Primary Operational Responsibility"]
    a_widths = [Inches(1.4), Inches(1.5), Inches(1.1), Inches(2.8)]

    for c_idx, h_text in enumerate(a_hdrs):
        c = tbl_agents.rows[0].cells[c_idx]
        c.width = a_widths[c_idx]
        set_cell_background(c, HEX_PRIMARY)
        set_cell_margins(c, 100, 100, 120, 120)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.name = "Arial"
        r.font.size = Pt(9)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, row_data in enumerate(agents_data):
        row = tbl_agents.rows[r_idx + 1]
        bg = HEX_LIGHT_BG if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            c = row.cells[c_idx]
            c.width = a_widths[c_idx]
            set_cell_background(c, bg)
            set_cell_margins(c, 80, 80, 120, 120)
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = "Calibri"
            r.font.size = Pt(8.5)
            if c_idx == 0:
                r.font.bold = True
                r.font.color.rgb = RGB_PRIMARY
            else:
                r.font.color.rgb = RGB_DARK

    doc.add_page_break()

    # --- SECTION 3: DECISION INTELLIGENCE LAYER ---
    add_h1("3. Decision Intelligence Layer (Research Middleware)")
    add_p(
        "The Decision Intelligence Layer (DIL) is NOT an agent; it is the core algorithmic contribution of this research. "
        "It acts as an autonomous middleware intercepting every agent transition:"
    )
    add_bullet("Maps raw LLM confidence to empirical accuracy via post-hoc logistic regression (audited ECE = 0.0500).", "1. Confidence Estimator: ")
    add_bullet("Tracks dynamic agent reliability via conjugate Beta distributions with temporal decay lambda=0.95.", "2. Bayesian Trust Engine: ")
    add_bullet("Computes Composite Decision Index (CDI = C_hat x T_i) and enforces dual-threshold gating (accept >= 0.75, verify >= 0.50).", "3. Dual-Gated Decision Engine: ")
    add_bullet("Isolates earliest counterfactual failure steps and penalizes culprit agent priors.", "4. Failure Attribution Engine: ")

    # --- SECTION 4: COMMUNICATION ENVELOPE ---
    add_h1("4. Standardized Communication Envelope")
    add_p("Every inter-agent message conforms to an explicit JSON schema guaranteeing auditability and type safety:")

    comm_envelope_json = """{
  "task_id": "task_dils_042",
  "subtask_id": "subtask_002",
  "agent_id": "agent_research_01",
  "agent_name": "ResearchAgent",
  "timestamp": "2026-09-12T23:15:00Z",
  "input_payload": { "query": "Extract clinical trial efficacy metrics" },
  "output_payload": { "findings": "5-year Overall Survival 31.9% vs 16.3%" },
  "raw_confidence": 0.88,
  "calibrated_confidence": 0.812,
  "agent_trust": 0.865,
  "composite_decision_index": 0.702,
  "gate_decision": "VERIFY",
  "execution_status": "SUCCESS"
}"""
    add_code_block(comm_envelope_json)

    # --- SECTION 5: MEMORY POLICY ---
    add_h1("5. Least-Privilege Memory Access Policy")
    add_p("To prevent context corruption and hallucination bleeding, DILS enforces a strict memory access matrix:")

    mem_data = [
        ("Planner Agent", "Read-Only", "No Write Access", "Reads historical run traces; cannot alter state."),
        ("Research Agent", "Read & Write", "Write to Short-Term", "Writes extracted evidence chunks to working context."),
        ("Writing Agent", "Read & Write", "Write to Short-Term", "Reads evidence; writes intermediate technical drafts."),
        ("Citation Agent", "Read-Only", "No Write Access", "Reads draft and literature references; outputs citation map."),
        ("Reviewer Agent", "Read-Only", "No Write Access", "Inspects draft; generates critique report without mutating memory."),
        ("Verification Agent", "Read-Only", "No Write Access", "Compares assertions against ground truth; writes no state."),
        ("Decision Layer", "Full Read/Write", "Ledger Updates", "Updates trust parameters, calibration logs, and gate histories.")
    ]

    tbl_mem = doc.add_table(rows=len(mem_data) + 1, cols=4)
    tbl_mem.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_mem, HEX_BORDER)

    m_hdrs = ["Agent Persona", "Memory Permission", "Write Boundary", "Operational Guardrail"]
    m_widths = [Inches(1.5), Inches(1.3), Inches(1.5), Inches(2.5)]

    for c_idx, h_text in enumerate(m_hdrs):
        c = tbl_mem.rows[0].cells[c_idx]
        c.width = m_widths[c_idx]
        set_cell_background(c, HEX_PRIMARY)
        set_cell_margins(c, 100, 100, 120, 120)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.name = "Arial"
        r.font.size = Pt(9)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, row_data in enumerate(mem_data):
        row = tbl_mem.rows[r_idx + 1]
        bg = HEX_LIGHT_BG if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            c = row.cells[c_idx]
            c.width = m_widths[c_idx]
            set_cell_background(c, bg)
            set_cell_margins(c, 80, 80, 120, 120)
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = "Calibri"
            r.font.size = Pt(8.5)
            if c_idx == 0:
                r.font.bold = True
                r.font.color.rgb = RGB_PRIMARY
            else:
                r.font.color.rgb = RGB_DARK

    doc.add_page_break()

    # --- SECTION 6: MODEL ALLOCATION & PROMPT STRATEGY ---
    add_h1("6. Model Allocation & Prompt Specialization Strategy")
    add_p(
        "DILS employs prompt-driven persona specialization over a shared LLM gateway (LiteLLM), minimizing infrastructure cost "
        "while maximizing domain competence:"
    )
    add_bullet("Defines the agent's professional identity, cognitive boundaries, and tone.", "System Prompt: ")
    add_bullet("Supplies the decomposed subtask instructions and expected output schemas.", "Task Prompt: ")
    add_bullet("Injects validated factual claims retrieved from ShortTermMemory.", "Context Prompt: ")
    add_bullet("Forces the agent to self-assess its output and produce a raw confidence score C_raw in [0.0, 1.0].", "Confidence Self-Assessment: ")

    # --- SECTION 7: CONCLUSION & CERTIFICATION ---
    add_h1("7. Conclusion & Specification Certification")
    add_p(
        "The Agent Intelligence Specification defined in Phase 5 provides an explicit, auditable blueprint for all interacting agents. "
        "By channeling every interaction through the Decision Intelligence Layer, DILS eliminates error cascades, "
        "mitigates overconfidence, and establishes mathematically verified multi-agent collaboration."
    )

    out_path = r"c:\Users\setty\OneDrive\Desktop\Final Year Project\PHASE_5_AGENT_INTELLIGENCE_SPECIFICATION.docx"
    doc.save(out_path)
    print(f"Successfully generated Phase 5 Word document at: {out_path}")

if __name__ == "__main__":
    create_phase5_document()
