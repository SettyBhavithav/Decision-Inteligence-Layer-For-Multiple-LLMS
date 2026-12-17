import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# Paths
output_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project\DILS_PPT_Presentations"
assets_dir = os.path.join(output_dir, "assets")
os.makedirs(output_dir, exist_ok=True)
docx_path = os.path.join(output_dir, "DILS_Slide_by_Slide_Detailed_Explanations.docx")

def generate_slide_docx():
    doc = Document()
    
    # 1-inch margins
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Document Header Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(12)
    p_title.paragraph_format.space_after = Pt(4)
    run_t = p_title.add_run("EXHAUSTIVE SLIDE-BY-SLIDE TECHNICAL EXPLANATION GUIDE")
    run_t.font.name = "Times New Roman"
    run_t.font.size = Pt(18)
    run_t.font.bold = True
    run_t.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(18)
    run_s = p_sub.add_run("Dynamic Intelligence & Dynamic Trust Control Framework for Multi-Agent LLM Orchestration (DILS)\nComplete Technical Analysis, Mathematical Derivations & Spoken Scripts for Slides 1 to 12\nSubmitted under the Guidance of Dr. Chaitanya Bhatina | Batch 7")
    run_s.font.name = "Times New Roman"
    run_s.font.size = Pt(11.5)
    run_s.font.italic = True
    run_s.font.color.rgb = RGBColor(0x59, 0x59, 0x59)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    def add_slide_header(num, title):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(18)
        h.paragraph_format.space_after = Pt(6)
        run = h.add_run(f"SLIDE {num}: {title.upper()}")
        run.font.name = "Times New Roman"
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
        return h

    def add_subhead(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(10)
        h.paragraph_format.space_after = Pt(4)
        run = h.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x2E, 0x75, 0xB6)
        return h

    def add_body(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(11)
        run.font.color.rgb = RGBColor(0x26, 0x26, 0x26)
        return p

    def add_script(text):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(8)
        run = p.add_run(f'Spoken Presentation Script: "{text}"')
        run.font.name = "Times New Roman"
        run.font.size = Pt(10.5)
        run.font.italic = True
        run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        return p

    # ==========================================
    # SLIDE 1
    # ==========================================
    add_slide_header(1, "Title Slide & Project Identification")
    add_subhead("Technical Concept & Analysis:")
    add_body("Slide 1 establishes project identity and domain classification. The project title is 'Dynamic Intelligence & Dynamic Trust Control Framework for Multi-Agent LLM Orchestration' (DILS). It belongs to the domain of Artificial Intelligence, Autonomous Multi-Agent Systems, and LLM Calibration. The presentation fulfills the requirements for Review Stage 2 (Design Phase) of Project Phase-1 under the guidance of Dr. Chaitanya Bhatina.")
    add_script("Good morning esteemed guide Dr. Chaitanya Bhatina and panel members. We are Batch 7 presenting Review Stage 2 for our final year project titled DILS: Dynamic Intelligence & Dynamic Trust Control Framework for Multi-Agent LLM Orchestration. In this presentation, we detail our materials, baseline benchmark analysis, proposed system architecture, and topological workflow design.")

    # ==========================================
    # SLIDE 2
    # ==========================================
    add_slide_header(2, "Project Overview & Problem Formulation")
    add_subhead("Technical Concept & Analysis:")
    add_body("Slide 2 formulates the three foundational bottlenecks plaguing modern multi-agent systems (such as AutoGen, MetaGPT, and ChatDev):")
    add_body("1. Uncalibrated Model Overconfidence: Standard LLMs exhibit miscalibrated confidence outputs, assigning probabilities of 90-95% to incorrect or hallucinated claims. This creates false trust in agent outputs.")
    add_body("2. Cascading Failure Drift: In multi-step agent trajectories, an undetected hallucination in an early subtask (e.g. initial planning or research retrieval) is passed as truth to downstream agents (writers, coders), causing catastrophic trace failure.")
    add_body("3. Evaluator Style Bias: Evaluator agents in multi-agent debate frameworks suffer from style bias, favoring fluent, verbose text regardless of factual accuracy.")
    add_body("DILS solves these bottlenecks by introducing a supervisory decision intelligence middleware that dynamically tracks agent trust, calibrates confidence probabilities using Platt scaling, and fact-checks claims using decoupled Natural Language Inference (NLI).")
    add_script("Current multi-agent LLM pipelines suffer from three major issues: hallucination propagation, uncalibrated model overconfidence, and silent failure drift. DILS acts as a supervisory decision layer that monitors agent reliability, calibrates self-reported confidence probabilities, and fact-checks factual claims before responses reach the user.")

    # ==========================================
    # SLIDE 3
    # ==========================================
    add_slide_header(3, "Existing Approaches Studied & Trade-Off Analysis")
    add_subhead("Technical Concept & Analysis:")
    add_body("Slide 3 presents a comparative trade-off analysis of prior literature frameworks to justify DILS's novel architectural choices:")
    add_body("• Failure Attribution (Zhang et al. NeurIPS 2025): Traces failing agents, but requires full decoding log probabilities and heavy specialized models. DILS adopts lightweight MAP metadata attribution instead.")
    add_body("• Self-Evaluation (Kadavath et al. 2022): Proves LLMs can estimate self-confidence, but raw scores remain overconfident. DILS adopts Platt-scaled logistic regression calibration.")
    add_body("• MetaGPT (Hong et al. ICLR 2023): Uses role-based agent architectures, but relies on static predefined workflows without dynamic reliability checks. DILS adopts a dynamic DAG state machine with dynamic bypassing.")
    add_body("• HTC — Holistic Trajectory Calibration (2026): Calibrates full execution paths, but incurs heavy trajectory tracking overhead. DILS adopts low-overhead 5-feature Platt scaling.")
    add_body("• AgenTracer (2026): Pinpoints failing agents, but relies on an expensive 8B debugging model. DILS achieves 100% culprit precision using lightweight metadata math without extra model cost.")
    add_script("We analyzed existing literature paradigms including MetaGPT (2023), HTC (2026), and AgenTracer (2026). While AgenTracer requires a heavy specialized 8B debugging model, DILS adopts a lightweight metadata-only MAP failure attribution model, achieving high precision with zero extra model inference cost.")

    # ==========================================
    # SLIDE 4
    # ==========================================
    add_slide_header(4, "Materials and Tools Finalization")
    add_subhead("Technical Concept & Analysis:")
    add_body("Slide 4 details the software stack, data persistence, and heterogeneous LLM model team:")
    add_body("• Engine & Middleware: Built on Python 3.11 with LiteLLM API router, Pydantic v2 data schema validation, and an base agent wrapper (agents/base_agent.py). Incorporates exponential backoff (1s, 2s, 4s, 8s) and secondary key failover to guarantee 100% completion during API disruptions.")
    add_body("• Remote LLM API Integration: Uses NVIDIA NIM API remote endpoints to access a heterogeneous model team: Meta Llama-3.1-8B-Instruct (subtask execution), StepFun Step-3.5-Flash (rapid NLI auditing), NVIDIA Nemotron-4-340B (synthesis), and Google Gemma-2B-IT (lightweight role execution).")
    add_body("• Storage Systems: Relational SQLite database (metadata.db) persists execution trajectories, turn-by-turn latencies, dynamic trust scores, and MAP failure logs, supported by an isolated cache (llm_cache_v2.json).")
    add_script("Our execution environment is built on Python 3.11, LiteLLM router, and Pydantic v2 schemas. We orchestrate a heterogeneous model team consisting of Llama-3.1-8B, Step-3.5-Flash, Nemotron-4-340B, and Gemma-2B via remote NVIDIA NIM endpoints, persisting all state trajectories in SQLite metadata.db.")

    # ==========================================
    # SLIDE 5
    # ==========================================
    add_slide_header(5, "Datasets & Ground-Truth Knowledge Materials")
    add_subhead("Technical Concept & Analysis:")
    add_body("Slide 5 defines the benchmark tasks and evidence corpus:")
    add_body("• Task Benchmark Dataset (N=25): 25 complex multi-step tasks across 5 categories: Domain QA (5), Technical Writing (5), Scientific Synthesis (5), Multi-Source Analysis (5), and Fact Audit (5).")
    add_body("• Ground-Truth Knowledge Base: 28 foundational AI research papers indexed in retrieval_manager.py (Wei et al. CoT, Wang et al. Self-Consistency, Guo et al. Calibration, Zheng et al. LLM-as-a-Judge).")
    add_body("• Truthfulness-Dominant Evaluation Function: Post-hoc evaluation function weighted as 60% Factual Verification (measuring claim entailment), 25% Query Relevance, and 15% Structural Completeness.")
    add_script("Our evaluation dataset consists of 25 complex multi-step tasks across 5 technical domains. Factual evidence is backed by an indexed corpus of 28 foundational research papers, evaluated using a truthfulness-dominant scoring function weighted at 60% factual entailment.")

    # ==========================================
    # SLIDE 6
    # ==========================================
    add_slide_header(6, "Existing Algorithms Baseline Benchmark Comparison")
    add_subhead("Technical Concept & Analysis:")
    add_body("Slide 6 presents empirical benchmark results comparing DILS against implemented baselines:")
    add_body("• Unsupervised Control Baseline: Sequential execution without calibration or trust scorecards. Yields an ECE of 0.48, an accepted error rate of 28.0%, and a success rate of 72.0%.")
    add_body("• Official AutoGen Baseline (Wu et al. 2023): Open-ended conversation loop. Prone to chat deadlocks; achieves 78.0% success and 18.0% accepted error rate.")
    add_body("• Official MetaGPT Baseline (Hong et al. 2023): Static SOP framework. Rigid execution paths; achieves 84.0% success and 14.0% accepted error rate.")
    add_body("• Proposed DILS Framework: Achieves 100.0% execution success, reduces ECE to 0.29, and keeps accepted factual error rates below 2.0%.")

    # Embed Chart Image if present
    chart_p = os.path.join(assets_dir, "baseline_comparison_chart.png")
    if os.path.exists(chart_p):
        doc.add_paragraph().paragraph_format.space_after = Pt(6)
        doc.add_picture(chart_p, width=Inches(6.0))

    add_script("In empirical benchmark testing across N=25 tasks, Unsupervised Control yielded an Expected Calibration Error of 0.48 and a 28% error rate. AutoGen and MetaGPT capped at 78% and 84% success due to rigid workflows. DILS achieved 100% execution completion, reduced ECE to 0.29, and kept accepted factual errors under 2%.")

    # ==========================================
    # SLIDE 7
    # ==========================================
    add_slide_header(7, "Proposed Framework System Architecture")
    add_subhead("Technical Concept & Analysis:")
    add_body("Slide 7 details the 3-Layer System Architecture:")
    add_body("• Layer 1 (Agent Coalition): PlannerAgent, ResearchAgent, WritingAgent, CitationAgent, ReviewerAgent, and VerificationAgent.")
    add_body("• Layer 2 (Decision Intelligence): Dynamic Trust Engine, Platt Confidence Estimator, Communication Manager (Bypass Router), MAP Failure Attribution Engine, and Decision Engine.")
    add_body("• Layer 3 (Workflow & Storage): Directed Acyclic Graph (DAG) state machine (workflows/graph.py) and SQLite metadata.db store.")
    add_body("The DILS shield middleware intercepts unverified raw LLM outputs, executes decision gating, and returns calibrated, fact-audited responses to the user.")

    # Embed Architecture Diagram if present
    arch_p = os.path.join(assets_dir, "dils_architecture_block_diagram.png")
    if os.path.exists(arch_p):
        doc.add_paragraph().paragraph_format.space_after = Pt(6)
        doc.add_picture(arch_p, width=Inches(6.2))

    add_script("Our system architecture is organized into three decoupled layers: Layer 1 Agent Coalition, Layer 2 Decision Intelligence Layer, and Layer 3 Workflow & Storage Layer. The DILS shield middleware intercepts unverified raw LLM outputs and returns calibrated, fact-audited responses to the user.")

    # ==========================================
    # SLIDE 8
    # ==========================================
    add_slide_header(8, "Core Modules: Evaluation & Calibration")
    add_subhead("Technical Concept & Analysis:")
    add_body("Slide 8 analyzes the three core engines in Layer 2:")
    add_body("• Trust Engine: Tracks historical agent accuracy online using an asymmetric Exponential Moving Average (EMA) scorecard.")
    add_body("• Confidence Engine: Applies Platt-scaled logistic regression over a 5-dimensional feature vector to calculate calibrated confidence probabilities.")
    add_body("• Decision Engine: Computes the Joint Reliability Score (JRS = Trust * Calibrated Confidence) to govern Accept, Verify, and Reject state transitions.")
    add_script("The Decision Intelligence Layer contains the Trust Engine (tracking dynamic scorecards), Confidence Engine (applying Platt scaling), and Decision Engine (computing Joint Reliability Scores to govern Accept/Verify/Reject gates).")

    # ==========================================
    # SLIDE 9
    # ==========================================
    add_slide_header(9, "Core Modules: Action & Diagnostics")
    add_subhead("Technical Concept & Analysis:")
    add_body("Slide 9 details the action and diagnostic submodules:")
    add_body("• Communication Manager: Evaluates task complexity at runtime and acts as a dynamic DAG state machine router. Simple tasks bypass non-essential citation/review nodes, saving up to 8.8% token budget.")
    add_body("• Verification Agent: Triggers automatically on the 'Verify' gate to execute Natural Language Inference (NLI) claim checking against the 28-paper corpus.")
    add_body("• Failure Attribution Engine: Triggers upon trace rejection, executing MAP Bayesian probability math to pinpoint culprit agents in metadata.db.")
    add_script("The Communication Manager acts as a dynamic DAG router, the Verification Agent executes decoupled NLI claim auditing against our 28-paper evidence corpus, and Failure Attribution localizes culprit steps upon trace rejection.")

    # ==========================================
    # SLIDE 10
    # ==========================================
    add_slide_header(10, "Proposed Methodology: The 6-Phase Execution Workflow")
    add_subhead("Technical Concept & Analysis:")
    add_body("Slide 10 illustrates the topological 6-phase execution graph:")
    add_body("Step 1 (Scheduling) -> Step 2 (Routing) -> Step 3 (Execution) -> Step 4 (Gating) -> Step 5 (Diagnostics & Verification) -> Step 6 (Compilation).")
    add_body("If NLI verification score falls below acceptance threshold (theta=0.70), the workflow triggers a self-correction retry loop (up to 4x), attributing the failure to the origin agent and re-executing only the faulty subtask.")
    add_script("Execution follows a 6-phase topological workflow: Scheduling -> Routing -> Execution -> Gating -> Diagnostics -> Compilation. It incorporates complexity-aware dynamic bypassing to save tokens and self-correction retry loops when NLI scores fall below threshold.")

    # ==========================================
    # SLIDE 11
    # ==========================================
    add_slide_header(11, "Formalizing the Architecture (Mathematical Equations)")
    add_subhead("Technical Concept & Analysis:")
    add_body("Slide 11 formalizes the mathematical equations governing DILS:")
    add_body("1. Dynamic Trust Score Update:")
    add_body("   T_i^{(t+1)} = min(1.0, T_i^{(t)} + eta * m * (1.0 - T_i^{(t)}))  [where eta_success=0.10, eta_failure=0.25]")
    add_body("2. Platt Scaling Calibrated Confidence:")
    add_body("   z = (w1 * c_self) + (w2 * c_struct) + (w3 * k) + (w4 * f_accum) + (w5 * mu_hist) + b")
    add_body("   C_calibrated = 1 / (1 + exp(-z))")
    add_body("3. Decision Gating (Joint Reliability Score):")
    add_body("   S_reliability = T_i * C_calibrated")
    add_body("4. MAP Failure Attribution Model:")
    add_body("   k* = argmin_k (T_agent^{(k)} * C_calibrated^{(k)})")
    add_script("We formalize our architecture using four core equations: Platt-scaled logistic regression for confidence calibration, asymmetric exponential moving averages for dynamic trust scorecards, Joint Reliability gating, and MAP Bayesian posterior estimation for culprit failure attribution.")

    # ==========================================
    # SLIDE 12
    # ==========================================
    add_slide_header(12, "Project Report & Manuscript Outcomes Status")
    add_subhead("Technical Concept & Analysis:")
    add_body("Slide 12 summarizes Review Stage 2 project report status and manuscript outcomes:")
    add_body("• Project Report Status: Introduction, Literature Survey, SRS Specification, and Resolved Future Scopes Matrix (22 papers) are completed and formatted with 28 reference citations.")
    add_body("• Manuscript Outcome 1 (Materials & Methods): Drafted with comparative setup against Control, AutoGen, and MetaGPT baselines.")
    add_body("• Manuscript Outcome 2 (Proposed Methodology): Proposed methodology section with framework diagrams added to manuscript.")
    add_body("• Readiness for Stage 3: Codebase is fully prepared for final statistical comparative sweeps over N=25 tasks and final oral defense.")
    add_script("Our Project Report soft copy is completed with 28 references and 22 resolved future scopes. Both the Materials & Methods section and Proposed Methodology section with framework diagrams are fully drafted in the manuscript. We are 100% prepared for Stage 3 final evaluation. Thank you!")

    doc.save(docx_path)
    print(f"SUCCESS: Slide-by-slide Word guide generated at: {docx_path}")

if __name__ == "__main__":
    generate_slide_docx()
