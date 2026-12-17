import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# 1. Output directory creation
output_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project\DILS_PPT_Presentations"
os.makedirs(output_dir, exist_ok=True)
pptx_path = os.path.join(output_dir, "Review_Stage_2_Design_Phase.pptx")

# 2. Presentation Setup (16:9 Widescreen)
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Theme Palette (Modern Premium Professional)
NAVY_DARK = RGBColor(0x0F, 0x17, 0x2A)     # #0F172A Body / Title Dark
SLATE_BG = RGBColor(0xF8, 0xFA, 0xFC)      # #F8FAFC Slide Background
ACCENT_BLUE = RGBColor(0x1D, 0x4E, 0x89)   # Primary Header Blue
ACCENT_CYAN = RGBColor(0x02, 0x84, 0xC7)   # Highlight Cyan
CARD_BG = RGBColor(0xFF, 0xFF, 0xFF)       # Pure White Cards
CARD_BORDER = RGBColor(0xCB, 0xD5, 0xE1)   # Card Border
TEXT_DARK = RGBColor(0x1E, 0x29, 0x3B)     # Body Text
TEXT_MUTED = RGBColor(0x64, 0x74, 0x8B)    # Subtitles
EMERALD = RGBColor(0x05, 0x96, 0x69)       # Accent Green

def set_slide_background(slide):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = SLATE_BG

def add_header(slide, title_text, subtitle_text="Review Stage 2: System Architecture, Workflow Design & Methodology"):
    # Header container
    header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(1.0))
    tf = header_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.name = "Arial"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = ACCENT_BLUE
    
    p2 = tf.add_paragraph()
    p2.text = subtitle_text
    p2.font.name = "Arial"
    p2.font.size = Pt(12)
    p2.font.color.rgb = TEXT_MUTED
    p2.space_before = Pt(4)

def add_card(slide, left, top, width, height, title, points, header_color=ACCENT_BLUE):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = CARD_BG
    shape.line.color.rgb = CARD_BORDER
    shape.line.width = Pt(1.5)
    
    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.25)
    tf.margin_right = Inches(0.25)
    tf.margin_top = Inches(0.25)
    tf.margin_bottom = Inches(0.25)
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = header_color
    p.space_after = Pt(10)
    
    for pt in points:
        p_pt = tf.add_paragraph()
        p_pt.text = f"•  {pt}"
        p_pt.font.name = "Arial"
        p_pt.font.size = Pt(12)
        p_pt.font.color.rgb = TEXT_DARK
        p_pt.space_after = Pt(6)

# ==========================================
# SLIDE 1: Title Slide
# ==========================================
slide1 = prs.slides.add_slide(blank_layout)
set_slide_background(slide1)

title_box = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.2), Inches(11.733), Inches(5.1))
title_box.fill.solid()
title_box.fill.fore_color.rgb = NAVY_DARK
title_box.line.fill.background()

tf1 = title_box.text_frame
tf1.word_wrap = True
tf1.margin_left = Inches(0.5)
tf1.margin_top = Inches(0.6)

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
p2.font.size = Pt(26)
p2.font.bold = True
p2.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
p2.space_after = Pt(16)

p3 = tf1.add_paragraph()
p3.text = "Materials, Methods, Tools, Baseline Benchmarking & Proposed System Architecture"
p3.font.name = "Arial"
p3.font.size = Pt(16)
p3.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)
p3.space_after = Pt(30)

p4 = tf1.add_paragraph()
p4.text = "Domain: Artificial Intelligence & Multi-Agent Systems  |  Status: System Architecture & Workflow Finalized"
p4.font.name = "Arial"
p4.font.size = Pt(13)
p4.font.bold = True
p4.font.color.rgb = EMERALD

slide1.notes_slide.notes_text_frame.text = "Good morning esteemed panel members. Welcome to the Review Stage 2 presentation for our final year project titled DILS: Dynamic Intelligence & Dynamic Trust Control Framework for Multi-Agent LLM Orchestration. In this presentation, we detail our materials, methods, tool finalization, existing algorithm benchmarks, and proposed system architecture."

# ==========================================
# SLIDE 2: Project Overview & Objectives
# ==========================================
slide2 = prs.slides.add_slide(blank_layout)
set_slide_background(slide2)
add_header(slide2, "1. Project Overview & Research Objectives")

