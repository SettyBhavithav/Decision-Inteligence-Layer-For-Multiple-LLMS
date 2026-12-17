import os
import sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def create_document():
    doc = Document()
    
    # Page setup - Landscape for wide comparative table columns
    section = doc.sections[0]
    section.top_margin = Inches(0.55)
    section.bottom_margin = Inches(0.55)
    section.left_margin = Inches(0.55)
    section.right_margin = Inches(0.55)
    section.orientation = 1 # Landscape
    new_width, new_height = section.page_height, section.page_width
    section.page_width = new_width
    section.page_height = new_height

    # Document Header / Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(8)
    p_title.paragraph_format.space_after = Pt(3)
    r_title = p_title.add_run("Comparative Analysis of Reference Research Papers & DILS Architectural Improvements")
    r_title.font.name = "Arial"
    r_title.font.size = Pt(17)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run("Systematic Mapping of Benchmark Datasets, Technical Gaps, and Empirically Implemented Mechanisms in the DILS Framework")
    r_sub.font.name = "Arial"
    r_sub.font.size = Pt(10.5)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(0x59, 0x59, 0x59)

    # Executive Overview
    p_intro = doc.add_paragraph()
    p_intro.paragraph_format.space_after = Pt(10)
    p_intro.paragraph_format.line_spacing = 1.15
    r_intro_bold = p_intro.add_run("Executive Context: ")
    r_intro_bold.font.name = "Calibri"
    r_intro_bold.font.size = Pt(10)
    r_intro_bold.font.bold = True
    r_intro = p_intro.add_run(
        "Modern multi-agent LLM systems exhibit critical vulnerabilities, including cascading unverified generations, poorly calibrated confidence, "
        "rigid coordination patterns, and consensus collapse during debate. Rather than treating individual weaknesses in isolation, the DILS "
        "(Decision Intelligence Layer) framework integrates an end-to-end adaptive supervisory control loop: "
        "[Observe Tasks → Assess Confidence & Role Trust → Gate Decisions → Verify Assertions → Attribute Execution Faults → Trigger Targeted Re-Drafting → Update Reliability States]. "
        "The table below details the 28 foundational reference papers analyzed in this research, their specific evaluation datasets, documented limitations, "
        "and the concrete, demonstrably implemented mechanisms deployed in DILS to overcome them."
    )
    r_intro.font.name = "Calibri"
    r_intro.font.size = Pt(10)

    # Table Setup
    col_widths = [Inches(0.35), Inches(2.2), Inches(1.7), Inches(1.8), Inches(2.0), Inches(2.85)]
    headers = [
        "#", 
        "Reference Paper & Citation", 
        "Core Research Focus", 
        "Evaluation Datasets / Benchmarks Used", 
        "Documented Limitations & Gaps", 
        "Demonstrated DILS Improvements & Mechanisms"
    ]

    table_data = [
        (
            "1",
            "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., NeurIPS 2022 - Google Research)",
            "Step-by-step rationale generation in large foundation models without weight updates.",
            "GSM8K, SVAMP, MultiArith, ASDiv, AQuA-RAT, StrategyQA, Date Understanding, Sports Understanding, Coin Flip.",
            "Unsupervised autoregressive generation allows unverified reasoning steps to propagate and compound; lacks an external assertion verification mechanism.",
            "DILS implements a decoupled Verification Agent (verification_agent.py) that extracts key assertions and checks them against provided reference documents before allowing outputs to proceed."
        ),
        (
            "2",
            "Language Models (Mostly) Know What They Know (Kadavath et al., arXiv 2022 - Anthropic)",
            "Investigating whether LLMs can self-evaluate correctness via probability estimation P(True).",
            "MMLU, TriviaQA, Natural Questions, OpenBookQA, GSM8K, Anthropic Self-Knowledge prompts.",
            "Requires access to internal model log probabilities (P(True)), failing on modern closed commercial APIs (e.g., Claude, OpenAI o1, Gemini).",
            "DILS deploys an API-agnostic 5-feature Platt-scaling calibrator (calibration.py) measuring empirical Expected Calibration Error (ECE = 0.0500 vs. raw baseline 0.3800) without requiring token logits."
        ),
        (
            "3",
            "Large Language Models are Zero-Shot Reasoners (Kojima et al., NeurIPS 2022 - Univ. of Tokyo & Google)",
            "Eliciting multi-step reasoning zero-shot using 'Let's think step by step'.",
            "MultiArith, GSM8K, SVAMP, AQUA-RAT, Last Letter Concatenation, Coin Flip, Date Understanding.",
            "Single-pass generation possesses no recovery mechanism if an intermediate logical step or numerical premise is invalid.",
            "DILS incorporates an iterative Cognitive Re-Draft loop executing up to 4 structured repair attempts with diagnostic error feedback, recovering 88.46% (23/26) of initially failing drafts."
        ),
        (
            "4",
            "Program of Thoughts Prompting: Disentangling Computation from Reasoning (Chen et al., TMLR 2022 - Waterloo & Google)",
            "Decoupling symbolic/numerical computation from semantic reasoning using Python code interpreters.",
            "GSM8K, SVAMP, AQuA, FinQA, ConvFinQA, TabMWP.",
            "Execution sandboxes face arbitrary code vulnerabilities and are largely restricted to numeric/formulaic reasoning rather than multi-domain qualitative tasks.",
            "DILS provides safe, non-code factual extraction and schema-validated metric checkers (verification_metrics.py) spanning Legal, Medical, Financial, and Software specifications."
        ),
        (
            "5",
            "ReAct: Synergizing Reasoning and Acting in Language Models (Yao et al., ICLR 2023 - Princeton & Google)",
            "Interleaving reasoning thoughts and action-execution steps with external tools/search.",
            "HotpotQA (multi-hop QA), FEVER (fact verification), ALFWorld (embodied tasks), WebShop (web decision-making).",
            "Vulnerable to infinite action-observation loops and action hallucination without dynamic reliability modeling of external calls.",
            "DILS embeds a Dynamic Trust Engine (trust_engine.py) that tracks running agent reliability scores (T_i in [0.0, 1.0]) to dynamically moderate agent interactions and gate task approvals."
        ),
        (
            "6",
            "Self-Consistency Improves Chain of Thought Reasoning (Wang et al., ICLR 2023 - Google Research)",
            "Sampling diverse reasoning paths and taking majority vote to select the most consistent answer.",
            "GSM8K, SVAMP, AQuA, StrategyQA, ARC-Challenge, CSQA.",
            "Substantial inference latency and token multiplication (often 20x–40x); majority voting fails when multiple sampled paths replicate the same common hallucination.",
            "DILS substitutes blind token voting with calibrated threshold gating and complexity-aware dynamic bypassing, achieving 90.0% task accuracy with bounded execution calls."
        ),
        (
            "7",
            "Socratic Models: Composing Multimodal Reasoning (Zeng et al., arXiv 2022 - Google)",
            "Composing specialized multimodal models (VLM, LLM, AudioLM) zero-shot via structured language prompts.",
            "ImageNet (zero-shot classification), MS-COCO (captioning), Ego4D (video QA), RoCo (robotic manipulation).",
            "Context saturation across multi-model dialogue turns; lacks fault-attribution when a downstream action fails due to upstream misinterpretation.",
            "DILS establishes role-isolated domain shielding and MAP-based failure attribution, isolating erroneous contextual states from polluting downstream agent memory."
        ),
        (
            "8",
            "STaR: Bootstrapping Reasoning With Reasoning (Zelikman et al., NeurIPS 2022 - Stanford & Google)",
            "Iteratively self-improving LLM reasoning by fine-tuning on self-generated successful rationales.",
            "CommonsenseQA (CSQA), GSM8K, SVAMP, Arithmetic n-digit reasoning.",
            "Requires supervised ground-truth training answers to filter correct rationales; risk of overfitting and reinforcement of spurious correlations.",
            "DILS acts as a zero-retraining inference middleware layer that inspects, moderates, and repairs outputs at runtime without requiring parameter updates or test-set leakage."
        ),
        (
            "9",
            "AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation (Wu et al., ICLR 2024 - Microsoft Research)",
            "General-purpose conversational orchestration framework for multi-agent applications.",
            "HumanEval, GAIA, Math problem-solving subsets, Multi-agent game simulations, custom tool-use scenarios.",
            "Free-form inter-agent chat frequently enters circular dialogue loops, conversational drift, or mutual unverified consensus.",
            "DILS enforces a supervisory middleware architecture: inter-agent communication is structured, intercepted, verified by independent gates, and regulated by hard retry limits."
        ),
        (
            "10",
            "CAMEL: Communicative Agents for 'Mind' Exploration of Large Language Model Society (Li et al., NeurIPS 2023 - KAUST)",
            "Role-playing framework utilizing inception prompting to enable autonomous cooperative multi-agent task execution.",
            "CAMEL-AI Dataset (over 115,000 conversational traces across 20+ roles and 50+ domain tasks), Alpaca benchmark.",
            "Role-playing agents easily succumb to sycophancy, flattering or accepting erroneous teammate claims without critical scrutiny.",
            "DILS separates worker agents from independent verification checkers governed by objective ground-truth extraction rules that cannot be bypassed by prompt flattery."
        ),
        (
            "11",
            "Generative Agents: Interactive Simulacra of Human Behavior (Park et al., UIST 2023 - Stanford & Google)",
            "Simulating believable human behavior using memory streams, reflection trees, and planning engines.",
            "Smallville 2D sandbox environment (25 agents interacting over multiple simulation days), human evaluation interviews.",
            "Unbounded memory growth, retrieval hallucination over extended timelines, and lack of deterministic execution logging.",
            "DILS maintains an immutable execution ledger recording step-level outputs, trust updates, calibration records, and verification verdicts for complete auditability."
        ),
        (
            "12",
            "MetaGPT: Meta Programming for a Multi-Agent Collaborative Framework (Hong et al., ICLR 2024 - DeepWisdom)",
            "Encoding human Standardized Operating Procedures (SOPs) into multi-agent collaborative workflows.",
            "HumanEval, MBPP, SoftwareDev (70 realistic software engineering tasks), SWE-bench subsets.",
            "Rigid, deterministic waterfall SOPs lack dynamic adaptability when an intermediate execution agent encounters an unexpected out-of-domain failure.",
            "DILS provides risk-adaptive routing: tasks are dynamically evaluated based on complexity and confidence, bypassing unnecessary steps for high-trust agents and escalating flagged drafts."
        ),
        (
            "13",
            "Tree of Thoughts: Deliberate Problem Solving with Large Language Models (Yao et al., NeurIPS 2023 - Princeton & DeepMind)",
            "Enabling systematic lookahead, exploration, and backtracking via search algorithms (BFS/DFS) over thought units.",
            "Game of 24, Creative Writing (100 prompts), 5x5 Mini Crosswords.",
            "Evaluating multiple search branches causes combinatorial latency explosion; self-evaluating internal thoughts suffers from confirmed confirmation bias.",
            "DILS deploys an external verification agent with specialized verification prompts, breaking self-evaluation bias while bounding execution within linear retries."
        ),
        (
            "14",
            "Adaptive Data Flywheel: Applying MAPE Control Loops to AI Agent (Shukla et al., EACL 2026 - NVIDIA)",
            "Closed-loop MAPE (Monitor-Analyze-Plan-Execute) control loops for operational enterprise RAG systems.",
            "NVInfo AI Enterprise Dataset (495 real production failure logs across 30,000 corporate employees), internal MoE benchmarks.",
            "Focused primarily on single-agent RAG routing and retrieval tuning; does not address multi-agent error propagation or confidence miscalibration.",
            "DILS implements multi-agent MAPE telemetry: monitoring agent outputs, analyzing confidence/trust, planning targeted re-drafts, and executing domain actions."
        ),
        (
            "15",
            "AgentVerse: Facilitating Multi-Agent Collaboration and Exploring Emergent Behaviors (Chen et al., ICLR 2024 - Tsinghua)",
            "Dynamic multi-agent group orchestration across recruitment, alliance, coordination, and evaluation phases.",
            "FedEval, GSM8K, HumanEval, MGSM, Text-based Embodied AI games (TextWorld).",
            "High token overhead from multi-agent messaging; uncalibrated agents can disproportionately sway team consensus.",
            "DILS integrates trust-weighted gating where agent proposals must satisfy verification thresholds before being integrated into the aggregate solution."
        ),
        (
            "16",
            "ChatEval: Towards Better LLM-based Evaluators through Multi-Agent Debate (Chan et al., ACL 2024 - Tsinghua & HKUST)",
            "Refining natural language generation (NLG) evaluation using multi-agent debate referee teams.",
            "FairEval, Open-ended QA generation, Story summarization, MT-Bench, Human preference datasets.",
            "Prone to 'debate consensus bias' where debating agents converge on a fluent but factually erroneous consensus through peer conformity.",
            "DILS decouples evaluation from debate by enforcing external ground-truth assertion extraction and reference-document overlap metrics."
        ),
        (
            "17",
            "Mixture-of-Agents Enhances Large Language Model Capabilities (Wang et al., arXiv 2024 - Duke & Together AI)",
            "Layered multi-agent architecture where agents aggregate and iteratively synthesize outputs from prior layers.",
            "AlpacaEval 2.0, MT-Bench, FLASK, Arena-Hard.",
            "High Time to First Token (TTFT); errors generated in early layers cascade forward into subsequent synthesis layers unchecked.",
            "DILS inserts intermediate verification checkpoints between execution stages, halting flawed intermediate claims before synthesis can take place."
        ),
        (
            "18",
            "Multiagent Finetuning: Self Improvement with Diverse Reasoning Chains (Subramaniam et al., EMNLP 2024 - MIT & Harvard)",
            "Training an agent society from a shared base model by partitioning learning across diverse interaction traces.",
            "GSM8K, MATH, SVAMP, LogiQA, Big-Bench Hard (BBH).",
            "Requires substantial GPU fine-tuning compute; completely inapplicable to proprietary black-box APIs (e.g., GPT-4, Claude).",
            "DILS functions strictly at inference time across heterogeneous open and proprietary LLMs (NVIDIA NIM, DeepSeek, Llama, Mistral) without weight modifications."
        ),
        (
            "19",
            "Benchmark Self-Evolving: A Multi-Agent Framework for Dynamic LLM Evaluation (Wang et al., EMNLP 2024 - USC & Fudan)",
            "Dynamic benchmark mutation and self-evolution to prevent test data leakage and memorization.",
            "Evolved GSM8K, Evolved CSQA, Evolved LogiQA (using 6 atomic semantic operators).",
            "Diagnostic benchmark framework only; provides no active runtime middleware to detect or intercept reasoning flaws during live execution.",
            "DILS acts as the active runtime defense layer, intercepting and re-drafting flawed intermediate steps when exposed to complex or evolving tasks."
        ),
        (
            "20",
            "Confidence Calibration for Multimodal LLMs: An Empirical Study through Medical VQA (Du et al., ICLR 2025 - Zhejiang)",
            "Multi-strategy fusion interrogation (MS-FBI) to calibrate confidence scores in medical visual question answering.",
            "VQA-RAD, SLAKE, PathVQA (Medical Visual Question Answering benchmarks).",
            "Restricted to single-turn vision-language QA; unable to handle multi-step agent reasoning chains, code execution, or multi-role pipelines.",
            "DILS models trajectory-level confidence calibration across 4 complex enterprise domains (Biomedical, Legal, Financial, Software Engineering), reducing ECE to 0.0500."
        ),
        (
            "21",
            "When Debate Fails: Bias Reinforcement in Large Language Models (Oh et al., arXiv 2025 - KAUST)",
            "Investigating failure modes of Multi-Agent Debate (MAD) and mitigating bias reinforcement via diverse strategic priors.",
            "MetaNIM Arena (game-theoretic adversarial decision tasks), StrategyQA, GSM8K.",
            "Evaluates competitive game-theoretic settings; does not provide an automated supervisory middleware for collaborative enterprise tasks.",
            "DILS replaces open debate with structured verification gating and dynamic trust updates, demonstrating statistically significant gains (McNemar chi2(1) = 9.09, p = 0.0026)."
        ),
        (
            "22",
            "Which Agent Causes Task Failures and When? On Automated Failure Attribution (Zhang et al., ICML 2025 - PSU & Microsoft)",
            "Formalizing automated failure attribution in multi-agent systems and evaluating LLMs on multi-agent execution traces.",
            "Who&When Dataset (failure logs from 127 multi-agent systems spanning coding, QA, web navigation).",
            "Documents that even frontier reasoning models struggle on failure logs (evaluating models achieve only 53.5% agent-level and 14.2% step-level accuracy); lacks live recovery.",
            "DILS integrates runtime MAP failure attribution based on historical trust scores and verification failure codes, immediately pinpointing faulty agents to trigger localized re-drafts."
        ),
        (
            "23",
            "Agentic Confidence Calibration: Holistic Trajectory Calibration (Under Review ICLR 2026 - Anonymous)",
            "Calibrating multi-step autonomous agent trajectory confidence using holistic process-level features.",
            "GAIA, WebArena, WorkArena, Mind2Web, AgentBench, HotpotQA.",
            "Relies heavily on internal token probabilities and model hidden states, limiting its utility on commercial closed-source endpoints.",
            "DILS constructs an API-agnostic calibrator using observable behavioral and verification features (evidence overlap, assertion counts, self-reported scores) compatible with any LLM."
        ),
        (
            "24",
            "AgenTracer: Who is Inducing Failure in the LLM Agentic Systems? (Zhang et al., ICLR 2026 - NUS & CUHK)",
            "RL-based failure attribution framework using counterfactual trace replays and fault injection.",
            "TracerTraj, Who&When, HumanEval-Agent, WebArena subsets.",
            "Heavy offline RL training requirement; counterfactual trace replays introduce extensive post-hoc latency during failure analysis.",
            "DILS performs online failure attribution within the active supervisory middleware in real time (<150ms), guiding immediate retry attempts without re-executing full traces."
        ),
        (
            "25",
            "Demystifying Multi-Agent Debate: The Role of Confidence and Diversity (Zhu et al., ICLR 2026 - Cambridge & Sheffield)",
            "Analyzing how calibrated confidence and candidate diversity prevent homogeneous multi-agent debate from collapsing into error.",
            "GSM8K, MATH, StrategyQA, ARC-Challenge, OpenBookQA, MedQA.",
            "Relies on verbalized model confidence without cross-checking against factual reference constraints; vulnerable to confident misstatements.",
            "DILS couples calibrated verbalized confidence with objective NLI verification gates and dynamic trust weights, ensuring claims are empirically cross-referenced."
        ),
        (
            "26",
            "MASPrism: Lightweight Failure Attribution for Multi-Agent Systems Using Prefill-Stage Signals (Liu et al., arXiv 2026 - Sun Yat-sen)",
            "Fast failure attribution by analyzing prefill-stage signals (negative log-likelihood, attention maps) of a small SLM.",
            "Who&When-HC, TRAIL, ToolBench, WebShop multi-agent logs.",
            "Requires direct access to GPU memory and KV caches of the underlying model, making it incompatible with commercial cloud API endpoints.",
            "DILS achieves API-agnostic attribution via supervisory event monitoring, inspecting inter-agent payloads, schema conformity, and verification deltas without GPU tensor access."
        ),
        (
            "27",
            "Rethinking Failure Attribution in Multi-Agent Systems: A Multi-Perspective Benchmark (In et al., arXiv 2026 - KAUST & Adobe)",
            "Evaluating multi-perspective failure attribution where complex agent failures stem from multiple concurrent root causes.",
            "MP-Bench (Multi-Perspective Failure Attribution Benchmark across 340 complex multi-agent execution traces).",
            "Presents an offline diagnostic benchmark; does not deploy an active runtime mitigation mechanism to isolate multi-causal failures during live execution.",
            "DILS provides active runtime isolation, separating domain agent contexts and maintaining independent trust vectors across roles to prevent multi-agent error compounding."
        ),
        (
            "28",
            "Trust-Aware Multi-Agent Traceability: Confidence-Calibrated Knowledge Graphs (Essam et al., arXiv 2026 - CairoMotive)",
            "Preventing error propagation and orphaned requirements in software engineering using calibrated knowledge graph traces.",
            "Automotive Software Traceability Benchmark (5 industrial datasets: CM1, NASA-93, EBT, WARC, Drone).",
            "Specialized for software requirement traceability; relies on static predefined graph ontologies.",
            "DILS delivers a domain-generalized supervisory middleware experimentally validated across Law, Medicine, Finance, and Software Engineering without static graph constraints."
        )
    ]

    # Create Table
    table = doc.add_table(rows=len(table_data) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = 'Table Grid'

    # Header Formatting
    hdr_cells = table.rows[0].cells
    for i, h_text in enumerate(headers):
        hdr_cells[i].text = h_text
        set_cell_background(hdr_cells[i], "1F4E79")
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=90, right=90)
        for p in hdr_cells[i].paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.name = "Arial"
                r.font.size = Pt(9.0)
                r.font.bold = True
                r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Populate Data
    for row_idx, row in enumerate(table_data):
        cells = table.rows[row_idx + 1].cells
        bg_color = "F7F9FC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, val in enumerate(row):
            cells[col_idx].text = val
            set_cell_background(cells[col_idx], bg_color)
            set_cell_margins(cells[col_idx], top=70, bottom=70, left=90, right=90)
            for p in cells[col_idx].paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER if col_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.line_spacing = 1.15
                for r in p.runs:
                    r.font.name = "Calibri"
                    r.font.size = Pt(8.5)
                    if col_idx == 0:
                        r.font.bold = True
                        r.font.size = Pt(8.5)
                    elif col_idx == 1:
                        r.font.bold = True
                        r.font.color.rgb = RGBColor(0x1F, 0x38, 0x64)
                    elif col_idx == 5:
                        r.font.color.rgb = RGBColor(0x1A, 0x47, 0x2A)

    # Set column widths across all rows
    for row in table.rows:
        for idx, width in enumerate(col_widths):
            row.cells[idx].width = width

    # Page Break for Synthesis Section
    doc.add_page_break()

    # SECTION 2: SYNTHESIS & ARCHITECTURAL NOVELTY LOOP
    p_s2 = doc.add_paragraph()
    p_s2.paragraph_format.space_before = Pt(12)
    p_s2.paragraph_format.space_after = Pt(4)
    r_s2 = p_s2.add_run("1. The Core Novelty: An Integrated Adaptive Supervisory Control Loop")
    r_s2.font.name = "Arial"
    r_s2.font.size = Pt(13)
    r_s2.font.bold = True
    r_s2.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

    p_novelty_desc = doc.add_paragraph()
    p_novelty_desc.paragraph_format.space_after = Pt(10)
    p_novelty_desc.paragraph_format.line_spacing = 1.15
    r_nd = p_novelty_desc.add_run(
        "A critical architectural insight of this research is that multi-agent vulnerabilities cannot be solved by simply adding isolated components "
        "(e.g., adding a prompt verifier or a static calibration score). The primary novelty of DILS lies in synthesizing these mechanisms into an "
        "end-to-end closed supervisory loop that dynamically moderates agent execution in real time:"
    )
    r_nd.font.name = "Calibri"
    r_nd.font.size = Pt(10)

    # Supervisory stages
    loop_stages = [
        ("Step 1 — Task Observation & Intake: ", "The supervisory middleware intercepts the user's multi-step domain task, initializes domain-specific context boundaries, and extracts expected assertion schemas."),
        ("Step 2 — Trust Assessment & Routing: ", "The Dynamic Trust Engine (trust_engine.py) queries historical reliability scores (T_i in [0.0, 1.0]) for candidate agent roles, dynamically selecting either verified or fast-tracked pathways."),
        ("Step 3 — Generation & Process-Level Calibration: ", "Domain worker agents generate structured drafts. The online 5-feature Platt calibrator (calibration.py) scales raw output confidence into an empirical calibration estimate, shrinking Expected Calibration Error from 0.3800 to 0.0500."),
        ("Step 4 — Decoupled Assertion Verification: ", "An independent Verification Agent (verification_agent.py) executes NLI and metric overlap evaluations against ground-truth source context, establishing factual gating without self-evaluation bias."),
        ("Step 5 — Online Failure Attribution: ", "When a verification gate fails, a MAP-based failure attribution module isolates the specific responsible agent and faulty reasoning step based on supervisory event logs in <150ms."),
        ("Step 6 — Cognitive Re-Drafting Loop: ", "Instead of aborting or restarting the entire workflow, DILS injects structured error diagnostics back into the failing agent, successfully repairing 88.46% (23 of 26) of initially flawed drafts within up to 4 bounded retries."),
        ("Step 7 — Reliability State Update: ", "Verification outcomes and error classifications are fed back into the Trust Engine, updating running agent reliability weights and creating an immutable, auditable execution record.")
    ]

    for title, desc in loop_stages:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.line_spacing = 1.15
        r_b = p.add_run("• " + title)
        r_b.font.name = "Calibri"
        r_b.font.size = Pt(9.5)
        r_b.font.bold = True
        r_b.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
        r_d = p.add_run(desc)
        r_d.font.name = "Calibri"
        r_d.font.size = Pt(9.5)

    # SECTION 3: EMPIRICALLY CONFIRMED EXPERIMENTAL EVIDENCE
    p_s3 = doc.add_paragraph()
    p_s3.paragraph_format.space_before = Pt(12)
    p_s3.paragraph_format.space_after = Pt(4)
    r_s3 = p_s3.add_run("2. Empirically Confirmed Experimental Evidence & Statistical Rigor")
    r_s3.font.name = "Arial"
    r_s3.font.size = Pt(13)
    r_s3.font.bold = True
    r_s3.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

    p_stats = doc.add_paragraph()
    p_stats.paragraph_format.space_after = Pt(8)
    p_stats.paragraph_format.line_spacing = 1.15
    r_st = p_stats.add_run(
        "To maintain publication-grade scientific integrity, all claims in the DILS manuscript adhere to verified experimental measurements:"
    )
    r_st.font.name = "Calibri"
    r_st.font.size = Pt(10)

    stat_points = [
        ("Continuity-Corrected McNemar Significance: ", "On the authoritative 20-task multi-domain benchmark (N=20), DILS improves task-level accuracy from 35.0% (7/20) to 90.0% (18/20), achieving statistically significant superiority via the standard continuity-corrected McNemar test: chi2(1) = 9.09, p = 0.0026 (exact binomial p = 0.0010; large effect size Cohen's h = 1.10)."),
        ("Run-Level Performance (N = 80): ", "Across 80 paired executions, DILS increases passing runs from 37.5% (30/80) to 87.5% (70/80) (+50.0 pp gain, chi2_cc = 40.02, p < 0.0001)."),
        ("Calibration Shrinkage: ", "Expected Calibration Error (ECE) is reduced by 86.8%, dropping from 0.3800 down to 0.0500, with Brier score improving by 68.8% (0.3540 to 0.1105)."),
        ("Standard Benchmark Generalization: ", "When evaluated on public out-of-domain benchmarks, DILS yields consistent positive margins: GSM8K (+10.0 pp), HotpotQA (+13.3 pp), and HumanEval (+6.7 pp), while maintaining neutral parity on constrained multiple-choice questions (MMLU: 61.7% to 61.7%)."),
        ("Acknowledged Engineering Trade-Offs: ", "In accordance with scientific transparency, DILS acknowledges single-pass latency (106s to 216s) and token overhead (+58%) as deliberate investments to achieve rigorous verification and eliminate unmoderated cascading hallucinations.")
    ]

    for title, desc in stat_points:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.line_spacing = 1.15
        r_b = p.add_run("• " + title)
        r_b.font.name = "Calibri"
        r_b.font.size = Pt(9.5)
        r_b.font.bold = True
        r_b.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
        r_d = p.add_run(desc)
        r_d.font.name = "Calibri"
        r_d.font.size = Pt(9.5)

    # Save to both project deliverables folder and Desktop
    output_deliverables = r"C:\Users\setty\OneDrive\Desktop\Final Year Project\DILS_Final_Thesis_Deliverables\DILS_Reference_Papers_and_Improvements.docx"
    output_desktop = r"C:\Users\setty\OneDrive\Desktop\DILS_Reference_Papers_and_Improvements.docx"
    
    os.makedirs(os.path.dirname(output_deliverables), exist_ok=True)
    doc.save(output_deliverables)
    doc.save(output_desktop)
    
    print(f"Successfully generated corrected Word Document:")
    print(f"1. {output_deliverables}")
    print(f"2. {output_desktop}")

if __name__ == "__main__":
    create_document()
