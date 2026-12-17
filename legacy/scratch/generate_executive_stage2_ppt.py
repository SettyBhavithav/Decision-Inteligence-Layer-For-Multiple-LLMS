import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

output_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project\DILS_PPT_Presentations"
assets_dir = os.path.join(output_dir, "assets")
os.makedirs(output_dir, exist_ok=True)
pptx_path = os.path.join(output_dir, "Review_Stage_2_Design_Phase_Visual.pptx")

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Professional Palette
NAVY_DARK = RGBColor(0x0F, 0x17, 0x2A)
SLATE_BG = RGBColor(0xF8, 0xFA, 0xFC)
ACCENT_BLUE = RGBColor(0x1D, 0x4E, 0x89)
ACCENT_CYAN = RGBColor(0x02, 0x84, 0xC7)
CARD_BG = RGBColor(0xFF, 0xFF, 0xFF)
CARD_BORDER = RGBColor(0xCB, 0xD5, 0xE1)
TEXT_DARK = RGBColor(0x1E, 0x29, 0x3B)
TEXT_MUTED = RGBColor(0x64, 0x74, 0x8B)
EMERALD = RGBColor(0x05, 0x96, 0x69)

def set_bg(slide):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = SLATE_BG

def add_header(slide, title_text, subtitle_text="Review Stage 2: System Architecture, Workflow Design & Methodology"):
    box = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(11.733), Inches(0.95))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.name = "Arial"
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = ACCENT_BLUE
    
    p2 = tf.add_paragraph()
    p2.text = subtitle_text
    p2.font.name = "Arial"
    p2.font.size = Pt(11.5)
    p2.font.color.rgb = TEXT_MUTED
    p2.space_before = Pt(3)

def add_card(slide, left, top, width, height, title, points, header_color=ACCENT_BLUE):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = CARD_BG
    shape.line.color.rgb = CARD_BORDER
    shape.line.width = Pt(1.5)
    
    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.2)
    tf.margin_right = Inches(0.2)
    tf.margin_top = Inches(0.2)
    tf.margin_bottom = Inches(0.2)
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = "Arial"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = header_color
    p.space_after = Pt(8)
    
    for pt in points:
        p_pt = tf.add_paragraph()
        p_pt.text = f"•  {pt}"
        p_pt.font.name = "Arial"
        p_pt.font.size = Pt(11)
        p_pt.font.color.rgb = TEXT_DARK
        p_pt.space_after = Pt(5)

# SLIDE 1: Title Slide (Executive Dark Theme)
slide1 = prs.slides.add_slide(blank_layout)
set_bg(slide1)
t_box = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.1), Inches(11.733), Inches(5.3))
t_box.fill.solid()
t_box.fill.fore_color.rgb = NAVY_DARK
t_box.line.fill.background()

tf1 = t_box.text_frame
tf1.word_wrap = True
tf1.margin_left = Inches(0.6)
tf1.margin_top = Inches(0.7)

p = tf1.paragraphs[0]
p.text = "REVIEW STAGE 2: DESIGN PHASE (20 MARKS)"
p.font.name = "Arial"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = ACCENT_CYAN
p.space_after = Pt(12)

p2 = tf1.add_paragraph()
p2.text = "Dynamic Intelligence & Dynamic Trust Control Framework for Multi-Agent LLM Orchestration (DILS)"
p2.font.name = "Arial"
p2.font.size = Pt(25)
p2.font.bold = True
p2.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
p2.space_after = Pt(16)

p3 = tf1.add_paragraph()
p3.text = "Materials, Methods, Tools, Baseline Benchmarking & Proposed System Architecture"
p3.font.name = "Arial"
p3.font.size = Pt(15)
p3.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)
p3.space_after = Pt(30)

p4 = tf1.add_paragraph()
p4.text = "Domain: Artificial Intelligence & Multi-Agent Systems  |  Status: Architecture & Workflow Approved"
p4.font.name = "Arial"
p4.font.size = Pt(13)
p4.font.bold = True
p4.font.color.rgb = EMERALD