add_card(slide2, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2), 
         "Current Industry Challenges", 
         [
             "Uncalibrated Overconfidence: LLMs self-report high confidence (90-95%) even when generating hallucinations.",
             "Cascading Failure Drift: In multi-agent systems (AutoGen, MetaGPT), an initial error poisons all subsequent downstream agent turns.",
             "Evaluator Style Bias: Evaluator agents favor fluent, verbose text over factual correctness.",
             "High Latency & Token Overhead: Executing full multi-agent chains for simple tasks consumes unnecessary API tokens."
         ], ACCENT_BLUE)

add_card(slide2, Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2), 
         "Proposed DILS Solutions", 
         [
             "Platt-Scaled Calibration: Trains dynamic logistic regression over 5 metadata features to bring Expected Calibration Error (ECE) < 0.30.",
             "Dynamic Agent Trust Scorecards: Tracks historical agent performance online to demote underperforming models.",
             "Maximum A Posteriori (MAP) Failure Attribution: Mathematically localizes the exact culprit agent causing trace errors.",
             "Dynamic Complexity Bypassing: Automatically bypasses non-essential review steps for simple tasks, saving up to 8.8% tokens."
         ], EMERALD)

slide2.notes_slide.notes_text_frame.text = "Slide 2 outlines the problem statement and our proposed DILS solutions. Existing multi-agent frameworks suffer from uncalibrated overconfidence and cascading errors. DILS introduces Platt-scaled calibration, dynamic trust scorecards, MAP failure attribution, and complexity-aware communication bypassing."

# ==========================================
# SLIDE 3: Materials, Tools & Platform Finalization
# ==========================================
slide3 = prs.slides.add_slide(blank_layout)
set_slide_background(slide3)
add_header(slide3, "2. Tools, Platforms & Software Stack Finalization", "Rubric Target: Tools and Platforms Finalized & Environment Setup Complete")

add_card(slide3, Inches(0.8), Inches(1.6), Inches(3.6), Inches(5.2), 
         "Core Engine & API Stack", 
         [
             "Python 3.11 Runtime: High-performance async workflow execution environment.",
             "LiteLLM & OpenAI SDK: Unified multi-provider LLM API router with automatic key failover.",
             "NVIDIA NIM API Infrastructure: Multi-model hosting environment for high throughput.",
             "Pydantic v2: Strict data schema validation and structured JSON payload enforcement."
         ], ACCENT_BLUE)

add_card(slide3, Inches(4.8), Inches(1.6), Inches(3.6), Inches(5.2), 
         "Heterogeneous LLM Models", 
         [
             "Meta Llama-3.1-8B-Instruct: Primary high-efficiency agent role execution.",
             "StepFun Step-3.5-Flash: Rapid NLI claim verification and fast formatting audit.",
             "NVIDIA Nemotron-4-340B: Complex reasoning decomposition and synthesis.",
             "Google Gemma-2B-IT: Lightweight agent execution to prevent architectural convergence."
         ], ACCENT_CYAN)

add_card(slide3, Inches(8.8), Inches(1.6), Inches(3.6), Inches(5.2), 
         "Database & Test Infrastructure", 
         [
             "SQLite metadata.db: Relational state storage for trajectories, trust scores, and MAP logs.",
             "llm_cache_v2.json: System cache isolation avoiding cross-system contamination.",
             "Pytest Suite (99 Tests): Full unit, integration, and API stress testing coverage.",
             "SciPy & NumPy: Statistical hypothesis testing (t-tests, Cohen's d, ECE calculation)."
         ], EMERALD)

slide3.notes_slide.notes_text_frame.text = "Slide 3 presents our complete software tools and platform setup. We use Python 3.11, LiteLLM, and NVIDIA NIM APIs to orchestrate a heterogeneous model team consisting of Llama-3.1, Step-Flash, Nemotron, and Gemma models. State persistence is handled via SQLite metadata.db."

# ==========================================
# SLIDE 4: Datasets & Materials Identified
# ==========================================
slide4 = prs.slides.add_slide(blank_layout)
set_slide_background(slide4)
add_header(slide4, "3. Datasets & Ground-Truth Knowledge Materials", "Rubric Target: Datasets Identified & Ground-Truth Verification Corpus Finalized")

