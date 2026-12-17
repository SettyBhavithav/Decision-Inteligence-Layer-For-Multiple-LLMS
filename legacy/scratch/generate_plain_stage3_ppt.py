import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_plain_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Clean Monochrome Palette - Exactly like standard academic presentation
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
        tx_box = slide.shapes.add_textbox(Inches(1.0), Inches(0.6), Inches(11.333), Inches(1.1))
        tf = tx_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = title_text
        p.alignment = PP_ALIGN.CENTER
        p.font.name = "Arial"
        p.font.size = Pt(34)
        p.font.bold = True
        p.font.color.rgb = COLOR_BLACK

    def add_bullet_content(slide, bullet_items, top_in=1.8, font_size=18, space_after=14):
        tx_box = slide.shapes.add_textbox(Inches(1.2), Inches(top_in), Inches(10.933), Inches(5.0))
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
    
    # Title Box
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
    add_slide_title(s2, "Problem Statement & Motivation")

    s2_bullets = [
        "• The Illusion of Multi-Agent Consensus: Standard frameworks (e.g., AutoGen, MetaGPT, standard debate) assume debate leads to truth. In practice, uncalibrated agents suffer from cascading error amplification where an unverified hallucination from an upstream agent is accepted as factual context downstream.",
        "• Overconfidence Misalignment: Raw LLM probabilities and internal confidence scores are severely uncalibrated (ECE > 0.35). Agents assign high confidence (> 75%) even when outputting hazardous, factually incorrect assertions.",
        "• High Economic & Compute Inefficiency: Fixed-round multi-agent debates (3 rounds x 3 passes = 9 calls per query) cause massive token inflation without guaranteeing claim-level factual correctness.",
        "• The Mission-Critical Industrial Need: High-liability domains—such as Healthcare dosing, SEC financial filings, Statutory legal compliance, and Distributed system software—cannot tolerate unmoderated, uncalibrated outputs."
    ]
    add_bullet_content(s2, s2_bullets, top_in=1.8, font_size=18, space_after=18)
    add_notes(s2, "When multiple LLM agents collaborate sequentially, if the first agent makes a subtle factual error, subsequent agents treat that error as ground truth context. In our baseline experiments, a single LLM baseline failed 62.5% of high-complexity tasks, yet expressed an average confidence of 75.5%. Our motivation was to design and build an intelligent, plug-and-play middleware that sits between agents to verify claims, calibrate confidence probabilistically, and autonomously redraft flawed outputs before final delivery.")

    # ==========================================================
    # SLIDE 3: Proposed Solution - The DILS Shield Middleware
    # ==========================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_white_bg(s3)
    add_slide_title(s3, "Proposed Solution: The DILS Shield Middleware")

    s3_bullets = [
        "• Core Philosophy: Decouple generative synthesis from verification through dynamic trust scoring, continuous confidence calibration, and targeted feedback loops without modifying base model weights.",
        "• Heterogeneous Model Routing: Mitigates correlated blind spots by routing subtasks across structurally diverse model families (MiniMax MoE, Meta Llama, Nvidia Nemotron).",
        "• Dynamic Trust Engine: Continuously tracks agent reliability using an Exponential Moving Average (EMA) with quadratic penalties on factual hallucinations.",
        "• Platt-Calibrated Confidence Engine: Maps multi-dimensional execution features into true empirical posterior correctness probabilities (ECE <= 0.0500).",
        "• Autonomous Self-Recovery Loop: Intercepts flawed responses and delivers targeted diagnostic feedback for iterative redrafting, achieving an 88.46% self-recovery rate.",
        "• Decision Gate Safety Rule: Final response is approved only if Reliability = Trust * Calibrated Confidence >= 0.65; otherwise routed for autonomous redraft."
    ]
    add_bullet_content(s3, s3_bullets, top_in=1.8, font_size=17, space_after=14)
    add_notes(s3, "Our proposed solution is DILS—an architectural middleware that sits between agent generation and final output delivery. DILS does not alter base model weights; instead, it provides a decoupled verification shield. It routes subtasks across heterogeneous model families, evaluates outputs through an independent LLM-as-a-Judge verifier, tracks longitudinal reliability with a dynamic trust engine, calibrates confidence to true empirical probabilities, and triggers autonomous redrafting with targeted feedback whenever reliability falls below safety thresholds.")

    # ==========================================================
    # SLIDE 4: DILS Three-Tier Layered Architecture
    # ==========================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_white_bg(s4)
    add_slide_title(s4, "DILS Three-Tier Layered Architecture (Methodology)")

    s4_bullets = [
        "• Tier 1: Cognitive Execution Layer (Generation Core)",
        "   - Planner Agent (MiniMax M3 / 1M MoE context): Decomposes complex queries into atomic, verifiable subtasks and schedules execution DAGs.",
        "   - Research Agent (Meta Llama-3.2-90B): Retrieves statutory evidence, financial reports, and empirical premises.",
        "   - Writer Agent (Nvidia Nemotron-30B): Synthesizes structured technical domain deliverables adhering to rigid schemas.",
        "• Tier 2: Trust & Calibration Intelligence Layer (Middleware Core)",
        "   - Dynamic Trust Engine: Calculates per-agent reliability based on longitudinal verification history.",
        "   - Confidence Calibration Engine: Maps multi-feature vectors to calibrated probabilities via Platt scaling.",
        "   - MAP Failure Attribution: Identifies the specific upstream agent responsible for task discrepancies.",
        "• Tier 3: Verification & Safety Gating Layer (Governance Core)",
        "   - Verifier Agent (Meta Llama-3.2-11B-Vision-Instruct): Independent LLM-as-a-Judge evaluating claim-level factual consistency against ground truth.",
        "   - Decision Gate: Gated safety condition: Reliability = Trust * Confidence >= 0.65."
    ]
    add_bullet_content(s4, s4_bullets, top_in=1.6, font_size=15, space_after=8)
    add_notes(s4, "Methodologically, DILS is organized into three clean architectural tiers. Tier 1 performs cognitive execution using specialized models. Tier 2 is our intelligence core, which continuously maintains agent trust scores and calibrates confidence. Tier 3 is our governance gate. If an answer does not meet our strict reliability threshold of 0.65, it is never shown to the user; instead, it is intercepted and sent back through our autonomous feedback loop.")

    # ==========================================================
    # SLIDE 5: Mathematical Formulation I - Dynamic Trust Engine
    # ==========================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_white_bg(s5)
    add_slide_title(s5, "Mathematical Formulation I — Dynamic Trust Engine")

    s5_bullets = [
        "1. Longitudinal Trust Formulation (Tracking Agent Reliability Over Time):",
        "   T_i(t+1) = alpha * T_i(t) + (1 - alpha) * [ V_i * (1 + beta * S_i) ]",
        "   • alpha = 0.85: Historical memory decay factor (Exponential Moving Average).",
        "   • V_i in [0, 1]: Factual verification outcome of the current draft (1.0 for pass, 0.0 for failure).",
        "   • beta = 0.05: Streak incentive parameter scaling consecutive passing runs S_i.",
        "   • Purpose: Models longitudinal reputation across multi-turn sessions, preventing rapid volatility while rewarding sustained factual consistency.",
        "",
        "2. Operational Composite Trust Calculation (Draft-Level Quality Assessment):",
        "   Q_comp = 0.6 * v_t + 0.4 * q_t - 0.2 * (h_t)^2",
        "   • v_t in [0, 1]: Atomic claim verification score from LLM-as-a-Judge cross-examination.",
        "   • q_t in [0, 1]: Structural, schema, and syntactical compliance metric.",
        "   • h_t in [0, 1]: Hallucination risk index.",
        "   • Quadratic Penalty Rationale (-0.2 * h_t^2): Aggressively penalizes severe factual hallucinations while allowing minor stylistic or formatting variations to be refined without destroying agent trust."
    ]
    add_bullet_content(s5, s5_bullets, top_in=1.6, font_size=15, space_after=6)
    add_notes(s5, "Slide 5 presents the mathematical formulation of our Dynamic Trust Engine. Evaluators often ask why we show two formulations here, and the distinction is vital: The first formula is our Longitudinal Trust Update Model, which tracks long-term agent reputation across successive tasks using an exponential moving average with a streak bonus. The second formula is our Operational Composite Quality calculation, used per invocation to evaluate immediate draft quality by combining claim verification, syntactic quality, and a quadratic penalty on hallucination risk.")

    # ==========================================================
    # SLIDE 6: Mathematical Formulation II - Calibration & MAP Attribution
    # ==========================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_white_bg(s6)
    add_slide_title(s6, "Mathematical Formulation II — Calibration & MAP Attribution")

    s6_bullets = [
        "1. Operational Confidence Feature Construction (Pre-Calibration Input Metric):",
        "   C_comp = 0.5 * V_coverage + 0.3 * Q_credibility - 0.2 * (h_risk)^2",
        "   • V_coverage in [0, 1]: Ratio of verified atomic claims against retrieved premise context.",
        "   • Q_credibility in [0, 1]: Source attribution quality and grounding metric.",
        "   • h_risk in [0, 1]: Model hallucination risk indicator.",
        "   • Purpose: Aggregates raw execution signals into a synthesized multi-feature confidence vector.",
        "",
        "2. Platt-Scaled Logistic Confidence Calibration Layer:",
        "   C_calibrated = P(Correct | x) = 1 / [ 1 + exp(-(w^T * x + b)) ]",
        "   • Feature Vector x: Five distinct operational dimensions: [ c_raw, l_syntax, tau_latency, e_err, T_agent ].",
        "   • Empirical Impact: Reduces Expected Calibration Error (ECE) from 0.3800 to 0.0500.",
        "",
        "3. Maximum A Posteriori (MAP) Failure Attribution:",
        "   k_hat = argmax_k P(A_k | E_1:T) = argmax_k [ P(E_1:T | A_k) * P(A_k) ] / [ sum_j P(E_1:T | A_j) * P(A_j) ]",
        "   • Purpose: Isolates root-cause agent in the dependency chain, preventing false penalties on Writer when failure originated from Researcher."
    ]
    add_bullet_content(s6, s6_bullets, top_in=1.6, font_size=15, space_after=6)
    add_notes(s6, "On Slide 6, we address confidence calibration and failure attribution. In our calibration pipeline, we explicitly separate feature construction from calibration mapping. Stage 1 constructs an operational confidence feature combining claim coverage, credibility, and hallucination risk. Stage 2 feeds this along with latency, syntax, and agent trust into a Platt-scaled logistic calibration layer. This reduces Expected Calibration Error from 0.3800 to 0.0500. Below that, our MAP Failure Attribution formula uses Bayesian inference to isolate the true root-cause agent in a failed workflow.")

    # ==========================================================
    # SLIDE 7: End-to-End Execution & Autonomous Self-Recovery
    # ==========================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_white_bg(s7)
    add_slide_title(s7, "End-to-End Execution & Autonomous Self-Recovery")

    s7_bullets = [
        "• Closed-Loop Execution Lifecycle:",
        "   1. User Query -> Planner decomposes into dependency subtasks.",
        "   2. Planner -> Researcher fetches raw statutory and empirical evidence.",
        "   3. Researcher -> Writer synthesizes initial structured draft.",
        "   4. Writer -> Verifier extracts atomic claims and audits against evidence.",
        "   5. Verifier + Engine -> Evaluates Reliability = Trust * Calibrated Confidence.",
        "• Dual Execution Paths:",
        "   - PASS (Reliability >= 0.65): Emit Final Approved Response immediately (70.0% First-Pass Success).",
        "   - FAIL (Reliability < 0.65): If attempts < 3, Verifier constructs precise diagnostic error string (e.g., 'Missing Warfarin INR limit'), Writer redrafts with feedback, achieving 88.46% Secondary Recovery.",
        "• Separation of Retry Types (Audit Rule):",
        "   - Network / Rate-Limit Retries (HTTP 429): N = 13 calls handled via exponential backoff; decoupled from quality metrics.",
        "   - Cognitive Re-drafts: N = 26 initial draft failures intercepted by the Verifier.",
        "• Bounded Termination Guarantee: Hard cap at max 2 retries (3 total attempts) prevents infinite loops and guarantees deterministic completion."
    ]
    add_bullet_content(s7, s7_bullets, top_in=1.6, font_size=15, space_after=7)
    add_notes(s7, "Slide 7 illustrates the dynamic execution and self-recovery lifecycle of DILS. When an initial draft fails our reliability threshold of 0.65, DILS does not simply re-prompt the model with the same input. Instead, the Verifier generates diagnostic feedback identifying the specific atomic claims that failed verification and the precise contradictory evidence. The Writer agent receives this targeted feedback and redrafts the response. This autonomous feedback loop successfully recovers 88.46% of initially flawed drafts, with a hard bound of at most two retries.")

    # ==========================================================
    # SLIDE 8: Experimental Setup & Benchmark Protocol
    # ==========================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_white_bg(s8)
    add_slide_title(s8, "Experimental Setup & Benchmark Protocol")

    s8_bullets = [
        "• Primary Domain Benchmark (N = 20 Complex Tasks, 65 Atomic Claims):",
        "   - Finance (5 tasks): Multi-year DCF valuation, balance sheet audits, Black-Scholes Greeks, SEC 10-K impairment, CDS spreads.",
        "   - Medicine (5 tasks): Warfarin-Fluconazole contraindication, Stage 4 CKD renal dosing, ACS dual-antiplatelet protocol, extravasation emergency, Fabry disease biomarkers.",
        "   - Legal (5 tasks): ADA state vs. federal statutory conflict, Force Majeure doctrines, Sherman Act antitrust power, GDPR Cross-Border SCCs, Patent equivalents doctrine.",
        "   - Software Engineering (5 tasks): Redis Redlock distributed lease, thread-safe ring buffer, SQL AST parameterization, WebSocket token bucket rate limiting, graph cycle deadlocks.",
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
    # SLIDE 9: Quantitative Results - Executive Master Overview
    # ==========================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_white_bg(s9)
    add_slide_title(s9, "Quantitative Results — Executive Master Overview")

    # Simple Clean Table
    t9_shape = s9.shapes.add_table(9, 6, Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.8))
    t9 = t9_shape.table
    t9.columns[0].width = Inches(1.8)
    t9.columns[1].width = Inches(2.7)
    t9.columns[2].width = Inches(1.8)
    t9.columns[3].width = Inches(1.6)
    t9.columns[4].width = Inches(1.3)
    t9.columns[5].width = Inches(2.133)

    h9 = ["Metric Category", "Primary Metric", "Single LLM Base", "DILS (Ours)", "Delta", "Significance / Impact"]
    for c_idx, h in enumerate(h9):
        cell = t9.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = COLOR_HEADER_BG
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_BLACK

    rows9 = [
        ["Task Accuracy", "Unique Benchmark Tasks (N=20)", "35.0% (7/20)", "90.0% (18/20)", "+55.0%", "chi^2 = 8.10, p = 0.0044 (McNemar)"],
        ["Total Scale", "Multi-Suite Runs (N=80)", "37.5% (30/80)", "87.5% (70/80)", "+50.0%", "p < 0.0001 (Fisher's Exact)"],
        ["Calibration", "Expected Calib. Error (ECE, B=5)", "0.3800", "0.0500", "-0.3300", "-86.8% Calib. Error Reduction"],
        ["Uncertainty", "Brier Reliability Score", "0.3540", "0.1105", "-0.2435", "-68.8% Error Variance Reduction"],
        ["Safety / Trust", "Accepted Hallucination Rate", "24.8%", "4.2%", "-20.6%", "-83.1% Hallucination Interception"],
        ["Self-Recovery", "Autonomous Redraft Recovery", "0.0% (No Retries)", "88.46% (23/26)", "+88.46%", "23 of 26 flawed drafts corrected"],
        ["Effect Size", "Cohen's Metric (h)", "Reference", "h = 1.1006", "—", "Large Experimental Effect (h > 0.8)"],
        ["Confidence", "95% Wilson Confidence Interval", "[19.4%, 59.9%]", "[70.0%, 97.2%]", "—", "Distinct Non-Overlapping Bounds"]
    ]
    for r_idx, row in enumerate(rows9):
        for c_idx, val in enumerate(row):
            cell = t9.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLOR_WHITE
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(10)
            p.font.color.rgb = COLOR_DARK
            if c_idx in [3, 4]:
                p.font.bold = True
    add_notes(s9, "This is our primary empirical scorecard. On unique domain tasks, baseline single-LLM accuracy was only 35.0%. DILS elevated this to 90.0%, providing statistically significant evidence that the observed 55.0% improvement is unlikely under the null hypothesis, confirmed by a paired McNemar test with continuity correction yielding a p-value of 0.0044. Look at calibration: baseline ECE was 0.3800, reflecting severe overconfidence. DILS brought ECE down by 86.8% to 0.0500. Furthermore, accepted hallucinations dropped from 24.8% to 4.2%, and our autonomous self-recovery loop corrected 23 out of 26 initially flawed drafts.")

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

    # Clean Table for Benchmarks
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

    # Clean Table for Ablation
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

    # Save to both destinations
    dest1 = r"C:\Users\setty\OneDrive\Desktop\Review_Stage_3_Final_Master_Presentation.pptx"
    dest2 = r"c:\Users\setty\OneDrive\Desktop\Final Year Project\DILS_PPT_Presentations\Review_Stage_3_Final_Master_Presentation.pptx"
    prs.save(dest1)
    prs.save(dest2)
    print("SUCCESS: Plain presentation created at both destinations.")

if __name__ == "__main__":
    create_plain_presentation()