slide1.notes_slide.notes_text_frame.text = "Good morning panel members. Today we present Review Stage 2 (Design Phase) for DILS. We cover our materials, finalized tools, baseline benchmark analysis, and complete system architecture."

# SLIDE 2: Project Overview & Objectives
slide2 = prs.slides.add_slide(blank_layout)
set_bg(slide2)
add_header(slide2, "1. Project Overview & Research Objectives")
add_card(slide2, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.4), "Current Industry Limitations", [
    "Uncalibrated LLM Confidence: Models self-report 95% confidence while hallucinating.",
    "Cascading Failure Propagation: In AutoGen/MetaGPT, 1 early error ruins the full agent trace.",
    "Evaluator Style Bias: LLM evaluators favor verbose writing over factual correctness.",
    "High Latency & Token Overhead: Multi-agent loops waste tokens on simple tasks."
], ACCENT_BLUE)
add_card(slide2, Inches(6.9), Inches(1.5), Inches(5.6), Inches(5.4), "Proposed DILS Framework Solutions", [
    "Platt-Scaled Calibration: Reduces Expected Calibration Error (ECE) to 0.29.",
    "Dynamic Agent Trust Scorecards: Penalizes failing agents online to block error drift.",
    "MAP Failure Attribution: Localizes the exact culprit agent causing trace errors with 100% precision.",
    "Complexity-Aware Bypassing: Bypasses non-essential steps, saving 8.8% token budget."
], EMERALD)

# SLIDE 3: Materials, Tools & Platforms Finalized
slide3 = prs.slides.add_slide(blank_layout)
set_bg(slide3)
add_header(slide3, "2. Tools, Platforms & Software Stack Finalization", "Rubric Target: Tools and Platforms Finalized & Environment Setup Complete")
add_card(slide3, Inches(0.8), Inches(1.5), Inches(3.6), Inches(5.4), "Core Engine Stack", [
    "Python 3.11: Async execution environment.",
    "LiteLLM & OpenAI SDK: Provider router with automatic failover.",
    "NVIDIA NIM API: Multi-model hosting infrastructure.",
    "Pydantic v2: Strict JSON schema validation."
], ACCENT_BLUE)
add_card(slide3, Inches(4.8), Inches(1.5), Inches(3.6), Inches(5.4), "Heterogeneous LLMs", [
    "Meta Llama-3.1-8B: Primary agent role execution.",
    "Step-3.5-Flash: Rapid NLI claim verification.",
    "Nemotron-4-340B: Complex reasoning decomposition.",
    "Gemma-2B: Lightweight role execution."
], ACCENT_CYAN)
add_card(slide3, Inches(8.8), Inches(1.5), Inches(3.6), Inches(5.4), "Database & Testing", [
    "SQLite metadata.db: State & telemetry store.",
    "llm_cache_v2.json: Cache isolation system.",
    "Pytest Suite (99 Tests): Full unit & stress test coverage.",
    "SciPy & NumPy: Statistical hypothesis tests."
], EMERALD)

# SLIDE 4: Datasets Identified & Materials
slide4 = prs.slides.add_slide(blank_layout)
set_bg(slide4)
add_header(slide4, "3. Datasets & Ground-Truth Knowledge Materials", "Rubric Target: Datasets Identified & Ground-Truth Verification Corpus Finalized")
add_card(slide4, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.4), "Task Benchmark Dataset (N=25)", [
    "Domain QA (5 Tasks): Technical domain queries (e.g. quantum, bio-info).",
    "Technical Writing (5 Tasks): Multi-section report generation.",
    "Scientific Synthesis (5 Tasks): Literature survey & paper comparison.",
    "Multi-Source Analysis (5 Tasks): Multi-step reasoning aggregation.",
    "Fact Audit (5 Tasks): High-hallucination risk verification prompts."
], ACCENT_BLUE)
add_card(slide4, Inches(6.9), Inches(1.5), Inches(5.6), Inches(5.4), "28-Paper Literature Corpus", [
    "Indexed Repository: 28 seminal research papers in retrieval_manager.py.",
    "Core Papers: Wei et al. (CoT), Wang et al. (Self-Consistency), Guo et al. (Calibration), Zheng et al. (LLM-as-a-Judge).",
    "Ground-Truth NLI Evaluation: Independent verifier checks factual entailment.",
    "Truth Dominant Weighting: 60% Factual Entailment, 25% Query Relevance, 15% Structural Completeness."
], EMERALD)

