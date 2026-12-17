import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# File paths
output_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project\DILS_PPT_Presentations"
assets_dir = os.path.join(output_dir, "assets")
os.makedirs(output_dir, exist_ok=True)
docx_path = os.path.join(output_dir, "DILS_Full_Project_Presentation_Guide.docx")

def generate_doc():
    doc = Document()
    
    # 1-inch margins
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Document Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(12)
    p_title.paragraph_format.space_after = Pt(4)
    run_t = p_title.add_run("DYNAMIC INTELLIGENCE & DYNAMIC TRUST CONTROL FRAMEWORK (DILS)")
    run_t.font.name = "Times New Roman"
    run_t.font.size = Pt(18)
    run_t.font.bold = True
    run_t.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(18)
    run_s = p_sub.add_run("End-to-End Presentation Guide, Technical Explanation & Defense Script for Guide & Panel\nSubmitted under the guidance of Dr. Chaitanya Bhatina | Batch 7")
    run_s.font.name = "Times New Roman"
    run_s.font.size = Pt(12)
    run_s.font.italic = True
    run_s.font.color.rgb = RGBColor(0x59, 0x59, 0x59)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    def add_h1(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(16)
        h.paragraph_format.space_after = Pt(6)
        run = h.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
        return h

    def add_h2(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(12)
        h.paragraph_format.space_after = Pt(4)
        run = h.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(12.5)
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

    def add_quote(text):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(f'"{text}"')
        run.font.name = "Times New Roman"
        run.font.size = Pt(10.5)
        run.font.italic = True
        run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        return p

    # CHAPTER 1: OVERVIEW & MOTIVATION
    add_h1("1. Project Overview & Motivation")
    add_body("Multi-Agent Large Language Model (LLM) frameworks—such as AutoGen, MetaGPT, and ChatDev—enable autonomous agents to collaborate on complex multi-step tasks. However, operating these systems in mission-critical environments reveals three core vulnerabilities:")
    add_body("1. Uncalibrated Model Overconfidence: LLMs self-report high confidence (90-95%) even when generating hallucinated or incorrect outputs. This prevents early error detection.")
    add_body("2. Cascading Failure Drift: In multi-turn agent execution, an uncorrected reasoning error in an early task poisons all subsequent downstream agent turns, leading to catastrophic trace failure.")
    add_body("3. Evaluator Style Bias: Evaluator agents favor text that is fluent, verbose, and visually well-formatted, even if the underlying factual claims are completely false.")
    add_body("To address these challenges, the DILS framework introduces a decoupled, mathematical Decision Intelligence Layer. DILS acts as a supervisory middleware between the user and raw LLM APIs, providing online confidence calibration, dynamic trust scorecards, MAP failure attribution, and decoupled NLI factual auditing.")

    # CHAPTER 2: LITERATURE SURVEY & BASELINE TRADE-OFFS
    add_h1("2. Literature Survey & Existing Approaches Trade-Off Analysis")
    add_body("Our literature survey analyzed 28 seminal research papers across multi-agent systems, model calibration, and automated evaluation (Wei et al. NeurIPS 2022, Wang et al. ICLR 2023, Guo et al. ICML 2017, Zheng et al. NeurIPS 2023, Hong et al. ICLR 2023, Wu et al. COLM 2023).")
    add_body("A detailed trade-off analysis of existing literature paradigms highlights the necessity of our approach:")
    add_body("• Failure Attribution (Zhang et al. NeurIPS 2025): Enables tracing culprit agents, but requires heavy log decoding and specialized debugging models. DILS adopts lightweight MAP metadata attribution instead.")
    add_body("• Self-Evaluation (Kadavath et al. 2022): Proves models can self-assess, but raw self-evaluations are overconfident. DILS adopts Platt-scaled logistic calibration.")
    add_body("• MetaGPT (Hong et al. ICLR 2023): Demonstrates role-based execution, but relies on static SOPs without dynamic reliability checks. DILS introduces dynamic complexity bypassing and trust updates.")
    add_body("• HTC — Holistic Trajectory Calibration (2026): Calibrates full trajectories, but incurs high tracking overhead. DILS adopts low-overhead 5-feature Platt scaling.")

    # CHAPTER 3: MATERIALS, TOOLS & INFRASTRUCTURE
    add_h1("3. Finalized Materials, Tools, and Software Architecture")
    add_body("The DILS framework is built using a modern asynchronous Python 3.11 runtime environment. Key components include:")
    add_body("• LiteLLM & OpenAI SDK: Provides unified multi-provider routing with automatic exponential backoff (1s, 2s, 4s, 8s) and secondary key failovers, achieving 100% completion during API outages.")
    add_body("• Heterogeneous Model Team: Combines Meta Llama-3.1-8B-Instruct (subtask execution), StepFun Step-3.5-Flash (rapid NLI auditing), NVIDIA Nemotron-4-340B (synthesis), and Google Gemma-2B-IT (lightweight role execution) via remote NVIDIA NIM API endpoints.")
    add_body("• Data Persistence: Uses an SQLite database (metadata.db) to persist trajectories, dynamic trust scores, and MAP attribution records, paired with an isolated LLM cache (llm_cache_v2.json).")

    # CHAPTER 4: DATASETS & BENCHMARK METHODOLOGY
    add_h1("4. Datasets Identified & Ground-Truth Verification Setup")
    add_body("To benchmark performance rigorously, we constructed a task dataset of N=25 complex multi-step tasks divided into 5 operational domains:")
    add_body("1. Domain QA (5 Tasks): Technical queries requiring specialized domain knowledge.")
    add_body("2. Technical Writing (5 Tasks): Multi-section report generation under formatting constraints.")
    add_body("3. Scientific Synthesis (5 Tasks): Multi-paper literature survey and comparative synthesis.")
    add_body("4. Multi-Source Analysis (5 Tasks): Factual evidence aggregation across multiple sources.")
    add_body("5. Fact Audit (5 Tasks): High-hallucination risk prompts designed to test NLI verification gates.")
    add_body("Ground-truth verification is backed by an indexed corpus of 28 foundational AI research papers. Outputs are evaluated using a post-hoc truthfulness-dominant function: 60% Factual Verification, 25% Query Relevance, and 15% Structural Completeness.")

    # CHAPTER 5: EXPERIMENTAL BASELINE RESULTS
    add_h1("5. Experimental Baseline Results & Benchmark Analysis")
    add_body("We benchmarked DILS against three representative baseline implementations:")
    add_body("• Unsupervised Control Baseline: Sequential execution without calibration or trust control. Achieves 72.0% success, ECE of 0.48, and 28.0% accepted error rate.")
    add_body("• Official AutoGen Baseline (2023): Open-ended chat loop. Prone to conversational deadlocks; achieves 78.0% success and 18.0% accepted error rate.")
    add_body("• Official MetaGPT Baseline (2023): Static SOP framework. Rigid execution paths; achieves 84.0% success and 14.0% accepted error rate.")
    add_body("• Proposed DILS Framework: Achieves 100.0% execution success, reduces ECE to 0.29, and maintains accepted error rates below 2.0%.")

    # Embed Baseline Chart if present
    chart_p = os.path.join(assets_dir, "baseline_comparison_chart.png")
    if os.path.exists(chart_p):
        doc.add_paragraph().paragraph_format.space_after = Pt(6)
        doc.add_picture(chart_p, width=Inches(6.0))

    # CHAPTER 6: PROPOSED SYSTEM ARCHITECTURE
    add_h1("6. Proposed DILS System Architecture")
    add_body("DILS is organized into three decoupled operational layers:")
    add_body("• Layer 1 (Agent Coalition): PlannerAgent, ResearchAgent, WritingAgent, CitationAgent, ReviewerAgent, and VerificationAgent.")
    add_body("• Layer 2 (Decision Intelligence): Dynamic Trust Engine, Platt Confidence Estimator, Communication Manager (Bypass Router), MAP Failure Attribution Engine, and Decision Engine.")
    add_body("• Layer 3 (Workflow & Storage): Directed Acyclic Graph (DAG) state machine (workflows/graph.py) and SQLite metadata.db store.")

    # Embed Architecture Diagram if present
    arch_p = os.path.join(assets_dir, "dils_architecture_block_diagram.png")
    if os.path.exists(arch_p):
        doc.add_paragraph().paragraph_format.space_after = Pt(6)
        doc.add_picture(arch_p, width=Inches(6.2))

    # CHAPTER 7: WORKFLOW & TOPOLOGICAL DESIGN
    add_h1("7. Topological Workflow & 6-Phase Execution Engine")
    add_body("Execution follows a 6-phase topological graph: Step 1 (Scheduling) -> Step 2 (Routing) -> Step 3 (Execution) -> Step 4 (Gating) -> Step 5 (Diagnostics & Verification) -> Step 6 (Compilation).")
    add_body("Key workflow features include complexity-aware dynamic bypassing (saving 8.8% token budget on simple queries) and self-correction retry loops (triggered when NLI verification score < 0.70).")

    # CHAPTER 8: ALGORITHMIC FORMULATIONS
    add_h1("8. Core Decision & Calibration Algorithmic Formulations")
    add_h2("8.1 Platt-Scaled Confidence Calibration")
    add_body("Computes calibrated probability P_calibrated = 1 / (1 + exp(-z)), where z = w1*c_self + w2*c_struct + w3*k + w4*f_accum + w5*mu_hist + b.")
    add_h2("8.2 Dynamic Agent Trust Scorecard")
    add_body("Updates agent trust scores online via exponential moving average: T_new = (1 - eta)*T_prev + eta*R_step, with eta_success = 0.10 and eta_failure = 0.25.")
    add_h2("8.3 Maximum A Posteriori (MAP) Failure Attribution")
    add_body("Localizes origin culprit steps using posterior probability P(Agent_i | Error) = [P(Error | Agent_i) * P(Agent_i)] / Z.")

    # CHAPTER 9: MANUSCRIPT & REPORT DELIVERABLES STATUS
    add_h1("9. Project Report & Manuscript Outcomes Status")
    add_body("• Project Report Status: Introduction, SRS, and Literature Survey completed with 28 reference citations and 22 resolved future scopes mapped.")
    add_body("• Manuscript Outcome 1 (Materials & Methods): Drafted with comparative setup against Control, AutoGen, and MetaGPT baselines.")
    add_body("• Manuscript Outcome 2 (Proposed Methodology): Drafted with system architecture block diagrams, workflow state graphs, and mathematical formulations.")

    # CHAPTER 10: SLIDE-BY-SLIDE PRESENTATION DEFENSE SCRIPT
    add_h1("10. Slide-by-Slide Defense Script for Guide & Panel")
    add_body("Use these exact spoken scripts when presenting your slides to Dr. Chaitanya Bhatina and the evaluation panel:")

    add_h2("Slide 1: Title & Introduction")
    add_quote("Good morning esteemed guide Dr. Chaitanya Bhatina and panel members. We are Batch 7 presenting Review Stage 2 for DILS: Dynamic Intelligence & Dynamic Trust Control Framework for Multi-Agent LLM Orchestration.")

    add_h2("Slide 2: Project Overview & Objectives")
    add_quote("Current multi-agent LLM systems suffer from uncalibrated model overconfidence, cascading failure drift, and style bias during self-evaluation. DILS acts as a supervisory middleware layer that calibrates confidence, tracks dynamic agent trust, and gates responses before they reach the user.")

    add_h2("Slide 3: Existing Approaches Trade-Off Analysis")
    add_quote("We studied existing literature frameworks including MetaGPT (2023), HTC (2026), and AgenTracer (2026). While AgenTracer requires a heavy specialized 8B debugging model, DILS adopts a lightweight metadata-only MAP failure attribution model, achieving high precision with zero extra model inference cost.")

    add_h2("Slide 4: Materials and Tools")
    add_quote("Our execution environment is built on Python 3.11, LiteLLM router, and Pydantic v2 schemas. We orchestrate a heterogeneous model team consisting of Llama-3.1-8B, Step-3.5-Flash, Nemotron-4-340B, and Gemma-2B via remote NVIDIA NIM endpoints, persisting all trajectories in SQLite metadata.db.")

    add_h2("Slide 5: Proposed Framework Architecture")
    add_quote("Our system architecture is organized into three decoupled layers: Layer 1 Agent Coalition, Layer 2 Decision Intelligence Layer, and Layer 3 Workflow & Storage Layer. The DILS shield middleware intercepts unverified LLM outputs and returns calibrated, fact-audited responses.")

    add_h2("Slide 6: Core Modules: Evaluation & Calibration")
    add_quote("The Decision Intelligence Layer contains the Trust Engine (tracking dynamic scorecards), Confidence Engine (applying Platt scaling), and Decision Engine (computing Joint Reliability Scores to govern Accept/Verify/Reject gates).")

    add_h2("Slide 7: Core Modules: Action & Diagnostics")
    add_quote("The Communication Manager acts as a dynamic DAG router, the Verification Agent executes decoupled NLI claim auditing against our 28-paper evidence corpus, and Failure Attribution localizes culprit steps upon trace rejection.")

    add_h2("Slide 8: 6-Phase Execution Workflow")
    add_quote("Execution follows a 6-phase topological workflow: Scheduling -> Routing -> Execution -> Gating -> Diagnostics -> Compilation. It incorporates complexity-aware dynamic bypassing to save tokens and self-correction retry loops when NLI scores fall below threshold.")

    add_h2("Slide 9: Mathematical Architecture Formalization")
    add_quote("We formalize our architecture using three core equations: Platt-scaled logistic regression for confidence calibration, asymmetric exponential moving averages for dynamic trust scorecards, and MAP Bayesian posterior estimation for culprit failure attribution.")

    doc.save(docx_path)
    print(f"SUCCESS: Presentation Guide Word Doc generated at: {docx_path}")

if __name__ == "__main__":
    generate_doc()