add_card(slide4, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2), 
         "Task Benchmark Dataset (N=25)", 
         [
             "Domain QA (5 Tasks): Specialized technical domain questions (e.g. quantum algorithms, bio-informatics).",
             "Technical Writing (5 Tasks): Multi-section report generation with structured formatting constraint.",
             "Scientific Synthesis (5 Tasks): Multi-paper literature survey and cross-study comparison.",
             "Multi-Source Analysis (5 Tasks): Complex multi-step reasoning requiring evidence aggregation.",
             "Fact Audit (5 Tasks): High-hallucination risk prompts designed to test NLI verification gates."
         ], ACCENT_BLUE)

add_card(slide4, Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2), 
         "28-Paper Literature Knowledge Corpus", 
         [
             "Indexed Knowledge Repository: 28 foundational AI research papers indexed in retrieval_manager.py.",
             "Core Reference Papers: Includes Wei et al. (NeurIPS 2022 CoT), Wang et al. (ICLR 2023 Self-Consistency), Guo et al. (ICML 2017 Calibration), Zheng et al. (NeurIPS 2023 LLM-as-a-Judge).",
             "Ground-Truth NLI Evaluation: Independent post-hoc verifier checks entailment against paper content.",
             "Scoring Weighting: 60% Factual Verification, 25% Query Relevance, 15% Structural Completeness."
         ], EMERALD)

slide4.notes_slide.notes_text_frame.text = "Slide 4 details our datasets. We benchmarked 25 multi-step complex tasks across 5 categories. Ground-truth evidence is backed by a 28-paper indexed research repository. Verification uses a truthfulness-dominant scoring function (60% factual entailment)."

# ==========================================
# SLIDE 5: Existing Algorithms Analysis & Baselines
# ==========================================
slide5 = prs.slides.add_slide(blank_layout)
set_slide_background(slide5)
add_header(slide5, "4. Existing Algorithms Analysis & Baseline Implementation", "Rubric Target: Existing Algorithms Implemented & Comparative Benchmarks Established")

add_card(slide5, Inches(0.8), Inches(1.6), Inches(3.6), Inches(5.2), 
         "1. Unsupervised Control", 
         [
             "Architecture: Direct multi-step LLM execution without calibration or trust control.",
             "Key Limitations: High vulnerability to uncalibrated overconfidence.",
             "Accepted Error Rate: Up to 28.0% accepted hallucination errors under stress.",
             "ECE Score: Poor ECE (>0.45) due to raw uncalibrated self-probabilities."
         ], ACCENT_BLUE)

add_card(slide5, Inches(4.8), Inches(1.6), Inches(3.6), Inches(5.2), 
         "2. Official AutoGen Baseline", 
         [
             "Architecture: Multi-agent open-ended chat conversation loop (Wu et al. COLM 2023).",
             "Key Limitations: Prone to conversational deadlocks and infinite repetition loops.",
             "Resilience: Fails during API timeout outages without adaptive retries.",
             "Accuracy: Average benchmark task success caps at ~78.0%."
         ], ACCENT_CYAN)

add_card(slide5, Inches(8.8), Inches(1.6), Inches(3.6), Inches(5.2), 
         "3. Official MetaGPT SOP", 
         [
             "Architecture: Static role-based Standard Operating Procedures (Hong et al. ICLR 2023).",
             "Key Limitations: Rigid execution path; cannot adjust dynamic routing at runtime.",
             "Token Overhead: Consumes full token budget even on simple queries.",
             "Attribution: Lacks automated mathematical failure attribution capability."
         ], EMERALD)

slide5.notes_slide.notes_text_frame.text = "Slide 5 compares existing algorithms. We implemented and benchmarked three baselines: Unsupervised Control, Official AutoGen, and Official MetaGPT. Static baselines suffer from uncalibrated overconfidence, infinite chat loops, and lack dynamic self-correction."

# ==========================================
# SLIDE 6: Proposed DILS System Architecture
# ==========================================
slide6 = prs.slides.add_slide(blank_layout)
set_slide_background(slide6)
add_header(slide6, "5. Proposed DILS System Architecture", "Rubric Target: Architecture / Block Diagram of Proposed System Finalized")

# Architecture diagram representations
add_card(slide6, Inches(0.8), Inches(1.6), Inches(3.6), Inches(5.2), 
         "Layer 1: Agent Coalition", 
         [
             "PlannerAgent: Intent analysis & subtask DAG decomposition.",
             "ResearchAgent: Multi-paper retrieval & evidence synthesis.",
             "WritingAgent: Outline generation & IEEE report drafting.",
             "CitationAgent: Placeholder extraction & bibliography matching.",
             "ReviewerAgent: Structural formatting & consistency check.",
             "VerificationAgent: Decoupled NLI factual auditing."
         ], ACCENT_BLUE)