# SLIDE 5: Existing Algorithms Analysis & Baseline Chart (VISUAL EMBEDDED)
slide5 = prs.slides.add_slide(blank_layout)
set_bg(slide5)
add_header(slide5, "4. Existing Algorithms Analysis & Baseline Benchmarking", "Rubric Target: Existing Algorithms Implemented & Benchmark Comparison")
add_card(slide5, Inches(0.8), Inches(1.5), Inches(4.5), Inches(5.4), "Implemented Baselines Analysis", [
    "1. Unsupervised Control Baseline:",
    "   Direct multi-step execution without calibration. High hallucination rate (28.0%) and ECE (0.48).",
    "2. Official AutoGen Baseline:",
    "   Open-ended conversation loop (Wu et al. 2023). Prone to infinite loops; success caps at 78.0%.",
    "3. Official MetaGPT Baseline:",
    "   Static SOP framework (Hong et al. 2023). Rigid execution paths; lacks dynamic failure attribution.",
    "4. Proposed DILS Framework:",
    "   Achieves 100% success, ECE 0.29, and <2.0% error rate."
], ACCENT_BLUE)
# Embed baseline comparison bar chart
chart_path = os.path.join(assets_dir, "baseline_comparison_chart.png")
if os.path.exists(chart_path):
    slide5.shapes.add_picture(chart_path, Inches(5.5), Inches(1.5), Inches(7.0), Inches(5.4))

# SLIDE 6: Proposed System Architecture (VISUAL EMBEDDED)
slide6 = prs.slides.add_slide(blank_layout)
set_bg(slide6)
add_header(slide6, "5. Proposed DILS System Architecture", "Rubric Target: Architecture / Block Diagram of Proposed System Finalized")
arch_path = os.path.join(assets_dir, "dils_architecture_block_diagram.png")
if os.path.exists(arch_path):
    slide6.shapes.add_picture(arch_path, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.4))

# SLIDE 7: Workflow & Module Design
slide7 = prs.slides.add_slide(blank_layout)
set_bg(slide7)
add_header(slide7, "6. Workflow & Topological Module Design", "Rubric Target: Workflow and Module Design Approved & Execution Graph Finalized")
add_card(slide7, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.4), "Topological Execution Path (DAG)", [
    "Step 1: Intent Analysis -> Planner decomposes task into subtasks.",
    "Step 2: Factual Retrieval -> ResearchAgent queries 28-paper repository.",
    "Step 3: Synthesis -> WritingAgent generates outline and IEEE draft.",
    "Step 4: Citation Resolution -> CitationAgent matches placeholders to DOIs.",
    "Step 5: Quality Audit -> Reviewer checks formatting completeness.",
    "Step 6: NLI Verification Gate -> VerificationAgent audits claim entailment."
], ACCENT_BLUE)
add_card(slide7, Inches(6.9), Inches(1.5), Inches(5.6), Inches(5.4), "Dynamic Routing & Self-Correction", [
    "Complexity-Aware Bypassing: Evaluates query complexity at runtime; simple queries bypass Citation/Reviewer nodes, saving 8.8% tokens.",
    "Self-Correction Retry Loop: If NLI score < 0.70, triggers targeted re-execution of faulty subtask.",
    "API Resilience Backoff: Exponential backoff (1s, 2s, 4s, 8s) + key failover achieves 100% completion during outages."
], EMERALD)

