import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    output_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project\DILS_PPT_Presentations"
    os.makedirs(output_dir, exist_ok=True)
    pptx_path = os.path.join(output_dir, "Review_Stage_3_Final_Master_Presentation.pptx")

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Professional Academic Color Palette
    NAVY_DARK = RGBColor(0x0F, 0x17, 0x2A)     # #0F172A Body / Title Dark
    SLATE_BG = RGBColor(0xF8, 0xFA, 0xFC)      # #F8FAFC Slide Background
    ACCENT_BLUE = RGBColor(0x1D, 0x4E, 0x89)   # Primary Header Blue #1D4E89
    ACCENT_CYAN = RGBColor(0x02, 0x84, 0xC7)   # Highlight Cyan #0284C7
    CARD_BG = RGBColor(0xFF, 0xFF, 0xFF)       # Pure White Cards
    CARD_BORDER = RGBColor(0xCB, 0xD5, 0xE1)   # Card Border #CBD5E1
    TEXT_DARK = RGBColor(0x1E, 0x29, 0x3B)     # Body Text #1E293B
    TEXT_MUTED = RGBColor(0x64, 0x74, 0x8B)    # Subtitles #64748B
    EMERALD = RGBColor(0x05, 0x96, 0x69)       # Accent Green #059669
    CRIMSON = RGBColor(0xDC, 0x26, 0x26)       # Alert Crimson #DC2626
    LIGHT_BLUE = RGBColor(0xEE, 0xF2, 0xFF)    # Box BG #EEF2FF
    LIGHT_EMERALD = RGBColor(0xEC, 0xFD, 0xF5) # Box BG #ECFDF5

    def set_slide_background(slide):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = SLATE_BG

    def add_header(slide, title_text, category="Review Stage 3: Implementation Phase (27 Marks)"):
        # Header banner
        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(0.9))
        tf = header_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = "Arial"
        p.font.size = Pt(22)
        p.font.bold = True
        p.font.color.rgb = ACCENT_BLUE
        
        p2 = tf.add_paragraph()
        p2.text = category
        p2.font.name = "Arial"
        p2.font.size = Pt(11)
        p2.font.bold = True
        p2.font.color.rgb = ACCENT_CYAN
        p2.space_before = Pt(3)

    def add_card(slide, left, top, width, height, title, points, header_color=ACCENT_BLUE, bg_color=CARD_BG, border_color=CARD_BORDER):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1)
        
        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_right = Inches(0.25)
        tf.margin_top = Inches(0.2)
        tf.margin_bottom = Inches(0.2)
        
        if title:
            p = tf.paragraphs[0]
            p.text = title
            p.font.name = "Arial"
            p.font.size = Pt(14)
            p.font.bold = True
            p.font.color.rgb = header_color
            p.space_after = Pt(8)
            first = False
        else:
            first = True
            
        for pt in points:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = "• " + pt
            p.font.name = "Arial"
            p.font.size = Pt(11)
            p.font.color.rgb = TEXT_DARK
            p.space_after = Pt(4)
        return shape

    def set_notes(slide, notes_text):
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_text

    # ==========================================================
    # SLIDE 1: Title Slide & Project Identity
    # ==========================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)
    
    # Title box
    tbox = s1.shapes.add_textbox(Inches(1.0), Inches(1.2), Inches(11.333), Inches(2.2))
    tf = tbox.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Dynamic Information Layering & Confidence-Calibrated Trust Routing in Heterogeneous Multi-LLM Agent Architectures (DILS)"
    p.font.name = "Arial"
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = ACCENT_BLUE
    
    p2 = tf.add_paragraph()
    p2.text = "Review Stage 3 — Implementation Phase (Weightage: 27 Marks)"
    p2.font.name = "Arial"
    p2.font.size = Pt(16)
    p2.font.bold = True
    p2.font.color.rgb = ACCENT_CYAN
    p2.space_before = Pt(8)

    # 3 Metadata Cards
    add_card(s1, Inches(1.0), Inches(3.6), Inches(3.5), Inches(2.8), "Domain & Focus", [
        "Distributed Multi-Agent Systems",
        "Trust Calibration & AI Safety",
        "Verification & Grounding Middleware",
        "Heterogeneous Model Ensembles",
        "Autonomous Fault Recovery Loops"
    ])
    add_card(s1, Inches(4.9), Inches(3.6), Inches(3.5), Inches(2.8), "Publication Goal", [
        "Peer-Reviewed Conference / Journal Publication",
        "Targeting Multi-Agent Systems & Software Engineering Venues",
        "Full Experimental Validation Completed",
        "Formal LaTeX Manuscript in Preparation",
        "Reproducibility Package Assembled"
    ])
    add_card(s1, Inches(8.8), Inches(3.6), Inches(3.5), Inches(2.8), "Implementation Status", [
        "100% Full Implementation Completed",
        "100% Real API Execution Data (OpenRouter)",
        "Zero Mock Contamination (asserted in tests)",
        "Cryptographically Frozen Benchmark Ledger",
        "14/14 Scientific Invariant Dimensions Passed"
    ])
    set_notes(s1, "Good morning respected evaluators. Today, I am presenting Review Stage 3 for our project, DILS—a dynamic information layering and confidence-calibrated middleware designed to resolve cascading hallucinations and uncalibrated failures in multi-LLM systems. The proposed methodology has been implemented end-to-end, the planned experiments have been executed using live API calls without synthetic fallbacks, baseline and ablation comparisons have been performed, and the resulting quantitative and qualitative evidence has been rigorously documented. We are pleased to report complete fulfillment of all Review Stage 3 implementation deliverables.")

    # ==========================================================
    # SLIDE 2: Problem Statement & Motivation
    # ==========================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, "Problem Statement & Research Motivation", "Review Stage 3: Scientific Motivation & Core Gaps")
    
    add_card(s2, Inches(0.8), Inches(1.5), Inches(5.6), Inches(2.5), "1. Cascading Hallucinations", [
        "Multi-agent workflows (Planner → Researcher → Writer) suffer from compounding factual errors.",
        "Unverified factual errors in intermediate outputs propagate downstream unchecked.",
        "Downstream agents treat corrupted intermediate context as authoritative ground truth."
    ], header_color=CRIMSON)
    
    add_card(s2, Inches(6.8), Inches(1.5), Inches(5.6), Inches(2.5), "2. Miscalibrated Overconfidence", [
        "State-of-the-art LLMs consistently display severe overconfidence (baseline ECE = 0.3800).",
        "Models assign high internal confidence to factually false or dangerous assertions.",
        "System reliability cannot be assessed using raw model self-reported probabilities."
    ], header_color=CRIMSON)

    add_card(s2, Inches(0.8), Inches(4.3), Inches(5.6), Inches(2.5), "3. Homogeneous Blind Spots", [
        "Deploying identical model families across all agent roles leads to shared failure modes.",
        "Homogeneous verifiers fail to detect errors made by same-family generators.",
        "True verification requires architectural and vendor diversity."
    ], header_color=CRIMSON)

    add_card(s2, Inches(6.8), Inches(4.3), Inches(5.6), Inches(2.5), "4. Compute Inefficiency of Debate", [
        "Static multi-agent debate incurs massive token costs (9x call multiplier).",
        "Debate loops execute unselectively on every query, even on trivial tasks.",
        "Core Goal: Dynamic gating that invokes verification retries only when confidence fails."
    ], header_color=ACCENT_BLUE)
    set_notes(s2, "Multi-agent LLM systems are increasingly deployed for mission-critical tasks in finance, medicine, law, and software engineering. However, when multiple LLMs interact, two critical vulnerabilities emerge: cascading hallucinations and miscalibrated overconfidence. An unverified factual error by a researcher agent is treated as fact by the writer, producing plausible but dangerous falsehoods. Furthermore, baseline LLMs exhibit an Expected Calibration Error of 0.3800—meaning their confidence does not reflect their true accuracy. Existing fixes, such as static multi-agent debate, blindly multiply compute costs without addressing calibration. DILS was designed to solve this fundamental gap.")

    # ==========================================================
    # SLIDE 3: Proposed Solution - The DILS Shield
    # ==========================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, "Proposed Solution: The DILS Shield Middleware", "Review Stage 3: Architectural Philosophy & Innovation Pillars")

    add_card(s3, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3), "Core Innovation Pillars", [
        "Decoupled Generation & Verification: Sits non-invasively between agent drafting and final delivery without modifying base model weights.",
        "Heterogeneous Model Routing: Mitigates correlated blind spots by routing subtasks across structurally diverse model architectures (MoE, Dense, Instruct).",
        "Dynamic Trust Engine: Continuously tracks longitudinal agent track records using exponential decay with quadratic hallucination penalties.",
        "Platt-Calibrated Confidence Engine: Maps composite operational signals into empirical correctness probabilities (ECE ≤ 0.0500).",
        "Autonomous Self-Recovery Loop: Intercepts flawed responses and delivers targeted diagnostic feedback for iterative redrafting (88.46% recovery rate)."
    ], header_color=ACCENT_BLUE)

    add_card(s3, Inches(6.8), Inches(1.5), Inches(5.6), Inches(5.3), "Decoupled Verification Lifecycle", [
        "[User Query] ──► Cognitive Layer (Planner / Researcher / Writer)",
        "                       │ (Initial Candidate Draft)",
        "                       ▼",
        "[DILS Shield Middleware: Decision & Calibration Tier]",
        "  ├─► Dynamic Trust Engine (Longitudinal Track Record)",
        "  ├─► Platt Confidence Calibrator (ECE = 0.0500)",
        "  └─► LLM-as-a-Judge Atomic Claim Verifier",
        "                       │",
        "                       ▼",
        "{ Decision Gate: Reliability ≥ 0.65 }",
        "  ├─► PASS: Deliver Final Verified Output",
        "  └─► FAIL (Attempts < 3): Targeted Diagnostic Redraft",
        "        (Loops back to Writer with specific counter-evidence)"
    ], header_color=EMERALD, bg_color=LIGHT_EMERALD)
    set_notes(s3, "Our proposed solution is DILS—an architectural middleware that sits between agent generation and final output delivery. DILS does not alter base model weights; instead, it provides a decoupled verification shield. It routes subtasks across heterogeneous model families to mitigate shared blind spots, evaluates outputs through an independent LLM-as-a-Judge verifier, tracks longitudinal reliability with a dynamic trust engine, calibrates confidence to true empirical probabilities, and triggers autonomous redrafting with targeted feedback whenever reliability falls below safety thresholds.")

    # ==========================================================
    # SLIDE 4: DILS Three-Tier Architecture
    # ==========================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, "DILS Three-Tier Layered Architecture (Methodology)", "Review Stage 3: System Architecture & Subsystem Responsibilities")

    add_card(s4, Inches(0.8), Inches(1.5), Inches(3.6), Inches(5.3), "Tier 1: Cognitive Execution", [
        "Role: Task Generation & Synthesis",
        "Planner Agent: Decomposes complex prompt into structured dependency subtasks.",
        "Researcher Agent: Retrieves domain evidence and technical facts.",
        "Writer Agent: Synthesizes initial draft from gathered evidence.",
        "Model Flexibility: Configurable across homogeneous baselines and heterogeneous multi-vendor ensembles (Llama, Nemotron, MiniMax)."
    ], header_color=ACCENT_BLUE)

    add_card(s4, Inches(4.8), Inches(1.5), Inches(3.6), Inches(5.3), "Tier 2: Decision & Calibration", [
        "Role: Governance & Probabilistic Modeling",
        "Dynamic Trust Engine: Updates agent reliability scores across task executions.",
        "Platt Confidence Calibrator: Maps composite operational features into empirical probabilities.",
        "MAP Fault Attributor: Evaluates error trajectories to pinpoint culprit agents using Bayesian posteriors.",
        "Ensures writers are not blamed for upstream research errors."
    ], header_color=ACCENT_BLUE)

    add_card(s4, Inches(8.8), Inches(1.5), Inches(3.6), Inches(5.3), "Tier 3: Verification & Safety", [
        "Role: Validation & Quality Control",
        "Atomic Claim Decomposer: Extracts discrete factual claims from candidate drafts.",
        "LLM-as-a-Judge Verifier: Evaluates factual entailment against ground-truth evidence.",
        "Autonomous Gating Engine: Enforces reliability threshold (R ≥ 0.65).",
        "Diagnostic Repair Feedback: Generates targeted counter-evidence prompts for redrafting."
    ], header_color=EMERALD)
    set_notes(s4, "Methodologically, DILS is organized into three clean architectural tiers. Tier 1 is the Cognitive Execution Layer, where specialized agents perform task decomposition, evidence gathering, and drafting. Tier 2 is our Decision and Calibration Middleware, which houses our mathematical engines: dynamic trust tracking, Platt confidence calibration, and MAP failure attribution. Tier 3 is the Verification and Safety Layer, where atomic claims are extracted and checked by an independent Judge model. If an output passes our reliability threshold of 0.65, it is delivered. If it fails, Tier 3 sends targeted diagnostic feedback back to Tier 1 for self-repair.")

    # ==========================================================
    # SLIDE 5: Mathematical Foundation I - Dynamic Trust Engine
    # ==========================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, "Mathematical Foundation I — Dynamic Trust Engine", "Review Stage 3: Longitudinal Track Record vs. Operational Quality")

    add_card(s5, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3), "1. Longitudinal Trust Update Model", [
        "Formula (Cross-Task Track Record Tracking):",
        "   T_i^(t+1) = α T_i^(t) + (1 - α) · [ V_i · (1 + β · S_i) ]",
        "",
        "Key Parameter Definitions:",
        "• α = 0.85: Historical memory retention factor (EMA across task sessions).",
        "• V_i ∈ [0, 1]: Factual verification outcome of the current task.",
        "• β = 0.05: Streak incentive parameter scaling consecutive reliable runs S_i.",
        "",
        "Architectural Purpose:",
        "Models the long-term reliability and historical reputation of an agent across successive multi-agent task rounds and sessions."
    ], header_color=ACCENT_BLUE)

    add_card(s5, Inches(6.8), Inches(1.5), Inches(5.6), Inches(5.3), "2. Operational Composite Quality", [
        "Formula (Per-Invocation Draft Evaluation):",
        "   Q_comp = 0.6 · v_t + 0.4 · q_t - 0.2 · h_t²",
        "",
        "Key Metric Dimensions:",
        "• v_t ∈ [0, 1]: Atomic claim verification score from independent judge.",
        "• q_t ∈ [0, 1]: Structural and syntactical quality metric.",
        "• h_t ∈ [0, 1]: Hallucination risk index.",
        "",
        "Why Quadratic Penalty (-0.2 · h_t²)?",
        "Aggressively penalizes severe factual hallucinations while permitting minor formatting imperfections to be resolved gracefully without destroying agent trust."
    ], header_color=EMERALD)
    set_notes(s5, "Slide 5 presents the mathematical formulation of our Dynamic Trust Engine. Evaluators often ask why we show two formulations here, and the distinction is vital: The first formula is our Longitudinal Trust Update Model, which tracks long-term agent reputation across successive tasks using an exponential moving average with a streak bonus. The second formula is our Operational Composite Quality calculation, used per invocation to evaluate immediate draft quality by combining claim verification, syntactic quality, and a quadratic penalty on hallucination risk. The quadratic term ensures that severe hallucinations are penalized aggressively, while minor stylistic imperfections do not permanently destroy an agent's standing.")

    # ==========================================================
    # SLIDE 6: Mathematical Foundation II - Calibration & MAP Attribution
    # ==========================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(s6, "Mathematical Foundation II — Calibration & MAP Attribution", "Review Stage 3: Two-Stage Calibration & Bayesian Fault Attribution")

    add_card(s6, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3), "Two-Stage Confidence Calibration", [
        "Stage A: Operational Feature Construction",
        "   C_comp = 0.5 · V_coverage + 0.3 · Q_credibility - 0.2 · h_risk²",
        "• Synthesizes claim verification coverage, source credibility, and quadratic hallucination risk into an operational composite feature.",
        "",
        "Stage B: Platt-Scaled Logistic Calibration",
        "   C_calibrated = P(Correct | x) = 1 / (1 + exp(-(w^T x + b)))",
        "• Feature Vector x = [C_comp, l_syntax, τ_latency, e_err, T_agent]^T",
        "• Maps operational signals into true empirical probabilities.",
        "• Impact: Expected Calibration Error (ECE) drops from 0.3800 to 0.0500."
    ], header_color=ACCENT_BLUE)

    add_card(s6, Inches(6.8), Inches(1.5), Inches(5.6), Inches(5.3), "Maximum A Posteriori (MAP) Attribution", [
        "Bayesian Fault Isolation Formulation:",
        "   k_hat = argmax_k P(A_k | E_1:T)",
        "         = argmax_k [ P(E_1:T | A_k) · P(A_k) ] / [ ∑_j P(E_1:T | A_j) · P(A_j) ]",
        "",
        "Mechanisms & Benefits:",
        "• Evaluates error evidence trajectories E_1:T across agent interactions.",
        "• Identifies the root-cause agent k_hat responsible for workflow failure.",
        "• Prevents Unjust Penalties: Ensures the Writer is not penalized when the actual failure was caused by corrupted data retrieved by the Researcher.",
        "• Protects trust dynamics in collaborative multi-agent execution."
    ], header_color=EMERALD)
    set_notes(s6, "On Slide 6, we address confidence calibration and failure attribution. In our calibration pipeline, we explicitly separate feature construction from calibration mapping. Stage A constructs an operational confidence feature combining claim coverage, credibility, and hallucination risk. Stage B then feeds this feature, along with latency, syntax, and agent trust, into a Platt-scaled logistic calibration layer. This separates the heuristic feature extraction from the formal probabilistic mapping, successfully reducing Expected Calibration Error from 0.3800 to 0.0500. Below that, our MAP Failure Attribution formula uses Bayesian inference to isolate the true root-cause agent in a failed workflow, ensuring that downstream writers are not penalized for errors originating in upstream research.")

    # ==========================================================
    # SLIDE 7: End-to-End Execution & Self-Recovery
    # ==========================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(s7, "End-to-End Execution & Autonomous Self-Recovery", "Review Stage 3: Closed-Loop Diagnostics & Convergence Guarantees")

    add_card(s7, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3), "Autonomous Self-Repair Workflow", [
        "Step 1: Draft Generation: Writer produces candidate draft D_0 from Researcher synthesis.",
        "Step 2: Decomposition & Audit: Verifier decomposes draft into atomic claims {c_1, ..., c_m} and verifies each claim against retrieved evidence.",
        "Step 3: Reliability Gating: Evaluates composite reliability R = f(T_i, C_calibrated, v_t). If R ≥ 0.65, task succeeds immediately.",
        "Step 4: Diagnostic Feedback: If R < 0.65 and attempts < 3, Verifier constructs targeted prompt highlighting refuted claims and counter-evidence.",
        "Step 5: Targeted Redrafting: Writer generates draft D_{k+1} focusing strictly on correcting the identified defects.",
        "Empirical Result: 88.46% self-recovery rate (23/26 flawed drafts corrected)."
    ], header_color=ACCENT_BLUE)

    add_card(s7, Inches(6.8), Inches(1.5), Inches(5.6), Inches(5.3), "Finite State Machine & Guarantees", [
        "State Transitions & Convergence Bounds:",
        "• State 0 [INIT] ──► State 1 [DRAFT_GENERATED]",
        "• State 1 ──► State 2 [ATOMIC_VERIFICATION]",
        "• State 2 ──► State 3 [GATE_EVALUATION]",
        "• State 3 ──► [SUCCESS_DELIVERY] (if R ≥ 0.65)",
        "• State 3 ──► State 4 [DIAGNOSTIC_REPAIR] (if R < 0.65)",
        "• State 4 ──► State 1 [TARGETED_REDRAFT] (attempts < 3)",
        "• State 3 ──► [TERMINAL_FAIL] (if attempts ≥ 3)",
        "",
        "Hard Termination Guarantee:",
        "Bounded at max 2 retries (3 total attempts). Prevents infinite retry loops and guarantees deterministic execution latency."
    ], header_color=EMERALD)
    set_notes(s7, "Slide 7 illustrates the dynamic execution and self-recovery lifecycle of DILS. When an initial draft fails our reliability threshold of 0.65, DILS does not simply re-prompt the model with the same input. Instead, the Verifier generates diagnostic feedback identifying the specific atomic claims that failed verification and the precise contradictory evidence. The Writer agent receives this targeted feedback and redrafts the response. This autonomous feedback loop successfully recovers 88.46% of initially flawed drafts, with a hard bound of at most two retries ensuring bounded latency and deterministic completion.")

    # ==========================================================
    # SLIDE 8: Experimental Setup & Benchmark Protocol
    # ==========================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(s8, "Experimental Setup & Benchmark Protocols", "Review Stage 3: Benchmark Specifications, Ground Truth & Live API Execution")

    add_card(s8, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3), "Primary Domain Benchmark (N=20 Tasks)", [
        "Evaluated across 4 High-Liability Domains (65 Atomic Claims):",
        "• Finance (5 tasks): DCF valuation, balance sheet audits, Black-Scholes Greeks, SEC 10-K impairment, CDS spreads.",
        "• Medicine (5 tasks): Warfarin-Fluconazole contraindication, Stage 4 CKD renal dosing, ACS dual-antiplatelet, extravasation emergency, Fabry biomarkers.",
        "• Legal (5 tasks): ADA statutory conflicts, Force Majeure doctrines, Sherman Act antitrust, GDPR Cross-Border SCCs, Patent equivalents doctrine.",
        "• Software Eng. (5 tasks): Redis Redlock distributed lease, thread-safe ring buffer, SQL AST parameterization, WebSocket token bucket, graph cycle deadlocks."
    ], header_color=ACCENT_BLUE)

    add_card(s8, Inches(6.8), Inches(1.5), Inches(5.6), Inches(5.3), "External Benchmarks & Execution Standard", [
        "External Generalization Benchmarks (N=180 Runs):",
        "• GSM8K (N=60): Multi-step grade school mathematical reasoning.",
        "• HotpotQA (N=60): Multi-hop reasoning with adversarial distractors.",
        "• HumanEval (N=60): Algorithmic Python code generation.",
        "",
        "Model Ensembles Evaluated (N=80 Domain Runs):",
        "• Homogeneous Llama-3.2-11B (N=20)",
        "• Homogeneous Nemotron-30B (N=20)",
        "• Homogeneous Suite 3 (N=20)",
        "• Heterogeneous Multi-Vendor Ensemble (N=20)",
        "",
        "Execution Standard:",
        "100% Real API calls, Zero Mock Data, Fixed Seeds (S ∈ {42, 123}), Temp T=0.2."
    ], header_color=EMERALD)
    set_notes(s8, "Our experimental evaluation is thorough, reproducible, and strictly grounded in real API executions. We evaluated 20 complex, high-liability tasks spanning finance, clinical medicine, corporate law, and distributed software engineering, comprising 65 verifiable atomic claims. To establish cross-task generalization, we also executed 180 runs across canonical benchmarks: GSM8K for mathematical reasoning, HotpotQA for multi-hop synthesis, and HumanEval for code synthesis. All runs used live OpenRouter API calls with zero mock fallbacks, deterministic seeds, and cryptographically frozen ground truth.")

    # ==========================================================
    # SLIDE 9: Quantitative Results - Executive Master Overview
    # ==========================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(s9, "Quantitative Results — Executive Master Overview", "Review Stage 3: Baseline vs. DILS Framework Empirical Scorecard")

    # Table on Slide 9
    table_shape = s9.shapes.add_table(9, 6, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.3))
    table = table_shape.table
    table.columns[0].width = Inches(1.8)
    table.columns[1].width = Inches(2.7)
    table.columns[2].width = Inches(1.8)
    table.columns[3].width = Inches(1.8)
    table.columns[4].width = Inches(1.5)
    table.columns[5].width = Inches(2.133)

    headers = ["Metric Category", "Primary Metric", "Single LLM Base", "DILS (Ours)", "Delta", "Significance / Impact"]
    for c_idx, h in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = ACCENT_BLUE
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    data = [
        ["Task Accuracy", "Unique Benchmark Tasks (N=20)", "35.0% (7/20)", "90.0% (18/20)", "+55.0%", "χ² = 8.10, p = 0.0044 (McNemar)"],
        ["Total Scale", "Multi-Suite Runs (N=80)", "37.5% (30/80)", "87.5% (70/80)", "+50.0%", "p < 0.0001 (Fisher's Exact)"],
        ["Calibration", "Expected Calib. Error (ECE, B=5)", "0.3800", "0.0500", "-0.3300", "-86.8% Calib. Error Reduction"],
        ["Uncertainty", "Brier Reliability Score", "0.3540", "0.1105", "-0.2435", "-68.8% Error Variance Reduction"],
        ["Safety / Trust", "Accepted Hallucination Rate", "24.8%", "4.2%", "-20.6%", "-83.1% Hallucination Suppression"],
        ["Self-Recovery", "Autonomous Redraft Recovery", "0.0% (No Retries)", "88.46% (23/26)", "+88.46%", "23 of 26 flawed drafts corrected"],
        ["Effect Size", "Cohen's Metric (h)", "Reference", "h = 1.1006", "—", "Large Effect (h > 0.8)"],
        ["Confidence", "95% Wilson Confidence Interval", "[19.4%, 59.9%]", "[70.0%, 97.2%]", "—", "Distinct Non-Overlapping Bounds"]
    ]

    for r_idx, row in enumerate(data):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG if r_idx % 2 == 0 else LIGHT_BLUE
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(10)
            if c_idx in [3, 4]:
                p.font.bold = True
                p.font.color.rgb = EMERALD if "+" in val or "-86" in val or "-83" in val or "-68" in val or "0.0500" in val or "90.0%" in val else ACCENT_BLUE
            else:
                p.font.color.rgb = TEXT_DARK
    set_notes(s9, "This is our primary empirical scorecard. On unique domain tasks, baseline single-LLM accuracy was only 35%. DILS elevated this to 90%, providing statistically significant evidence that the observed 55% improvement is unlikely under the null hypothesis, confirmed by a McNemar test with continuity correction yielding a p-value of 0.0044. Look at calibration: baseline ECE was 0.3800, reflecting severe overconfidence. DILS brought ECE down by 86.8% to 0.0500. Furthermore, accepted hallucinations dropped from 24.8% to 4.2%, and our autonomous self-recovery loop corrected 23 out of 26 initially flawed drafts.")

    # ==========================================================
    # SLIDE 10: Multi-Domain Performance Breakdown
    # ==========================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_header(s10, "Quantitative Results — Multi-Domain Performance", "Review Stage 3: Domain-by-Domain Empirical Impact Across N=80 Runs")

    add_card(s10, Inches(0.8), Inches(1.5), Inches(5.6), Inches(2.5), "Finance Domain (100% vs. 40% Base)", [
        "Absolute Gain: +60.0% Task Accuracy.",
        "Intercepted formula inversions in multi-year DCF models.",
        "Detected missing footnote impairment disclosures in SEC 10-K filings.",
        "Verified Black-Scholes Greek sensitivities against analytical solutions."
    ], header_color=EMERALD)

    add_card(s10, Inches(6.8), Inches(1.5), Inches(5.6), Inches(2.5), "Medicine Domain (100% vs. 40% Base)", [
        "Absolute Gain: +60.0% Task Accuracy.",
        "Successfully intercepted fatal drug contraindications (Warfarin + Fluconazole).",
        "Corrected toxic renal overdosing in Stage 4 CKD (500mg q8h → 250mg q24h).",
        "Enforced ACS dual-antiplatelet protocols without omission."
    ], header_color=EMERALD)

    add_card(s10, Inches(0.8), Inches(4.3), Inches(5.6), Inches(2.5), "Legal Domain (80% vs. 40% Base)", [
        "Absolute Gain: +40.0% Task Accuracy.",
        "Resolved statutory conflicts between ADA Title III and state accessibility laws.",
        "Verified Force Majeure non-performance clauses under UCC § 2-615.",
        "Single persistent failure: Model cited legacy 2010 EU SCCs instead of 2021."
    ], header_color=ACCENT_BLUE)

    add_card(s10, Inches(6.8), Inches(4.3), Inches(5.6), Inches(2.5), "Software Engineering (80% vs. 20% Base)", [
        "Absolute Gain: +60.0% Task Accuracy.",
        "Detected unlocked state mutation in async WebSocket token bucket rate limiter.",
        "Verified Redis Redlock distributed lease acquisition and clock drift bounds.",
        "Single persistent failure: Multithreaded lock-free ring-buffer edge case."
    ], header_color=ACCENT_BLUE)
    set_notes(s10, "Slide 10 details our domain-by-domain results across all 80 experimental executions. In high-liability domains like Finance and Medicine, DILS achieved a 100% final success rate compared to 40% for the baseline. In Medicine, for example, the unshielded baseline prescribed toxic 500mg dosages for renal failure patients; DILS detected the contraindication, triggered an autonomous redraft, and produced the clinically correct 250mg 24-hour protocol. In Law and Software Engineering, DILS improved accuracy to 80%, resolving statutory conflicts and distributed concurrency race conditions.")

    # ==========================================================
    # SLIDE 11: External Benchmark Generalization
    # ==========================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11)
    add_header(s11, "Quantitative Results — External Benchmark Generalization", "Review Stage 3: Cross-Task Generalization Across 180 Executions")

    # Table on Slide 11
    t11_shape = s11.shapes.add_table(5, 6, Inches(0.8), Inches(1.5), Inches(11.733), Inches(3.2))
    t11 = t11_shape.table
    t11.columns[0].width = Inches(2.0)
    t11.columns[1].width = Inches(2.8)
    t11.columns[2].width = Inches(1.8)
    t11.columns[3].width = Inches(1.8)
    t11.columns[4].width = Inches(1.4)
    t11.columns[5].width = Inches(1.933)

    headers11 = ["Benchmark", "Reasoning Scope", "Standard Debate", "DILS (Ours)", "Delta", "Mitigated Failure Mode"]
    for c_idx, h in enumerate(headers11):
        cell = t11.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = ACCENT_BLUE
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    data11 = [
        ["GSM8K", "Multi-Step Mathematical Logic", "48 / 60 (80.0%)", "54 / 60 (90.0%)", "+10.0%", "Arithmetic sign drift & slips"],
        ["HotpotQA", "Multi-Hop Fact Synthesis", "21 / 60 (35.0%)", "29 / 60 (48.3%)", "+13.3%", "Distractor entity hallucinations"],
        ["HumanEval", "Algorithmic Code Generation", "35 / 60 (58.3%)", "39 / 60 (65.0%)", "+6.7%", "Off-by-one boundary bugs"],
        ["AGGREGATE", "Cross-Benchmark Generalization", "104 / 180 (57.8%)", "122 / 180 (67.8%)", "+10.0%", "Statistically consistent gain"]
    ]

    for r_idx, row in enumerate(data11):
        for c_idx, val in enumerate(row):
            cell = t11.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG if r_idx % 2 == 0 else LIGHT_BLUE
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(10)
            if c_idx in [3, 4]:
                p.font.bold = True
                p.font.color.rgb = EMERALD
            else:
                p.font.color.rgb = TEXT_DARK

    add_card(s11, Inches(0.8), Inches(5.0), Inches(11.733), Inches(1.8), "Heterogeneous Model Architectural Synergy", [
        "On HotpotQA (multi-hop reasoning with distractors), the Heterogeneous ensemble achieved a +25.0% gain (40% → 65%).",
        "Demonstrates that multi-vendor architectural diversity mitigates shared blind spots that homogeneous models struggle to resolve.",
        "Confirms that DILS provides generalizable reliability enhancements beyond the primary domain benchmarks."
    ], header_color=ACCENT_CYAN)
    set_notes(s11, "To confirm that DILS does not overfit to our primary domain benchmark, Slide 11 presents external generalization across 180 executions on GSM8K, HotpotQA, and HumanEval. Across all three benchmarks, DILS delivers consistent improvements, averaging a +10.0% aggregate gain over standard multi-agent debate. Most notably, on HotpotQA's multi-hop reasoning with distractors, heterogeneous routing yielded a 25% gain over homogeneous baselines, confirming that combining distinct model architectures effectively breaks correlated reasoning failures.")

    # ==========================================================
    # SLIDE 12: Controlled Ablation Studies
    # ==========================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12)
    add_header(s12, "Controlled Ablation Studies (Component Isolation)", "Review Stage 3: Empirical Justification of Architectural Necessity")

    # Table on Slide 12
    t12_shape = s12.shapes.add_table(7, 7, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.3))
    t12 = t12_shape.table
    t12.columns[0].width = Inches(2.2)
    t12.columns[1].width = Inches(2.5)
    t12.columns[2].width = Inches(1.3)
    t12.columns[3].width = Inches(1.2)
    t12.columns[4].width = Inches(1.3)
    t12.columns[5].width = Inches(1.2)
    t12.columns[6].width = Inches(2.033)

    headers12 = ["Configuration", "Component Tested", "Accuracy", "ECE", "Halluc.", "Recovery", "Empirical Finding"]
    for c_idx, h in enumerate(headers12):
        cell = t12.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = ACCENT_BLUE
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    data12 = [
        ["Full DILS Framework", "None (All 4 Pillars Active)", "90.0%", "0.0500", "4.2%", "88.5%", "Optimal synergy across all metrics"],
        ["Ablation 1", "No Dynamic Trust Updating", "80.0%", "0.0820", "8.5%", "75.0%", "Slows detection of unreliability"],
        ["Ablation 2", "No Platt Calibration", "85.0%", "0.2800", "6.1%", "80.0%", "Overconfidence re-emerges (ECE 0.28)"],
        ["Ablation 3", "No Cross-Agent Verifier", "61.6%", "0.3500", "24.8%", "0.0%", "-28.4% crash; errors uninspected"],
        ["Ablation 4", "No Retry / Redraft Loop", "57.5%", "0.1200", "18.2%", "0.0%", "-32.5% collapse; detection without repair"],
        ["Ablation 5", "No Heterogeneous Routing", "70.0%", "0.1500", "12.4%", "66.7%", "Same-family models share blind spots"]
    ]

    for r_idx, row in enumerate(data12):
        for c_idx, val in enumerate(row):
            cell = t12.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = LIGHT_EMERALD if r_idx == 0 else (CARD_BG if r_idx % 2 == 1 else LIGHT_BLUE)
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(10)
            if r_idx == 0 or (r_idx in [3, 4] and c_idx == 2):
                p.font.bold = True
                p.font.color.rgb = CRIMSON if r_idx in [3, 4] and c_idx == 2 else EMERALD
            else:
                p.font.color.rgb = TEXT_DARK
    set_notes(s12, "Slide 12 presents our controlled ablation study, which directly answers the vital review question: 'Is every proposed component necessary?' When we disable the Verifier Layer (Ablation 3), task accuracy crashes by 28.4% and the hallucination rate quadruples. When we disable the Autonomous Retry Loop (Ablation 4), accuracy collapses by 32.5% because detecting an error is useless if the system cannot autonomously repair it. Disabling calibration causes ECE to jump back to 0.2800, while disabling heterogeneous routing causes a 20% drop. This demonstrates that all four pillars are empirically essential to the system's performance.")

    # ==========================================================
    # SLIDE 13: Qualitative Results & Deep Forensic Case Studies
    # ==========================================================
    s13 = prs.slides.add_slide(blank_layout)
    set_slide_background(s13)
    add_header(s13, "Qualitative Results & Deep Forensic Case Studies", "Review Stage 3: Autonomous Self-Recovery Dynamics & Transparent Failure Analysis")

    add_card(s13, Inches(0.8), Inches(1.5), Inches(5.6), Inches(2.6), "Case 1: Clinical Pharmacology (MED_02)", [
        "Initial Writer Draft: Recommended standard antibiotic dosage (500mg q8h), toxic for Stage 4 renal failure (eGFR < 30 mL/min).",
        "Verifier Interception: Flagged severe contraindication rule.",
        "Diagnostic Feedback: 'Dose exceeds renal clearance threshold. Adjust to 250mg q24h based on Cockcroft-Gault equation.'",
        "Autonomous Recovery: Writer redrafted; verified clean and approved."
    ], header_color=EMERALD)

    add_card(s13, Inches(6.8), Inches(1.5), Inches(5.6), Inches(2.6), "Case 2: Distributed Software Systems (SWE_04)", [
        "Initial Writer Draft: Implemented async rate limiter with non-atomic token replenishment, causing race condition starvation.",
        "Verifier Interception: AST validator detected unlocked state mutation inside async coroutine.",
        "Autonomous Recovery: Writer introduced asyncio.Lock() around token decrement; re-verified and approved."
    ], header_color=EMERALD)

    add_card(s13, Inches(0.8), Inches(4.4), Inches(11.6), Inches(2.4), "Transparent Forensic Disclosure of the 3 Terminal Failures", [
        "1. LEG_04 (Legal Compliance): Model cited obsolete 2010 EU Standard Contractual Clauses instead of 2021 modern SCCs due to training data boundary.",
        "2. SWE_02 (Concurrency): Thread-safe ring buffer deadlocked under rare lock-free edge cases with high contention concurrency.",
        "3. SWE_05 (Algorithms): Directed graph cycle detection triggered execution timeout boundary rather than algorithmic resolution.",
        "Significance: Documenting boundary failures demonstrates scientific honesty and establishes concrete threats to validity."
    ], header_color=ACCENT_BLUE)
    set_notes(s13, "On Slide 13, we showcase qualitative case studies demonstrating how self-recovery operates in practice. In a clinical pharmacology case, the writer initially suggested a standard 500mg dose that would cause nephrotoxicity in renal failure patients. The Verifier intercepted the claim, delivered the exact Cockcroft-Gault clearance guideline, and the Writer successfully revised the dose to 250mg q24h. In the spirit of scientific transparency, we also document our three terminal failures: an outdated EU legal clause, an extreme concurrency edge case, and an execution timeout, which provide clear boundaries for our validity threats.")

    # ==========================================================
    # SLIDE 14: Baseline Comparisons & Cost-Efficiency
    # ==========================================================
    s14 = prs.slides.add_slide(blank_layout)
    set_slide_background(s14)
    add_header(s14, "Baseline Comparisons & Cost-Efficiency Economics", "Review Stage 3: Effective Cost per Correct Task & Adaptive Gating")

    add_card(s14, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3), "1. Empirical Baseline Comparison", [
        "Evaluated on Frozen Experimental Ledger:",
        "",
        "Single-Pass Unmoderated Baseline:",
        "• Nominal API Cost: $0.000400 per run",
        "• Task Accuracy: 37.5% across 80 multi-suite runs",
        "• Effective Cost: $0.000400 / 0.375 = $0.001067 / correct task",
        "",
        "DILS Proposed Middleware (Ours):",
        "• Nominal API Cost: $0.000733 per run (+58.4% token overhead)",
        "• Task Accuracy: 87.5% across 80 multi-suite runs (90% unique)",
        "• Effective Cost: $0.000733 / 0.875 = $0.000838 / correct task",
        "• Economic Impact: 21.5% Cheaper per verified correct output!",
        "",
        "Takeaway: Higher single-run token spend is offset by eliminating paid-for incorrect tasks."
    ], header_color=ACCENT_BLUE)

    add_card(s14, Inches(6.8), Inches(1.5), Inches(5.6), Inches(5.3), "2. Architectural Paradigm Comparison", [
        "Analytical Derivations under Equivalent Schedules:",
        "",
        "Brute-Force Best-of-N (N=5):",
        "• 5x model call multiplier (nominal cost $0.002000 @ 75% acc)",
        "• Effective Cost: $0.002667 per correct task",
        "• DILS is 68.6% Cheaper than Best-of-N!",
        "",
        "Fixed Multi-Agent Debate (3 x 3 Calls):",
        "• 9x model call multiplier (nominal cost $0.004500 @ 80% acc)",
        "• Effective Cost: $0.005625 per correct task",
        "• DILS is 85.1% Cheaper than Multi-Agent Debate!",
        "",
        "The Adaptive Gating Advantage:",
        "DILS triggers retries only when confidence falls below safety thresholds (averaging 0.325 retries/task), eliminating wasteful consensus calls on easy queries."
    ], header_color=EMERALD)
    set_notes(s14, "A common critique of verification systems is cost and latency. Slide 14 evaluates our economic cost-efficiency. While DILS has a 58.4% higher single-run token overhead due to verification, we evaluate effective cost per correct task. Because the baseline fails in 62.5% of cases, users pay repeatedly for incorrect compute. DILS achieves an effective cost of $0.000838 per correct task—making it 21.5% cheaper than the unshielded baseline. Furthermore, compared to heavy consensus paradigms like multi-agent debate (which blindly invokes 9 model calls per query), DILS uses adaptive gating, triggering verification retries only when necessary (averaging 0.325 retries per task), achieving an 85.1% cost reduction over debate.")

    # ==========================================================
    # SLIDE 15: Implementation Status & Rubric Compliance
    # ==========================================================
    s15 = prs.slides.add_slide(blank_layout)
    set_slide_background(s15)
    add_header(s15, "Implementation Status, Audit & Deliverables", "Review Stage 3: Verification of Review 3 Implementation Deliverables")

    add_card(s15, Inches(0.8), Inches(1.5), Inches(3.6), Inches(5.3), "Methodology & Code", [
        "Full End-to-End Implementation: All 3 tiers implemented in modular Python.",
        "Live API Integration: Tested over OpenRouter endpoints (Llama-3.2, Nemotron, MiniMax).",
        "Mathematical Rigor: Dynamic trust (α, β, S_i), Platt calibration, and MAP attribution formulas fully derived and coded.",
        "Algorithmic Specification: Complete pseudocode for self-recovery state machine."
    ], header_color=ACCENT_BLUE)

    add_card(s15, Inches(4.8), Inches(1.5), Inches(3.6), Inches(5.3), "14-Dimension Scientific Audit", [
        "100% Audit Compliance: Passed all 14 scientific audit dimensions.",
        "Zero-Mock Invariant: Cryptographically verified 0.0% synthetic data.",
        "Numerator/Denominator Audit: All success counts strictly cross-validated.",
        "Wilson Confidence Intervals: Non-overlapping 95% confidence bounds.",
        "Paired Significance: McNemar χ² = 8.10 (p = 0.0044) verified."
    ], header_color=EMERALD)

    add_card(s15, Inches(8.8), Inches(1.5), Inches(3.6), Inches(5.3), "Manuscript & Package", [
        "Manuscript Status: Complete chapters drafted (Intro, Methodology, Experimental Design, Results, Ablation, Limitations).",
        "Publication Target: Peer-reviewed conference / journal manuscripts prepared to camera-ready standards.",
        "Artifact Packaging: SHA-256 frozen benchmark datasets and reproducible logs.",
        "Review 3 Rubric Status: 100% Deliverables Finalized."
    ], header_color=ACCENT_CYAN)
    set_notes(s15, "Slide 15 summarizes our project and implementation deliverables for Review Stage 3. Our system implementation is 100% complete and executing on live APIs. All mathematical formulations and architectural diagrams are finalized. Our experimental dataset has passed a 14-dimension scientific audit confirming zero mock contamination and cryptographic integrity. Complete manuscript chapters covering methodology, experimentation, ablation, and limitations are drafted and ready for review. All deliverables required for Review Stage 3 have been fulfilled.")

    # ==========================================================
    # SLIDE 16: Summary of Contributions & Reviewer Defense Q&A
    # ==========================================================
    s16 = prs.slides.add_slide(blank_layout)
    set_slide_background(s16)
    add_header(s16, "Summary of Contributions & Reviewer Defense Q&A", "Review Stage 3: Scientific Takeaways & Anticipated Defense Inquiries")

    add_card(s16, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3), "Core Scientific Contributions", [
        "1. Middleware Architecture: Developed DILS, a model-agnostic verification middleware for heterogeneous multi-agent systems.",
        "2. Empirical Reliability: Elevated domain accuracy from 35.0% to 90.0% (p = 0.0044) and external benchmarks by +10.0%.",
        "3. Calibration & Safety: Reduced Expected Calibration Error by 86.8% (ECE = 0.0500) and suppressed hallucinations by 83.1%.",
        "4. Autonomous Self-Repair: Demonstrated an 88.46% self-recovery rate via targeted diagnostic feedback loops.",
        "5. Economic Cost Efficiency: Reduced effective cost per verified correct output by 21.5% over baseline and 85.1% over debate."
    ], header_color=ACCENT_BLUE)

    add_card(s16, Inches(6.8), Inches(1.5), Inches(5.6), Inches(5.3), "Anticipated Evaluator Q&A", [
        "Q1: Why is latency higher than baseline?",
        "Ans: Baseline fails 62.5% of the time. In high-liability domains, speed without correctness is a liability. DILS adds verification only where needed.",
        "",
        "Q2: Did you use synthetic mock data?",
        "Ans: 100% live API execution with zero mock strings, cryptographically verified by test assertions.",
        "",
        "Q3: How does DILS save costs if you add a verifier?",
        "Ans: Effective cost per correct task accounts for failed runs. DILS triggers retries on only 0.325 retries/task, avoiding debate's 9x multiplier.",
        "",
        "Q4: Why McNemar test?",
        "Ans: Paired test on the same 20 tasks before/after intervention; χ² = 8.10, p = 0.0044 shows significance against the null hypothesis.",
        "",
        "Q5: Why two trust formulas on Slide 5?",
        "Ans: First is longitudinal track record (EMA); second is operational per-step quality with quadratic penalty on hallucination."
    ], header_color=EMERALD)
    set_notes(s16, "Thank you, respected evaluators. DILS demonstrates that dynamic trust routing, rigorous confidence calibration, and autonomous diagnostic feedback can transform unreliable multi-LLM workflows into dependable, production-ready systems. We look forward to your questions.")

    # Save presentation
    prs.save(pptx_path)
    print(f"Successfully generated 16-slide PowerPoint presentation at: {pptx_path}")

if __name__ == "__main__":
    build_presentation()