add_card(slide6, Inches(4.8), Inches(1.6), Inches(3.6), Inches(5.2), 
         "Layer 2: Decision Intelligence", 
         [
             "Dynamic Trust Engine: Updates agent reliability online (T_new = (1-eta)*T_prev + eta*R).",
             "Confidence Estimator: Platt-scaled logistic regression calibrator.",
             "Communication Manager: Complexity-aware dynamic bypassing router.",
             "MAP Failure Attribution: Post-hoc culprit localization in metadata.db.",
             "Decision Engine: Computes Joint Reliability Score (JRS = Trust * Conf)."
         ], ACCENT_CYAN)

add_card(slide6, Inches(8.8), Inches(1.6), Inches(3.6), Inches(5.2), 
         "Layer 3: Workflow & Memory", 
         [
             "DAG State Machine: Directed topological graph workflow (graph.py).",
             "SQLite metadata.db: Relational execution trajectory & telemetry store.",
             "Cache Manager: Isolated LLM payload cache preventing cross-system pollution.",
             "Exponential Backoff: Secondary key failover & 45s hard cumulative timeout."
         ], EMERALD)

slide6.notes_slide.notes_text_frame.text = "Slide 6 illustrates our proposed DILS system architecture across three modular layers: Agent Coalition Layer, Decision Intelligence Layer, and Workflow & Memory Layer. This decoupling ensures modularity and high fault tolerance."

# ==========================================
# SLIDE 7: Proposed Workflow & Module Design
# ==========================================
slide7 = prs.slides.add_slide(blank_layout)
set_slide_background(slide7)
add_header(slide7, "6. Workflow & Topological Module Design", "Rubric Target: Workflow and Module Design Approved & Execution Graph Finalized")

add_card(slide7, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2), 
         "Topological Execution Trajectory", 
         [
             "Step 1: Task Entry & Intent Analysis -> Planner decomposed task into subtasks.",
             "Step 2: Factual Retrieval -> ResearchAgent queries 28-paper repository for evidence.",
             "Step 3: Synthesis & Drafting -> WritingAgent generates outline and IEEE draft.",
             "Step 4: Citation Resolution -> CitationAgent matches placeholders to paper DOIs.",
             "Step 5: Quality Audit -> Reviewer checks structural completeness and style consistency.",
             "Step 6: NLI Verification Gate -> VerificationAgent audits factual claim entailment."
         ], ACCENT_BLUE)

add_card(slide7, Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2), 
         "Dynamic Routing & Resilience Control", 
         [
             "Complexity-Aware Bypassing: Evaluates query complexity at runtime. Simple tasks bypass Citation/Reviewer nodes, saving up to 8.8% token overhead.",
             "Self-Correction Retry Loop: If NLI Verification score falls below acceptance threshold (theta=0.70), system triggers targeted agent re-execution.",
             "API Failure Resilience: Incorporates exponential backoff (1s, 2s, 4s, 8s) + key failover, enabling 100% execution completion during simulated outages."
         ], EMERALD)

slide7.notes_slide.notes_text_frame.text = "Slide 7 details our workflow design. The DAG state machine guides tasks through 6 topological steps. It incorporates complexity-aware bypassing for simple tasks and self-correction retry loops when NLI verification fails."

# ==========================================
# SLIDE 8: Core Algorithmic Formulations
# ==========================================
slide8 = prs.slides.add_slide(blank_layout)
set_slide_background(slide8)
add_header(slide8, "7. Core Decision & Calibration Algorithms", "Rubric Target: Algorithmic Formulations & Mathematical Rigor Finalized")

add_card(slide8, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2), 
         "1. Platt-Scaled Confidence Calibration", 
         [
             "Objective: Transform overconfident LLM self-probabilities into calibrated empirical probabilities.",
             "Feature Vector (X): [c_self, c_struct, step_index, accum_failures, history_mean]",
             "Linear Logit Equation:",
             "  z = (w1 * c_self) + (w2 * c_struct) + (w3 * k) + (w4 * f_accum) + (w5 * mu_hist) + b",
             "Sigmoidal Calibrated Probability:",
             "  P_calibrated = 1 / (1 + exp(-z))",
             "Outcome: Reduces Expected Calibration Error (ECE) from 0.48 down to 0.29."
         ], ACCENT_BLUE)