# SLIDE 8: Core Algorithmic Formulations (VISUAL EMBEDDED)
slide8 = prs.slides.add_slide(blank_layout)
set_bg(slide8)
add_header(slide8, "7. Core Calibration & Decision Algorithms", "Rubric Target: Algorithmic Formulations & Mathematical Rigor Finalized")
add_card(slide8, Inches(0.8), Inches(1.5), Inches(5.2), Inches(5.4), "Platt Scaling & Dynamic Trust Formulations", [
    "Platt Scaling Logit Equation:",
    "  z = (w1 * c_self) + (w2 * c_struct) + (w3 * k) + (w4 * f_accum) + (w5 * mu_hist) + b",
    "Sigmoidal Calibrated Probability:",
    "  P_calibrated = 1 / (1 + exp(-z))",
    "Dynamic Trust Exponential Update:",
    "  T_new = (1 - eta) * T_prev + eta * R_step",
    "Learning Rate Tuning:",
    "  eta_success = 0.10, eta_failure = 0.25 (rapid penalty for errors)."
], ACCENT_BLUE)
curve_path = os.path.join(assets_dir, "trust_calibration_curve.png")
if os.path.exists(curve_path):
    slide8.shapes.add_picture(curve_path, Inches(6.2), Inches(1.5), Inches(6.3), Inches(5.4))

# SLIDE 9: Failure Attribution & NLI Safety Mechanisms
slide9 = prs.slides.add_slide(blank_layout)
set_bg(slide9)
add_header(slide9, "8. Failure Attribution & NLI Safety Mechanisms", "Rubric Target: Automated Failure Localizing & Decoupled Verification Gating")
add_card(slide9, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.4), "MAP Failure Attribution Model", [
    "Mathematical Posterior Model: Calculates P(Agent_i failed | Trace Error).",
    "Prior Probability P(Agent_i): Based on dynamic trust scorecard history.",
    "Likelihood P(Error | Agent_i): Evaluated via NLI verification discrepancy.",
    "Posterior Formula:",
    "  P(Agent_i | Error) = [P(Error | Agent_i) * P(Agent_i)] / sum_j [P(Error | Agent_j) * P(Agent_j)]",
    "Outcome: Localizes culprit agent in metadata.db with 100% accuracy."
], ACCENT_BLUE)
add_card(slide9, Inches(6.9), Inches(1.5), Inches(5.6), Inches(5.4), "Decoupled NLI Verification Gate", [
    "Evaluator Decoupling: VerificationAgent is independent of generation agents.",
    "Claim Extraction: Decomposes draft into atomic factual propositions.",
    "NLI Premise Entailment: Audits propositions against raw paper evidence.",
    "Style Bias Elimination: Ignores text fluency/verbosity; checks factual entailment.",
    "Outcome: Keeps accepted hallucination error rate below 2.0%."
], EMERALD)

# SLIDE 10: Project Report & Manuscript Deliverables Status
slide10 = prs.slides.add_slide(blank_layout)
set_bg(slide10)
add_header(slide10, "9. Project Report & Manuscript Deliverables Status", "Rubric Target: Project Report Status Approved & Manuscript Drafted")
add_card(slide10, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.4), "Project Report Status (Soft Copy)", [
    "Introduction Section: Complete — Background, problem statement, scope finalized.",
    "Literature Survey Section: Complete — 28 seminal research papers analyzed.",
    "Resolved Future Scopes Matrix: Complete — 22 open literature drawbacks mapped to DILS codebase proofs.",
    "SRS Specification: Complete — System interfaces, API dependencies, schemas documented."
], ACCENT_BLUE)
add_card(slide10, Inches(6.9), Inches(1.5), Inches(5.6), Inches(5.4), "Manuscript & Next Stage Outcomes", [
    "Materials and Methods Section: Drafted — Implemented baselines and comparative framework.",
    "Proposed Methodology Section: Drafted — Complete with system architecture block diagrams.",
    "Stage 3 Preparation: Final comparative sweep execution over N=25 task ledger (Mean, Std, 95% CI, p-values, Cohen's d).",
    "Final Thesis Packaging: Ready for thesis submission and final oral defense."
], EMERALD)

prs.save(pptx_path)
print(f"SUCCESS: Visual Stage 2 PPT generated at: {pptx_path}")
