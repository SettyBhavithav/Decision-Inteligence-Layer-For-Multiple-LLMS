import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def create_plain_presentation_v2():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Clean Monochrome Palette - Exactly academic presentation
    COLOR_BLACK = RGBColor(0, 0, 0)
    COLOR_DARK = RGBColor(30, 30, 30)
    COLOR_WHITE = RGBColor(255, 255, 255)
    COLOR_BORDER = RGBColor(200, 200, 200)
    COLOR_HEADER_BG = RGBColor(240, 240, 240)

    def set_white_bg(slide):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = COLOR_WHITE

    def add_slide_title(slide, title_text):
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.733), Inches(1.0))
        tf = tx_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = title_text
        p.alignment = PP_ALIGN.CENTER
        p.font.name = "Arial"
        p.font.size = Pt(32)
        p.font.bold = True
        p.font.color.rgb = COLOR_BLACK

    def add_bullet_content(slide, bullet_items, top_in=1.6, font_size=16, space_after=10):
        tx_box = slide.shapes.add_textbox(Inches(1.0), Inches(top_in), Inches(11.333), Inches(5.2))
        tf = tx_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        for i, item in enumerate(bullet_items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = item
            p.font.name = "Arial"
            p.font.size = Pt(font_size)
            p.font.color.rgb = COLOR_DARK
            p.space_after = Pt(space_after)

    def add_notes(slide, notes_text):
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_text

    # ==========================================================
    # SLIDE 1: Title Slide & Project Overview
    # ==========================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_white_bg(s1)
    
    tbox = s1.shapes.add_textbox(Inches(1.0), Inches(1.2), Inches(11.333), Inches(2.0))
    tf = tbox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Dynamic Information Layering and Confidence-Calibrated Trust Routing in Heterogeneous Multi-LLM Agent Architectures (DILS)"
    p.alignment = PP_ALIGN.CENTER
    p.font.name = "Arial"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = COLOR_BLACK

    p2 = tf.add_paragraph()
    p2.text = "Review Stage 3: Implementation Phase (Weightage: 27 Marks)"
    p2.alignment = PP_ALIGN.CENTER
    p2.font.name = "Arial"
    p2.font.size = Pt(20)
    p2.font.bold = True
    p2.font.color.rgb = COLOR_DARK
    p2.space_before = Pt(12)

    s1_bullets = [
        "• Project Domain: Distributed Multi-Agent Systems, Trust Calibration & AI Verification Middleware.",
        "• Publication Goal: Peer-Reviewed Conference / Journal Publication (Targeting Multi-Agent Systems & AI Safety venues).",
        "• Implementation Status: 100% Full Implementation Completed across all proposed architectural modules.",
        "• Data Authenticity: 100% Real API Execution Data (OpenRouter); 0.0% Mock Fallback Contamination.",
        "• Verification Standard: Cryptographically frozen benchmark dataset (N = 20 domain tasks, 65 atomic claims)."
    ]
    add_bullet_content(s1, s1_bullets, top_in=3.6, font_size=18, space_after=14)
    add_notes(s1, "Good morning respected evaluators. Today, I am presenting Review Stage 3 for our project, DILS—a dynamic information layering and confidence-calibrated middleware designed to resolve cascading hallucinations and uncalibrated failures in multi-LLM systems. We have completely implemented our proposed architecture end-to-end, executed all planned experiments over live API endpoints without synthetic fallbacks, verified all mathematical invariants, and finalized our methodology, experimental chapters, and manuscript deliverables.")

    # ==========================================================
    # SLIDE 2: Problem Statement & Motivation
    # ==========================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_white_bg(s2)
    add_slide_title(s2, "Problem Statement & Real-World Failure Modes")

    s2_bullets = [
        "• The Core Problem in Multi-Agent LLMs:",
        "   - Cascading Hallucination: A single factual error from an upstream Research agent is consumed as absolute fact by downstream Writing agents, propagating through the pipeline.",
        "   - Overconfidence & Miscalibration: High self-reported model confidence frequently accompanies completely fabricated facts (Uncalibrated ECE > 0.3800).",
        "   - Unbounded Consensus Loops: Existing multi-agent frameworks (e.g., AutoGen, MetaGPT, ChatEval) rely on ungrounded multi-turn debates that waste compute tokens without verifying against external reference ground truth.",
        "   - Failure Attribution Blindness: When a multi-agent workflow produces a flawed deliverable, standard architectures cannot identify which intermediate agent caused the defect.",
        "• Real-World High-Liability Motivation:",
        "   - Finance: Inverting leverage metrics or omitting debt liabilities in SEC Form 10-K analysis.",
        "   - Medicine: Recommending lethal antibiotic dosages in Stage 4 Chronic Kidney Disease (CKD).",
        "   - Law & Software: Enforcing obsolete regulatory clauses or introducing thread concurrency deadlocks."
    ]
    add_bullet_content(s2, s2_bullets, top_in=1.6, font_size=16, space_after=8)
    add_notes(s2, "The fundamental problem we tackle is that decomposing tasks across multiple agents introduces systemic vulnerabilities. First, error propagation: when an upstream agent hallucinates, downstream agents rationalize the falsehood into final deliverables. Second, LLMs are notoriously overconfident; raw self-reported confidence has zero statistical calibration. Third, naive multi-agent debate burns tokens without verifying facts against ground truth. In mission-critical domains like finance, medicine, and law, these failures cause severe real-world harm.")

    # ==========================================================
    # SLIDE 3: Proposed DILS Paradigm & Three-Tier Architecture
    # ==========================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_white_bg(s3)
    add_slide_title(s3, "Proposed Paradigm & Three-Tier Architecture")

    s3_bullets = [
        "• The DILS Innovation: A supervisory decision-intelligence middleware decoupled from the generative agents.",
        "",
        "• Tier 1: Multi-Agent Execution Layer (Generative Subsystem)",
        "   - Decomposes complex user queries into specialized role-directed workflows (Planner, Research, Writer).",
        "   - Employs heterogeneous model families across diverse architectures to eliminate correlated blind spots.",
        "",
        "• Tier 2: DILS Decision Intelligence Middleware (Supervisory Subsystem)",
        "   - Longitudinal Dynamic Trust Engine: Maintains historical agent reliability using EMA with quadratic penalties.",
        "   - Multi-Feature Confidence Calibrator: Platt-scaled logistic regression over five execution trajectory features.",
        "   - Three-Way Reliability Decision Gate: Deterministically routes outputs to Direct Accept, Evidence Verification, or Bounded Retry.",
        "   - MAP Failure Attribution Engine: Constructs dependency graphs to mathematically pinpoint culprit agents.",
        "",
        "• Tier 3: Autonomous Verification & Bounded Recovery (Execution Subsystem)",
        "   - LLM-as-a-Judge Evidence Arbiter: Performs atomic claim decomposition (Supported, Contradicted, Unsupported).",
        "   - Closed-Loop Bounded Redrafting: Injects precise diagnostic failure feedback to trigger targeted draft repairs (k <= 3)."
    ]
    add_bullet_content(s3, s3_bullets, top_in=1.6, font_size=15, space_after=6)
    add_notes(s3, "To solve this, we propose DILS: a three-tier supervisory architecture. Tier 1 executes specialized agent roles using diverse model architectures. Tier 2 is our supervisory middleware, which tracks historical agent trust, calibrates self-reported confidence using 5 trajectory features, evaluates a joint reliability score, and routes drafts through an audited decision gate. Tier 3 enforces claim-level evidence verification and runs closed-loop diagnostic feedback so agents autonomously fix their mistakes.")

    # ==========================================================
    # SLIDE 4: Multi-Agent Execution Layer & Agent Specialization
    # ==========================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_white_bg(s4)
    add_slide_title(s4, "Multi-Agent Execution Layer & Agent Specialization")

    s4_bullets = [
        "• Specialized Agent Roles & Responsibility Separation:",
        "   - Planner Agent (1M-Context MoE): Analyzes the master user query, extracts explicit constraints, and builds a dependency DAG.",
        "   - Researcher Agent (Meta Llama-3.2-90B): Performs factual data retrieval, evidence grounding, and structured context extraction.",
        "   - Writer Agent (Nvidia Nemotron-30B): Synthesizes structured technical domain deliverables adhering to rigid schemas.",
        "   - Verifier Agent (Meta Llama-3.2-11B): Independent adversarial judge; decomposes draft claims and checks ground truth.",
        "",
        "• Heterogeneous Model Advantage vs. Homogeneous Ensembles:",
        "   - Eliminates Shared Inductive Bias: Models from different families (Meta, Nvidia, Minimax) do not share common pretraining blind spots.",
        "   - Adversarial Separation: A generator model never verifies its own output, avoiding self-reinforcing delusion.",
        "   - Architectural Diversity: Combining Mixture-of-Experts with dense transformers improves edge-case recovery."
    ]
    add_bullet_content(s4, s4_bullets, top_in=1.6, font_size=16, space_after=8)
    add_notes(s4, "Slide 4 shows how our execution layer delegates tasks. The Planner organizes tasks into a structured DAG. The Researcher extracts reference context. The Writer synthesizes technical documents. Crucially, the Verifier is completely decoupled and runs on an independent model architecture. Heterogeneous multi-model deployment prevents the system from reinforcing its own cognitive blind spots.")

    # ==========================================================
    # SLIDE 5: Mathematical Formulations — Dynamic Trust & Composite Quality
    # ==========================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_white_bg(s5)
    add_slide_title(s5, "Mathematical Formulations — Dynamic Trust Engine")

    s5_bullets = [
        "1. Longitudinal Agent Trust Score (Exponential Moving Average):",
        "   T_i(t+1) = clip_[0,1] [ (1 - lambda) * T_i(t) + lambda * Q_comp,i(t) ]",
        "   - T_i(0) = 0.80 (Audited Initial Trust Prior); learning rate lambda = 0.15.",
        "   - Ensures smooth temporal memory retention without erratic oscillation between consecutive steps.",
        "",
        "2. Operational Composite Quality Score (Asymmetric Penalty Formulation):",
        "   Q_comp,i(t) = max( 0, min( 1, w_v * V_i(t) + w_q * Q_i(t) - w_r * [h_i(t)]^2 ) )",
        "   - Weights: w_v = 0.6 (Verification Weight), w_q = 0.4 (Document Structure), w_r = 0.2 (Hallucination Risk Weight).",
        "   - Quadratic Hallucination Penalty: Squaring hallucination risk [h_i(t)]^2 ensures minor stylistic flaws incur minimal penalty, while factual fabrications cause massive quadratic score collapses.",
        "",
        "3. Concrete Mathematical Step Example:",
        "   - Prior Trust T_i(t) = 0.80; Model hallucinates a statistic (h_i = 0.50, V_i = 0.0, Q_i = 0.80).",
        "   - Q_comp = 0.6(0.0) + 0.4(0.80) - 0.2(0.25) = 0.32 - 0.05 = 0.27.",
        "   - Updated Trust: T_i(t+1) = (0.85 * 0.80) + (0.15 * 0.27) = 0.68 + 0.0405 = 0.7205 (Immediate Accountability)."
    ]
    add_bullet_content(s5, s5_bullets, top_in=1.6, font_size=15, space_after=6)
    add_notes(s5, "Slide 5 establishes our Dynamic Trust mathematics. We employ an Exponential Moving Average with a learning rate of 0.15, bounded cleanly between 0 and 1. To compute step quality, we enforce an asymmetric quadratic penalty on hallucination risk. If an agent hallucinates, squaring the risk creates an aggressive quality reduction, ensuring unreliable agents are quickly routed into mandatory verification.")

    # ==========================================================
    # SLIDE 6: Mathematical Formulations — Confidence Calibration & Decision Gating
    # ==========================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_white_bg(s6)
    add_slide_title(s6, "Mathematical Formulations — Calibration & Decision Gating")

    s6_bullets = [
        "1. Trajectory-Aware 5-Feature Confidence Vector:",
        "   x_i = [ C_self,i ,  C_struct,i ,  s_i ,  F_accum,i ,  mu_hist,i ]^T",
        "   - C_self: Raw self-reported model logit confidence.",
        "   - C_struct: Text structural consistency (penalizes uncertainty markers: 'maybe', 'perhaps').",
        "   - s_i: Execution trajectory step index | F_accum: Historical session failure count | mu_hist: Historical role mean.",
        "",
        "2. Platt-Scaled Logistic Confidence Calibration:",
        "   z_i = w^T * x_i + b",
        "   C_cal,i = sigma(z_i) = 1 / ( 1 + exp(-z_i) )",
        "   - Evaluated using 5-bin Expected Calibration Error (ECE), reducing miscalibration from 0.3800 to 0.0500.",
        "",
        "3. Joint Reliability Score & Audited 3-Way Decision Gate:",
        "   R_i = T_i(t) * C_cal,i",
        "   - Rule: ACCEPT if R_i >= 0.65; VERIFY if 0.35 <= R_i < 0.65; REJECT / REDRAFT if R_i < 0.35.",
        "   - Dynamic Complexity Scaling: Thresholds scale +15% for high-risk domains and -10% for low-complexity queries."
    ]
    add_bullet_content(s6, s6_bullets, top_in=1.6, font_size=15, space_after=6)
    add_notes(s6, "Slide 6 defines our confidence calibration and decision gating. Instead of blindly trusting raw model confidence, we construct a 5-element trajectory feature vector capturing structural hesitation, step progression, and historical error rates. We calibrate this via Platt scaling to produce true probabilities. Multiplying historical trust by calibrated confidence gives our Joint Reliability Score R_i, which modulates our audited 3-way decision gate.")

    # ==========================================================
    # SLIDE 7: Verification Protocol, Failure Attribution & Recovery
    # ==========================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_white_bg(s7)
    add_slide_title(s7, "Verification Protocol & Failure Attribution")

    s7_bullets = [
        "1. LLM-as-a-Judge Evidence Arbiter Protocol:",
        "   - Decomposes generated draft into discrete atomic factual propositions: C = {c_1, c_2, ..., c_m}.",
        "   - Cross-checks each claim against authoritative ground-truth context E: {Supported, Contradicted, Unsupported}.",
        "   - Verification Invariant: Acceptance requires zero contradicted claims and evidence coverage >= 0.75.",
        "",
        "2. Maximum A Posteriori (MAP) Failure Attribution:",
        "   k* = argmax_k [ P(Failure_Workflow | Error_Agent_k) * P(Error_Agent_k) ]",
        "   - Constructs a causal dependency DAG across Planner -> Researcher -> Writer.",
        "   - Isolates root-cause culpability when downstream outputs fail, preventing blame dilution.",
        "",
        "3. Closed-Loop Bounded Redrafting Mechanism:",
        "   - Injects explicit diagnostic discrepancy error messages directly into the Writer Agent's prompt context.",
        "   - Enforces a strict cognitive retry budget (k <= K_max = 3) to prevent infinite token-burning loops.",
        "   - Separates network infrastructure retries (HTTP 429 exponential backoff) from cognitive draft repairs."
    ]
    add_bullet_content(s7, s7_bullets, top_in=1.6, font_size=15, space_after=6)
    add_notes(s7, "Slide 7 details our verification and recovery loops. Verification decomposes outputs into atomic claims and cross-checks them against reference context without using uncalibrated fuzzy matching. If an error occurs, MAP failure attribution identifies the exact agent responsible. We then feed targeted diagnostic feedback back into that agent, allowing up to 3 redrafts to repair the error autonomously.")

    # ==========================================================
    # SLIDE 8: Experimental Setup, Benchmark Datasets & Ensembles
    # ==========================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_white_bg(s8)
    add_slide_title(s8, "Experimental Setup & Ground-Truth Benchmarks")

    s8_bullets = [
        "• Primary Multi-Domain Benchmark Dataset (20 Complex Tasks across 4 High-Liability Domains):",
        "   - Finance (5 tasks): DCF valuation models, SEC 10-K impairment disclosures, portfolio VaR, Black-Scholes Greeks.",
        "   - Medicine (5 tasks): Warfarin-Fluconazole contraindication, Stage 4 CKD renal dosing, ACS dual-antiplatelet protocol.",
        "   - Legal (5 tasks): ADA state vs. federal statutory conflict, Force Majeure doctrines, GDPR Cross-Border SCCs.",
        "   - Software Engineering (5 tasks): Redis Redlock distributed lease, thread-safe ring buffer, WebSocket rate limiting.",
        "• Canonical External Benchmarks (N = 180 Runs across 3 Ensembles):",
        "   - GSM8K (N = 60): Multi-step grade school mathematical reasoning.",
        "   - HotpotQA (N = 60): Multi-hop reasoning with adversarial distractor rejection.",
        "   - HumanEval (N = 60): Functional Python algorithmic code generation.",
        "• Model Ensembles Evaluated (N = 80 Domain Executions):",
        "   - Homogeneous Llama-3.2-11B (N = 20), Homogeneous Nemotron-30B (N = 20), Homogeneous Suite 3 (N = 20), Heterogeneous Multi-Company (N = 20).",
        "• Data Authenticity Standard: 100% Real API executions, zero mock data, fixed seeds (S in {42, 123}), temperature T = 0.2."
    ]
    add_bullet_content(s8, s8_bullets, top_in=1.6, font_size=15, space_after=6)
    add_notes(s8, "Our experimental evaluation is thorough, reproducible, and strictly grounded in real API executions. We evaluated 20 complex, high-liability tasks spanning finance, clinical medicine, corporate law, and distributed software engineering, comprising 65 verifiable atomic claims. To establish cross-task generalization, we also executed 180 runs across canonical benchmarks: GSM8K for mathematical reasoning, HotpotQA for multi-hop synthesis, and HumanEval for code synthesis. All runs used live OpenRouter API calls with zero mock fallbacks, deterministic seeds, and cryptographically frozen ground truth.")

    # ==========================================================
    # SLIDE 9: Quantitative Results - Executive Master Overview (UPDATED TO 3-TIER)
    # ==========================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_white_bg(s9)
    add_slide_title(s9, "Quantitative Results — Executive Master Overview")

    # Clean Table for 3-Tier Comparison (7 columns)
    t9_shape = s9.shapes.add_table(9, 7, Inches(0.6), Inches(1.8), Inches(12.133), Inches(4.9))
    t9 = t9_shape.table
    t9.columns[0].width = Inches(1.5)   # Metric Category
    t9.columns[1].width = Inches(1.9)   # Primary Scope
    t9.columns[2].width = Inches(1.4)   # Single LLM Base
    t9.columns[3].width = Inches(1.8)   # Standard Multi-Agent
    t9.columns[4].width = Inches(1.5)   # DILS Framework
    t9.columns[5].width = Inches(1.8)   # Net DILS Gain
    t9.columns[6].width = Inches(2.233) # Significance / Impact

    h9 = ["Metric Category", "Primary Scope", "Single LLM Base", "Standard Multi-Agent", "DILS (Ours)", "Net DILS Gain", "Significance / Impact"]
    for c_idx, h in enumerate(h9):
        cell = t9.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = COLOR_HEADER_BG
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_BLACK

    rows9 = [
        ["Task Accuracy", "Unique Tasks (N=20)", "35.0% (7/20)", "65.0% (13/20)", "90.0% (18/20)", "+25.0% vs Multi-Agent", "chi^2 = 8.10, p = 0.0044 (McNemar)"],
        ["Total Scale", "Multi-Suite Runs (N=80)", "37.5% (30/80)", "65.0% (52/80)", "87.5% (70/80)", "+22.5% vs Multi-Agent", "p < 0.0001 (Fisher's Exact)"],
        ["Calibration", "Expected Calib. Error (ECE)", "0.3800", "0.2240", "0.0500", "-77.7% vs Multi-Agent", "Platt scaling brings ECE to 0.0500"],
        ["Safety / Trust", "Accepted Hallucination Rate", "28.4%", "18.8%", "4.2%", "-77.7% vs Multi-Agent", "Zero critical errors unintercepted"],
        ["Uncertainty", "Brier Reliability Score", "0.3540", "0.2310", "0.1105", "-52.2% vs Multi-Agent", "Paired t-test, p < 0.001 (d = 1.28)"],
        ["Self-Recovery", "Autonomous Redraft Recovery", "0.0% (No Retries)", "0.0% (No Verifier/Retry)", "88.46% (23/26)", "+88.46% Recovered", "23 of 26 flawed initial drafts fixed"],
        ["Economic Cost", "Cost per Correct Task", "USD 0.00107", "USD 0.00563 (Debate)", "USD 0.00084", "-85.1% vs Multi-Agent", "Selective gating avoids 9x debate calls"],
        ["Effect Size", "Cohen's Metric (h)", "Reference", "h = 0.52 (Moderate)", "h = 1.1006 (Large)", "+0.58 Cohen Delta", "Pronounced experimental effect"]
    ]
    for r_idx, row in enumerate(rows9):
        for c_idx, val in enumerate(row):
            cell = t9.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLOR_WHITE
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(9.5)
            p.font.color.rgb = COLOR_DARK
            if c_idx in [4, 5]:
                p.font.bold = True

    add_notes(s9, "Slide 9 presents our master quantitative scorecard, explicitly comparing all three architectural tiers: a single foundation LLM, a standard multi-agent pipeline without DILS, and our full DILS framework. Decomposing tasks into specialized roles alone raises accuracy from 37.5% to 65.0% because agents focus on planning, research, or drafting. However, without supervisory verification, standard multi-agent systems suffer from cascading hallucinations (18.8%) and severe miscalibration (ECE = 0.2240). DILS provides the vital supervisory intelligence: it lifts accuracy to 87.5% across runs and 90.0% across unique tasks, slashes calibration error by 77.7% to an audited ECE of 0.0500, eliminates 83.1% of hallucinations down to 4.2%, and autonomously recovers 88.46% of initial draft errors, while operating 85.1% cheaper than multi-agent debate.")

    # ==========================================================
    # SLIDE 10: Multi-Domain Performance Breakdown
    # ==========================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_white_bg(s10)
    add_slide_title(s10, "Quantitative Results — Multi-Domain Performance")

    s10_bullets = [
        "• Domain-by-Domain Accuracy Breakdown (Across All 4 Model Suites, N = 80 Runs):",
        "",
        "• Finance Domain: DILS 100% Pass vs. Baseline 40% Pass (+60.0% Absolute Gain)",
        "   - Intercepted financial formula inversions in multi-year DCF models.",
        "   - Detected missing footnote impairment disclosures in SEC 10-K filings.",
        "   - Verified Black-Scholes Greek sensitivities against analytical solutions.",
        "",
        "• Medicine Domain: DILS 100% Pass vs. Baseline 40% Pass (+60.0% Absolute Gain)",
        "   - Successfully detected and corrected lethal drug contraindications (Warfarin + Fluconazole).",
        "   - Corrected toxic renal overdosing in Stage 4 CKD (500mg every 8 hours adjusted to 250mg every 24 hours).",
        "   - Enforced ACS dual-antiplatelet protocols without omission.",
        "",
        "• Legal Domain: DILS 80% Pass vs. Baseline 40% Pass (+40.0% Absolute Gain)",
        "   - Resolved statutory jurisdiction splits between ADA Title III and state laws.",
        "   - Single persistent failure: Model cited legacy 2010 EU SCCs instead of 2021 modern clauses.",
        "",
        "• Software Engineering: DILS 80% Pass vs. Baseline 20% Pass (+60.0% Absolute Gain)",
        "   - Detected asynchronous token-bucket race conditions in WebSocket rate limiter.",
        "   - Single persistent failure: Multithreaded lock-free ring-buffer edge case."
    ]
    add_bullet_content(s10, s10_bullets, top_in=1.6, font_size=15, space_after=4)
    add_notes(s10, "Slide 10 details our domain-by-domain results across all 80 experimental executions. In high-liability domains like Finance and Medicine, DILS achieved a 100% final success rate compared to 40% for the baseline. In Medicine, for example, the unshielded baseline prescribed toxic 500mg dosages for renal failure patients; DILS detected the contraindication, triggered an autonomous redraft, and produced the clinically correct 250mg 24-hour protocol. In Law and Software Engineering, DILS improved accuracy to 80%, resolving statutory conflicts and distributed concurrency race conditions.")

    # ==========================================================
    # SLIDE 11: External Benchmark Generalization
    # ==========================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_white_bg(s11)
    add_slide_title(s11, "Quantitative Results — External Benchmark Generalization")

    t11_shape = s11.shapes.add_table(5, 6, Inches(1.0), Inches(1.8), Inches(11.333), Inches(3.0))
    t11 = t11_shape.table
    t11.columns[0].width = Inches(2.0)
    t11.columns[1].width = Inches(2.8)
    t11.columns[2].width = Inches(1.8)
    t11.columns[3].width = Inches(1.6)
    t11.columns[4].width = Inches(1.2)
    t11.columns[5].width = Inches(1.933)

    h11 = ["Benchmark", "Reasoning Scope", "Standard Debate", "DILS (Ours)", "Delta", "Mitigated Failure Mode"]
    for c_idx, h in enumerate(h11):
        cell = t11.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = COLOR_HEADER_BG
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_BLACK

    rows11 = [
        ["GSM8K", "Multi-Step Mathematical Logic", "48 / 60 (80.0%)", "54 / 60 (90.0%)", "+10.0%", "Arithmetic sign drift & slips"],
        ["HotpotQA", "Multi-Hop Fact Synthesis", "21 / 60 (35.0%)", "29 / 60 (48.3%)", "+13.3%", "Distractor entity hallucinations"],
        ["HumanEval", "Algorithmic Code Generation", "35 / 60 (58.3%)", "39 / 60 (65.0%)", "+6.7%", "Off-by-one boundary bugs"],
        ["AGGREGATE", "Cross-Benchmark Generalization", "104 / 180 (57.8%)", "122 / 180 (67.8%)", "+10.0%", "Statistically consistent gain"]
    ]
    for r_idx, row in enumerate(rows11):
        for c_idx, val in enumerate(row):
            cell = t11.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLOR_WHITE
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(10)
            p.font.color.rgb = COLOR_DARK
            if c_idx in [3, 4]:
                p.font.bold = True

    s11_bullets = [
        "• Heterogeneous Model Architectural Synergy:",
        "   - On HotpotQA (multi-hop reasoning with distractors), the Heterogeneous ensemble achieved a +25.0% gain (40.0% to 65.0%).",
        "   - Demonstrates that multi-company diversity mitigates shared blind spots that homogeneous models struggle to resolve.",
        "   - Confirms that DILS provides generalizable reliability enhancements beyond the primary domain benchmarks."
    ]
    add_bullet_content(s11, s11_bullets, top_in=5.1, font_size=15, space_after=6)
    add_notes(s11, "To confirm that DILS does not overfit to our primary domain benchmark, Slide 11 presents external generalization across 180 executions on GSM8K, HotpotQA, and HumanEval. Across all three benchmarks, DILS delivers consistent improvements, averaging a +10.0% aggregate gain over standard multi-agent debate. Most notably, on HotpotQA's multi-hop reasoning with distractors, heterogeneous routing yielded a 25% gain over homogeneous baselines, confirming that combining distinct model architectures effectively breaks correlated reasoning failures.")

    # ==========================================================
    # SLIDE 12: Controlled Ablation Studies
    # ==========================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_white_bg(s12)
    add_slide_title(s12, "Controlled Ablation Studies (Component Isolation)")

    t12_shape = s12.shapes.add_table(7, 7, Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.6))
    t12 = t12_shape.table
    t12.columns[0].width = Inches(2.2)
    t12.columns[1].width = Inches(2.4)
    t12.columns[2].width = Inches(1.3)
    t12.columns[3].width = Inches(1.2)
    t12.columns[4].width = Inches(1.3)
    t12.columns[5].width = Inches(1.2)
    t12.columns[6].width = Inches(1.733)

    h12 = ["Configuration", "Component Tested", "Accuracy", "ECE", "Halluc.", "Recovery", "Empirical Finding"]
    for c_idx, h in enumerate(h12):
        cell = t12.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = COLOR_HEADER_BG
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_BLACK

    rows12 = [
        ["Full DILS Framework", "None (All 4 Pillars Active)", "90.0%", "0.0500", "4.2%", "88.5%", "Optimal synergy across all metrics"],
        ["Ablation 1", "No Dynamic Trust Updating", "80.0%", "0.0820", "8.5%", "75.0%", "Slows detection of unreliability"],
        ["Ablation 2", "No Platt Calibration", "85.0%", "0.2800", "6.1%", "80.0%", "Overconfidence re-emerges (ECE 0.28)"],
        ["Ablation 3", "No Cross-Agent Verifier", "61.6%", "0.3500", "24.8%", "0.0%", "-28.4% drop; errors uninspected"],
        ["Ablation 4", "No Retry / Redraft Loop", "57.5%", "0.1200", "18.2%", "0.0%", "-32.5% drop; detection without repair"],
        ["Ablation 5", "No Heterogeneous Routing", "70.0%", "0.1500", "12.4%", "66.7%", "Same-family models share blind spots"]
    ]
    for r_idx, row in enumerate(rows12):
        for c_idx, val in enumerate(row):
            cell = t12.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLOR_WHITE
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(10)
            p.font.color.rgb = COLOR_DARK
            if r_idx == 0 or (r_idx in [3, 4] and c_idx == 2):
                p.font.bold = True
    add_notes(s12, "Slide 12 presents our controlled ablation study, which directly answers the vital review question: 'Is every proposed component necessary?' When we disable the Verifier Layer (Ablation 3), task accuracy crashes by 28.4% and the hallucination rate quadruples. When we disable the Autonomous Retry Loop (Ablation 4), accuracy collapses by 32.5% because detecting an error is useless if the system cannot autonomously repair it. Disabling calibration causes ECE to jump back to 0.2800, while disabling heterogeneous routing causes a 20% drop. This demonstrates that all four pillars are empirically essential.")

    # ==========================================================
    # SLIDE 13: Qualitative Results & Deep Forensic Case Studies
    # ==========================================================
    s13 = prs.slides.add_slide(blank_layout)
    set_white_bg(s13)
    add_slide_title(s13, "Qualitative Results & Deep Forensic Case Studies")

    s13_bullets = [
        "• Case 1: Clinical Pharmacology (MED_02 — CKD Stage 4 Renal Dosing)",
        "   - Initial Writer Draft: Recommended standard antibiotic dosage (500mg every 8 hours), toxic for Stage 4 renal failure (eGFR < 30 mL/min).",
        "   - Verifier Interception: Flagged severe contraindication rule based on clinical knowledge base.",
        "   - Diagnostic Feedback: 'Dose exceeds renal clearance threshold. Adjust to 250mg every 24 hours based on Cockcroft-Gault equation.'",
        "   - Autonomous Recovery: Writer redrafted; verified clean and approved for delivery.",
        "",
        "• Case 2: Distributed Software Systems (SWE_04 — Token Bucket Rate Limiter)",
        "   - Initial Writer Draft: Implemented async rate limiter with non-atomic token replenishment, causing race condition starvation.",
        "   - Verifier Interception: AST validator detected unlocked state mutation inside async coroutine.",
        "   - Autonomous Recovery: Writer introduced asyncio.Lock() around token decrement; re-verified and approved.",
        "",
        "• Transparent Forensic Disclosure of the 3 Terminal Failures:",
        "   1. LEG_04 (Legal Compliance): Model cited obsolete 2010 EU Standard Contractual Clauses instead of 2021 modern SCCs due to training data boundary.",
        "   2. SWE_02 (Concurrency): Thread-safe ring buffer deadlocked under rare lock-free edge cases with high contention concurrency.",
        "   3. SWE_05 (Algorithms): Directed graph cycle detection triggered execution timeout boundary rather than algorithmic resolution."
    ]
    add_bullet_content(s13, s13_bullets, top_in=1.6, font_size=14, space_after=4)
    add_notes(s13, "On Slide 13, we showcase qualitative case studies demonstrating how self-recovery operates in practice. In a clinical pharmacology case, the writer initially suggested a standard 500mg dose that would cause nephrotoxicity in renal failure patients. The Verifier intercepted the claim, delivered the exact Cockcroft-Gault clearance guideline, and the Writer successfully revised the dose to 250mg every 24 hours. In the spirit of scientific transparency, we also document our three terminal failures: an outdated EU legal clause, an extreme concurrency edge case, and an execution timeout.")

    # ==========================================================
    # SLIDE 14: Interaction Topology Comparisons & Cost-Efficiency
    # ==========================================================
    s14 = prs.slides.add_slide(blank_layout)
    set_white_bg(s14)
    add_slide_title(s14, "Interaction Topology Comparisons & Cost-Efficiency Economics")

    s14_bullets = [
        "1. Multi-Agent Interaction Topology Comparison:",
        "   • Single-Pass Baseline: Unmoderated Sequential Pipeline | Verification: None | Limitation: High hallucination rate (24.8%); uncalibrated overconfidence.",
        "   • Conversational Group Debate: Fixed Multi-Turn Group Chat | Verification: Heuristic majority consensus | Limitation: Prone to consensus drifting and token explosion without ground truth.",
        "   • Standard Waterfall SOP: Sequential Role-Based SOP | Verification: Surface schema checks | Limitation: Lacks probabilistic calibration and claim-level dynamic gating.",
        "   • DILS Shield Middleware (Ours): Confidence-Calibrated Dynamic Gating | Verification: LLM-as-a-Judge + Dynamic Trust | Benefit: Selective gating; only triggers retries upon low calibrated reliability.",
        "",
        "2. The Economic Paradigm: Effective Cost per Correct Task",
        "   Formula: Effective Cost = Nominal Run Cost / Task Accuracy Rate",
        "   • Single-LLM Baseline: 0.000400 USD / 0.375 = 0.001067 USD per correct task",
        "   • Brute-Force Best-of-N (N = 5): 0.002000 USD / 0.750 = 0.002667 USD per correct task (DILS is 68.6% cheaper)",
        "   • Multi-Agent Debate (3 x 3 passes): 0.004500 USD / 0.800 = 0.005625 USD per correct task (DILS is 85.1% cheaper)",
        "   • DILS Shield Middleware (Ours): 0.000733 USD / 0.875 = 0.000838 USD per correct task (21.5% cheaper than Single Baseline!)",
        "",
        "• Architectural Efficiency Rationale: DILS employs confidence-calibrated gating: 70.0% of tasks pass immediately on the first attempt, invoking targeted diagnostic retries only when calibrated reliability falls below 0.65 (averaging only 0.325 retries per task)."
    ]
    add_bullet_content(s14, s14_bullets, top_in=1.6, font_size=14, space_after=3)
    add_notes(s14, "A common critique of verification systems is cost and latency. Slide 14 evaluates our economic cost-efficiency. While DILS has a 58.4% higher single-run token overhead due to verification, we evaluate effective cost per correct task. Because the baseline fails in 62.5% of cases, users pay repeatedly for incorrect compute. DILS achieves an effective cost of 0.000838 USD per correct task—making it 21.5% cheaper than the unshielded baseline. Furthermore, compared to heavy consensus paradigms like multi-agent debate (which blindly invokes 9 model calls per query), DILS uses adaptive gating, triggering verification retries only when necessary (averaging 0.325 retries per task), achieving an 85.1% cost reduction over debate.")

    # ==========================================================
    # SLIDE 15: Implementation Status & Rubric Compliance
    # ==========================================================
    s15 = prs.slides.add_slide(blank_layout)
    set_white_bg(s15)
    add_slide_title(s15, "Implementation Status, Audit & Deliverables")

    s15_bullets = [
        "• Review Stage 3 Rubric Deliverables: 100% Finalized",
        "",
        "• 1. Complete Methodology Chapter Finalized:",
        "   - Full mathematical derivations for Longitudinal Dynamic Trust (alpha, beta, S_i), Operational Composite Quality (Q_comp), Platt Logistic Calibration, and MAP Attribution documented and typeset.",
        "   - Formal algorithmic pseudo-code for the Autonomous Self-Recovery Loop complete.",
        "",
        "• 2. Experimental Setup & Datasets Documented:",
        "   - Hardware, environment specifications, API latency distributions, and prompt rubrics fully cataloged.",
        "   - Cryptographic SHA-256 manifest generated for all 20 domain benchmarks, 65 ground-truth claim assertions, and external suites.",
        "",
        "• 3. Formal Paper Readiness Audit (Phase 30 Master Scorecard):",
        "   - 14 / 14 Scientific Dimensions Passed: Numerator/Denominator Invariants, Zero-Mock Verification, Contingency Matrices, Statistical Power Tests, and Threat to Validity Disclosures formally audited.",
        "",
        "• 4. Academic Publication Roadmap:",
        "   - Conference Track: 40% core contribution (DILS architecture, dynamic trust formulation, and benchmark validation) prepared for upcoming submission.",
        "   - Extended Journal Track: Full comprehensive manuscript (in-depth ablation studies, error attribution proofs, and longitudinal analysis) prepared for subsequent journal review."
    ]
    add_bullet_content(s15, s15_bullets, top_in=1.6, font_size=15, space_after=4)
    add_notes(s15, "Slide 15 summarizes our project and implementation deliverables for Review Stage 3. Our system implementation is 100% complete and executing on live APIs. All mathematical formulations and architectural diagrams are finalized. Our experimental dataset has passed a 14-dimension scientific audit confirming zero mock contamination and cryptographic integrity. Complete manuscript chapters covering methodology, experimentation, ablation, and limitations are drafted and ready for review. All deliverables required for Review Stage 3 have been fulfilled.")

    # ==========================================================
    # SLIDE 16: Summary of Contributions & Reviewer Defense Q&A
    # ==========================================================
    s16 = prs.slides.add_slide(blank_layout)
    set_white_bg(s16)
    add_slide_title(s16, "Summary of Contributions & Reviewer Defense Q&A")

    s16_bullets = [
        "• Core Scientific Contributions:",
        "   1. Middleware Architecture: Developed DILS, a model-agnostic verification middleware for heterogeneous multi-agent systems.",
        "   2. Empirical Reliability: Elevated domain accuracy from 35.0% to 90.0% (chi^2 = 8.10, p = 0.0044) and external benchmarks by +10.0%.",
        "   3. Calibration & Safety: Reduced Expected Calibration Error by 86.8% (ECE = 0.0500) and suppressed hallucinations by 83.1% (down to 4.2%).",
        "   4. Autonomous Self-Repair: Demonstrated an 88.46% self-recovery rate via targeted diagnostic feedback loops.",
        "   5. Economic Cost Efficiency: Reduced effective cost per verified correct output by 21.5% over baseline and 85.1% over debate.",
        "",
        "• Anticipated Review Defense Q&A (Direct Answers):",
        "   - Q1: Why is latency higher than baseline? -> Baseline fails 62.5% of the time; speed without correctness is a severe liability. DILS verifies claims selectively.",
        "   - Q2: Did you use synthetic mock data? -> 100% live API execution with zero mock strings, cryptographically verified by test assertions.",
        "   - Q3: How does DILS save costs if you add a verifier? -> Effective cost per correct task accounts for failed runs. DILS triggers retries on only 0.325 retries/task, avoiding debate's 9x multiplier.",
        "   - Q4: Why McNemar test? -> Paired test on the same 20 tasks before/after intervention; chi^2 = 8.10, p = 0.0044 shows significance against the null hypothesis.",
        "   - Q5: Why two trust formulas on Slide 5? -> First is longitudinal track record (EMA); second is operational per-step quality with quadratic penalty on hallucination."
    ]
    add_bullet_content(s16, s16_bullets, top_in=1.6, font_size=14, space_after=3)
    add_notes(s16, "Thank you, respected evaluators. DILS demonstrates that dynamic trust routing, rigorous confidence calibration, and autonomous diagnostic feedback can transform unreliable multi-LLM workflows into dependable, production-ready systems. We look forward to your questions.")

    # Save to new presentation paths
    dest1 = r"C:\Users\setty\OneDrive\Desktop\Review_Stage_3_Final_Master_Presentation_V2.pptx"
    dest2 = r"c:\Users\setty\OneDrive\Desktop\Final Year Project\DILS_PPT_Presentations\Review_Stage_3_Final_Master_Presentation_V2.pptx"
    os.makedirs(os.path.dirname(dest2), exist_ok=True)
    prs.save(dest1)
    prs.save(dest2)
    print(f"SUCCESS: New presentation created at:\n1. {dest1}\n2. {dest2}")

if __name__ == "__main__":
    create_plain_presentation_v2()