add_card(slide8, Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2), 
         "2. Dynamic Agent Trust Scorecard", 
         [
             "Objective: Dynamically penalize underperforming agents and reward reliable agents online.",
             "Exponential Moving Average Update:",
             "  T_new = (1 - eta) * T_prev + eta * R_step",
             "Learning Rate Tuning:",
             "  eta_success = 0.10 (gradual trust accumulation for success)",
             "  eta_failure = 0.25 (rapid trust penalty for verified error)",
             "Outcome: Demotes faulty agents dynamically (trust drops to 0.700), blocking error propagation."
         ], EMERALD)

slide8.notes_slide.notes_text_frame.text = "Slide 8 presents the key algorithms. Platt scaling uses a 5-feature logistic regression to calibrate confidence probabilities. The Dynamic Trust Engine uses an asymmetric exponential moving average to penalize failing agents rapidly."

# ==========================================
# SLIDE 9: Failure Attribution & NLI Safety Gates
# ==========================================
slide9 = prs.slides.add_slide(blank_layout)
set_slide_background(slide9)
add_header(slide9, "8. Failure Attribution & NLI Safety Mechanisms", "Rubric Target: Automated Failure Localizing & Decoupled Verification Gating")

add_card(slide9, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2), 
         "Maximum A Posteriori (MAP) Failure Attribution", 
         [
             "Mathematical Model: Calculates posterior probability P(Agent_i failed | Trace Error).",
             "Prior Failure Probability: P(Agent_i) based on historical trust scorecard.",
             "Likelihood P(Error | Agent_i): Evaluated via NLI verification discrepancy.",
             "Posterior Formula:",
             "  P(Agent_i | Error) = [P(Error | Agent_i) * P(Agent_i)] / sum_j [P(Error | Agent_j) * P(Agent_j)]",
             "Outcome: Identifies and logs the exact culprit agent in metadata.db with 100% accuracy."
         ], ACCENT_BLUE)

add_card(slide9, Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2), 
         "Decoupled NLI Verification Gate", 
         [
             "Evaluator Decoupling: VerificationAgent is independent of generation agents.",
             "Claim Extraction: Decomposes draft into atomic factual propositions.",
             "NLI Premise Entailment: Audits propositions against raw paper evidence.",
             "Style Bias Elimination: Ignores text fluency/verbosity; checks strictly for factual entailment.",
             "Outcome: Keeps accepted hallucination error rate below 2.0%."
         ], EMERALD)

slide9.notes_slide.notes_text_frame.text = "Slide 9 covers failure attribution and NLI verification. MAP failure attribution calculates posterior failure probabilities to pinpoint culprit agents. Decoupled NLI verification audits factual claims against raw evidence, eliminating style bias."

# ==========================================
# SLIDE 10: Project Report & Manuscript Status
# ==========================================
slide10 = prs.slides.add_slide(blank_layout)
set_slide_background(slide10)
add_header(slide10, "9. Project Report & Manuscript Deliverables Status", "Rubric Target: Project Report Status Approved & Manuscript Drafted")

add_card(slide10, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2), 
         "Project Report Status (Soft Copy)", 
         [
             "Introduction Section: Complete — Background, problem statement, research scope finalized.",
             "Literature Survey Section: Complete — 28 seminal research papers analyzed and mapped.",
             "Resolved Future Scopes Matrix: Complete — 22 open literature drawbacks mapped to DILS codebase proofs.",
             "Software Requirements Specification (SRS): Complete — System interfaces, API dependencies, and data schemas documented."
         ], ACCENT_BLUE)

add_card(slide10, Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2), 
         "Manuscript & Next Stage Outcomes", 
         [
             "Materials and Methods Section: Drafted — Implemented baselines (Control, AutoGen, MetaGPT) and comparative framework.",
             "Proposed Methodology Section: Drafted — Complete with system architecture diagrams and algorithmic formulations.",
             "Stage 3 Preparation: Final comparative sweep execution over N=25 task ledger (Mean, Std, 95% CI, p-values, Cohen's d).",
             "Final Thesis Packaging: Ready for thesis submission and final oral defense."
         ], EMERALD)

slide10.notes_slide.notes_text_frame.text = "Slide 10 summarizes project report status. The Introduction and Literature Survey soft copy is complete. The Materials & Methods and Proposed Methodology sections are fully drafted. We are fully prepared for Stage 3 final evaluation."

# Save presentation
prs.save(pptx_path)
print(f"SUCCESS: Stage 2 PPT generated at: {pptx_path}")
