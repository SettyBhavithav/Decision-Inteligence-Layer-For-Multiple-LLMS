% Master source of the DILS journal paper.
% build_paper.py turns this file into latex/main.tex and build/doc_model.json (for the Word file).
% Syntax: [@key] cites, [fig:x]/[tab:x]/[sec:x]/[eq:x] cross-refs, $latex|word$ inline math,
% $$ ... $$ display math with "latex:" and "word:" lines, ::table-auto <name> pulls a table
% from analysis/output/results.json, ::table ... ::end is a hand-written table.

@title DILS: A Decision Intelligence Layer for Supervising Multi-Agent LLM Pipelines through Trust-Gated Verification and Critique-Guided Recovery
@authors Setty Bhavithav*, Kudupudi Sriharshini*, Mamillapalli Srujana*, Pole Umesh Reddy* and Chaitanya Bathina
@affil Department of Computer Science, School of Computing, Amrita Vishwa Vidyapeetham, Amaravati, India
@authorblocks [{"name": "Setty Bhavithav", "mark": "*", "role": "B.Tech. Student", "email": "av.sc.u4aie23137@av.students.amrita.edu"}, {"name": "Kudupudi Sriharshini", "mark": "*", "role": "B.Tech. Student", "email": "av.sc.u4aie23121@av.students.amrita.edu"}, {"name": "Mamillapalli Srujana", "mark": "*", "role": "B.Tech. Student", "email": "av.sc.u4aie23140@av.students.amrita.edu"}, {"name": "Pole Umesh Reddy", "mark": "*", "role": "B.Tech. Student", "email": "av.sc.u4aie23133@av.students.amrita.edu"}, {"name": "Dr. Chaitanya Bathina", "mark": "", "role": "Faculty Advisor", "email": "b_chaitanya@av.amrita.edu"}]
@authornote * These authors contributed equally to this work.
@keywords Multi-agent systems, large language models, verification, trust modelling, confidence estimation, self-correction, failure recovery

@abstract
Pipelines in which several large language model (LLM) agents pass work to one another are now common, and many of them accept whatever the last agent produces. When one agent makes a mistake, the error can travel to the final answer without anyone checking it. This paper presents DILS, a Decision Intelligence Layer that sits between the agents of such a pipeline and the user. DILS keeps a running trust score for each agent role, attaches a confidence score to every candidate answer, and uses both to decide whether the answer is released directly or sent to a verification agent. When the verifier rejects an answer, DILS returns the verifier's critique to the worker for a guided retry and re-checks the result. The complete framework adds task planning and scheduling across specialist agents, asymmetric trust updates, online confidence calibration, thresholds that tighten with task complexity, skipping of low-value review steps and LLM-based attribution of failures to the responsible agent. We describe the design, give its update and gating rules exactly as implemented, and report an initial evaluation on public benchmarks: GSM8K, HotpotQA, HumanEval and MMLU, with 20 sampled tasks each, run through three model configurations on a hosted inference API. Over 220 paired task runs, DILS answered 154 correctly against 139 for a two-agent worker-and-reviewer baseline (70.0% versus 63.2%). The gains came on GSM8K, HotpotQA and HumanEval; MMLU was unchanged. No single benchmark-configuration cell reached statistical significance, the samples are small, and the prototype's confidence score proved poorly calibrated (expected calibration error 0.212). The benchmark runs exercised a compact prototype of the framework's central loop, and the evaluation is preliminary. We also report a lesson from earlier development runs, in which a silent fallback response and a completion-based success criterion produced perfect but meaningless scores, and we report all of these limits in full.
@endabstract

# Introduction {#sec:intro}

Large language models are increasingly deployed as teams. One agent plans, another retrieves, a third writes code, and a fourth reviews the result. Frameworks such as AutoGen [@wu2023autogen], MetaGPT [@hong2024metagpt] and CAMEL [@li2023camel] make it easy to compose these teams, and surveys of LLM-based agents describe a rapidly growing design space [@wang2024agentsurvey; guo2024masurvey]. Splitting work across agents can help, as multi-agent debate studies have shown on reasoning and factuality tasks [@du2024debate; liang2024divergent].

Composition also makes errors harder to catch. An incorrect intermediate result can be accepted by the next agent, reworded and passed on until it reaches the user looking like a confident final answer. A recent analysis of multi-agent LLM systems catalogued how often such systems fail and traced many failures to weak verification and poor coordination between agents [@cemri2025fail]. Related work on automated failure attribution asks which agent caused a failure and at which step [@zhang2025whichagent]. Many pipelines have no component whose job is to decide, answer by answer, whether an output should be trusted.

Single-model self-correction offers only a partial remedy. Self-Refine [@madaan2023selfrefine] and Reflexion [@shinn2023reflexion] show that feedback loops can improve outputs, but Huang et al. found that models often fail to correct their own reasoning without an external signal [@huang2024cannot], and a critical survey by Kamoi et al. concludes that self-correction works best when reliable feedback is available, for instance from tools or execution [@kamoi2024selfcorrection]. Methods that bring in such signals, including CRITIC [@gou2024critic] and Self-Debug [@chen2024selfdebug], support that view.

This paper proposes the Decision Intelligence Layer (DILS), a supervision layer for multi-agent LLM pipelines. DILS leaves the agents and the orchestration framework as they are. It wraps the point where an agent's output would otherwise be accepted and applies four mechanisms there: a trust state per agent role, a confidence score per answer, a decision gate that combines the two, and a verification-and-recovery path that is entered when the gate is not satisfied. Around this core, the complete framework plans a query into dependent subtasks, skips review steps when the responsible role has earned enough trust, and uses an LLM auditor to decide which agent caused a rejected answer so that only that agent's trust is cut. The verifier can be an LLM judge or, for code, a deterministic check that runs the examples given in the task statement.

The contributions of this paper are as follows.

- We present the architecture of DILS as a model-agnostic decision layer with five modules (trust engine, confidence estimator, decision engine, communication manager and failure-attribution engine) placed around planner, specialist and verification agents, and we give its update, calibration, gating, routing and retry rules as implemented ([sec:framework]).
- We specify the compact prototype used for evaluation precisely enough to be reimplemented and state exactly how it differs from the complete framework ([sec:method]).
- We provide an evaluation harness that runs paired baseline and DILS conditions on the same task instances from four public benchmarks ([sec:setup]).
- We report an initial evaluation over three model configurations and 220 paired task runs, recomputed from the per-task logs, including where the gains come from, how often the verifier was right to reject an answer, and how well the confidence score tracks correctness ([sec:results]).
- We document the limits of this evidence in detail, including a data-quality exclusion, protocol differences between benchmarks, a confidence score that is not yet calibrated and an account of how earlier development runs overstated performance, so that later work can build on an accurate picture ([sec:audit], [sec:limits]).

# Related Work {#sec:related}

## Multi-agent LLM systems

Multi-agent LLM frameworks assign roles to model instances and let them exchange messages. AutoGen provides programmable conversations between agents [@wu2023autogen]; MetaGPT encodes standard operating procedures for software teams [@hong2024metagpt]; CAMEL studies role-playing between communicating agents [@li2023camel]. Debate-style systems let several agents argue toward an answer, which has improved factual accuracy and arithmetic reasoning in reported experiments [@du2024debate; liang2024divergent]. Surveys map these designs and list reliability and evaluation among the open problems [@wang2024agentsurvey; guo2024masurvey]. The baseline used in this paper, a worker followed by a peer reviewer, is a minimal member of this family. DILS is designed as an add-on to such pipelines, and any of these frameworks could host it.

## Self-correction, critique and verification

Prompting strategies such as chain-of-thought [@wei2022cot] and self-consistency [@wang2023selfconsistency] improve reasoning without any explicit checker. Iterative refinement methods add one: Self-Refine uses the model's own feedback [@madaan2023selfrefine], and Reflexion stores verbal feedback across attempts [@shinn2023reflexion]. Evidence on when such loops help is mixed. Without an outside signal, models frequently fail to repair reasoning errors and can make correct answers worse [@huang2024cannot], and the survey by Kamoi et al. finds that the most dependable gains come from external feedback [@kamoi2024selfcorrection]. Tool-grounded critique [@gou2024critic], execution feedback for code [@chen2024selfdebug] and trained verifiers for mathematics [@cobbe2021gsm8k; lightman2024verify] are examples of that external signal. LLMs are also widely used as judges of other models' outputs, with known biases [@zheng2023judge]. DILS uses a verifier of this kind but invokes it selectively, through a gate, and limits recovery to a single critique-guided retry.

## Confidence estimation and calibration

A gate needs some estimate of how likely an answer is to be right. Calibration of neural classifiers is usually measured with reliability diagrams and the expected calibration error (ECE) [@guo2017calibration; naeini2015ece], together with the Brier score [@brier1950]. Platt scaling fits a logistic map from raw scores to probabilities [@platt1999]. For LLMs, Kadavath et al. showed that models can partly predict whether they know an answer [@kadavath2022know], while verbalised confidence is often overconfident [@xiong2024uncertainty; tian2023justask]. The prototype evaluated here uses a fixed logistic form inspired by Platt scaling, with hand-set parameters and a constant self-reported component. [sec:conf] measures what this costs.

## Trust and failure attribution between agents

Trust and reputation models for interacting agents have a long history; the beta reputation system, for example, updates a trust estimate from counts of positive and negative outcomes [@josang2002beta]. In LLM pipelines, the questions of which agent failed and why are recent topics [@cemri2025fail; zhang2025whichagent], as is the broader problem of hallucinated content passing between components [@ji2023hallucination]. The DILS framework keeps a trust value per agent role with separate reward and penalty rules and asks an LLM auditor to locate the earliest decisive error in a rejected trajectory, so that the penalty falls on the role that introduced it. The evaluated prototype reduces this to a moving average and a label naming the role whose answer was rejected.

# The DILS Framework {#sec:framework}

## Problem setting and design goals

Consider a pipeline in which, for a task $x|x$, a worker agent with role $r|r$ produces a candidate answer $y|y$. In an unsupervised pipeline, $y|y$ (possibly after peer review) is returned to the user. DILS intercepts $y|y$ before release. Its goals are to (i) release answers without extra cost when the evidence supports them, (ii) send doubtful answers to an independent check, (iii) give the worker a chance to fix a rejected answer using specific feedback, and (iv) keep a record of which role's outputs were rejected, so that later decisions can take it into account. DILS is model-agnostic: the planner, workers, verifier and auditor can be any chat-completion models.

## Architecture

[fig:framework] shows the complete framework as implemented in the project repository. A user query arrives with a complexity label (low, medium or high). A planner agent breaks the query into subtasks, assigns each one to a role and records which subtasks depend on which. A scheduler releases a subtask once everything it depends on has been accepted, so independent subtasks can run in any order. Four specialist roles carry out the work: research, writing, citation and review. Each returns an answer, a short account of its reasoning and a self-reported confidence. The Decision Intelligence Layer then processes every answer through five modules: a confidence estimator, a trust engine, a decision engine, a communication manager and a failure-attribution engine. Answers that the decision engine does not accept outright go to a verification agent, which checks claims, evidence and citations. Accepted answers become context for the subtasks that depend on them, and an aggregator assembles the final response. Subtask states, trust changes and attributed failures are written to a SQLite store.

::figure fig_framework.png | fig:framework | Architecture of the complete DILS framework. Blue boxes are agents and decision-layer modules; the orange box is the recovery path taken after a rejection. Arrows show the main data flow for one subtask. | 1.0

## Trust engine

The trust engine keeps a value $T_r \in [0,1]|Tᵣ ∈ [0, 1]$ for each role, starting at 0.80. Its default update treats success and failure asymmetrically. After an accepted answer, trust moves toward 1 by a step that grows with the role's recent record:

$$ {#eq:ftrusts}
latex: T_r \leftarrow T_r + \eta^{+} m_r\,(1 - T_r), \qquad m_r = \min\!\big(3,\; 1 + 0.25\,k_r + 0.5\,h_r\big)
word: Tᵣ ← Tᵣ + η⁺ · mᵣ · (1 − Tᵣ),   with mᵣ = min(3, 1 + 0.25 kᵣ + 0.5 hᵣ)
$$

where $k_r|kᵣ$ is the number of consecutive successes, $h_r|hᵣ$ the role's historical success rate and $\eta^{+} = 0.15|η⁺ = 0.15$. After a rejection, the role blamed by the attribution engine (described below) loses a fraction of its trust, and the fraction grows if the failures repeat:

$$ {#eq:ftrustf}
latex: T_r \leftarrow T_r - \eta^{-} p_r\, T_r, \qquad p_r = \begin{cases} 0.5 & \text{if } j_r = 1 \\ \min(2,\; 0.5 + 0.5\,j_r) & \text{if } j_r > 1 \end{cases}
word: Tᵣ ← Tᵣ − η⁻ · pᵣ · Tᵣ,   pᵣ = 0.5 if jᵣ = 1, else min(2, 0.5 + 0.5 jᵣ)
$$

with $\eta^{-} = 0.25|η⁻ = 0.25$ and $j_r|jᵣ$ the number of consecutive failures. A first failure therefore costs half the nominal penalty, on the view that a single rejection may be transient, while a run of failures costs up to twice as much. Other roles that took part in the same workflow lose 2% of their trust, because a rejected answer may also reflect poor inputs, and roles that were idle drift toward their historical success rate by 5% of the gap. The engine also exposes interchangeable calculators for comparison: a rule-based scheme with fixed increments, a Bayesian beta-mean update in the spirit of the beta reputation system [@josang2002beta], and a moving-average update on a composite of verification score, quality score and squared hallucination risk.

## Confidence estimation and calibration

The confidence estimator combines the agent's self-reported confidence $c|c$ with a structural score $q|q$ computed from the text. The structural score starts at 1 and loses 0.1 for each hedging term found in the answer or reasoning (for example "maybe", "not sure" or "ambiguous"), 0.15 if the reasoning is shorter than 15 characters and 0.5 if the answer is shorter than 10 characters. The calibrated confidence is a logistic function of five features:

$$ {#eq:fconf}
latex: \hat{c} = \sigma\big(\mathbf{w}^{\top}\mathbf{z} + b\big), \qquad \mathbf{z} = \big(c,\; q,\; t,\; f,\; \bar{c}_r\big)
word: ĉ = σ(wᵀz + b),   with z = (c, q, t, f, c̄ᵣ)
$$

where $t|t$ is the step index, $f|f$ the number of failures recorded so far and $\bar{c}_r|c̄ᵣ$ the role's mean past calibrated confidence. Until enough data exist, the weights are fixed at $\mathbf{w} = (0.7, 0.2, -0.05, -0.1, 0.05)|w = (0.7, 0.2, −0.05, −0.1, 0.05)$ with $b = 0.1|b = 0.1$. Every step adds a labelled sample, and once at least five samples containing both outcomes are available the weights are refitted by logistic regression, which is Platt scaling over these features [@platt1999]. In the current orchestrator the label attached to a step in live operation is whether the step was accepted. The calibrator therefore learns to predict the gate's own decisions, and it needs an external correctness signal before its output can be read as a probability of being right.

## Decision engine and communication manager

The decision engine forms a reliability score $R = T_r\,\hat{c}|R = Tᵣ · ĉ$ and compares it with two thresholds:

$$ {#eq:fdec}
latex: \text{decision} = \begin{cases} \textsc{accept} & R \ge \theta_a \\ \textsc{verify} & \theta_v \le R < \theta_a \\ \textsc{reject} & R < \theta_v \end{cases}
word: decision = ACCEPT if R ≥ θₐ;  VERIFY if θᵥ ≤ R < θₐ;  REJECT if R < θᵥ
$$

The defaults are $\theta_a = 0.65|θₐ = 0.65$ and $\theta_v = 0.35|θᵥ = 0.35$. For high-complexity queries both thresholds are multiplied by 1.15 (capped at 0.95 and 0.70), and for low-complexity queries by 0.90 (floored at 0.40 and 0.20), so harder queries need more evidence before an answer is released unchecked. A VERIFY decision sends the answer to the verification agent, whose verdict turns it into ACCEPT or REJECT. The engine also contains a richer policy that discounts the score by a hallucination-risk estimate $\rho|ρ$, as $R(1-\rho)^2|R(1 − ρ)²$, and can return RETRY, REGENERATE or ESCALATE, together with two override rules (force regeneration when $\rho \ge 0.5|ρ ≥ 0.5$, force a retry when evidence coverage is at most 0.2). The orchestrator does not call this policy by default.

The communication manager decides whether a citation or review subtask needs to run at all. If the reliability of the role about to receive the work exceeds a complexity-dependent threshold (0.78, 0.85 or 0.92 for low, medium and high complexity), that subtask is skipped and its dependants proceed. Because this check happens before the agent has answered, the orchestrator evaluates it with $\hat{c} = 1|ĉ = 1$, so in practice it compares role trust alone with the threshold.

## Failure attribution and recovery

When an answer is rejected, the failure-attribution engine decides which role to blame. It passes the trajectory so far (each step's role, task, answer and reasoning) to an LLM auditor at temperature 0.1, which is asked to identify the earliest decisive error and to return the responsible role, the step index and a reason as JSON. Attributing the failure to the role where the error entered, and not simply to the last agent, follows recent work on failure attribution in multi-agent systems [@zhang2025whichagent; cemri2025fail]. If the audit call fails, the engine falls back to blaming the writing role. The blamed role receives the penalty of [eq:ftrustf], and the event is stored.

The rejected subtask is then retried. The retry prompt repeats the task, states the rejection reason, quotes the previous answer and asks for a revision that does not repeat it. Each subtask may be retried twice, with one extra attempt if role trust or calibrated confidence exceeds 0.75 and another if the subtask is marked high complexity, so the budget ranges from two to four. If the budget runs out, the workflow stops and reports that its reliability requirements were not met, instead of returning an unchecked answer.

## Implementation

The framework is written in Python. The agents package contains 83 source files and the decision-layer package 65, organised so that each module has its own data models, store, history, validator and metrics. A FastAPI service exposes endpoints for submitting a query (/api/query), reading trust scores (/api/trust) and running evaluations (/api/evaluate), and a Streamlit dashboard lets a user submit tasks, follow trust trajectories and run batch comparisons. The database keeps four tables: conversations, subtasks, trust history and failures. The repository includes 99 unit-test functions in 19 test files and a Docker Compose configuration with the API, the dashboard and a Redis cache. We did not re-run the test suite for this paper and make no claim about its pass rate.

# The Evaluated Prototype {#sec:method}

The benchmark evaluation in [sec:setup] and [sec:results] did not run the full framework. It used a compact middleware class that implements the framework's central loop (trust, confidence, gate, verification and critique-guided retry) for a single worker answering one benchmark task. Planning, scheduling, the communication manager, the LLM auditor and online calibration are absent, and several rules are simplified. [tab:proto] lists the differences, and the rest of this section specifies the prototype exactly as it ran.

::table tab:proto | Differences between the complete framework and the prototype used in the benchmark evaluation.
Component | Complete framework | Evaluated prototype
---
Task flow | Planner splits the query into dependent subtasks for four specialist roles | One worker answers one benchmark task
Trust update | Adaptive reward and escalating penalty, [eq:ftrusts] and [eq:ftrustf]; peer decay; start 0.80 | Moving average toward 1.0 or 0.40, [eq:trust]; start 0.85
Trust signal | Gate and verifier decision | Benchmark correctness (oracle)
Confidence | Structural score and online logistic calibration, [eq:fconf] | Fixed logistic form with constant self-report, [eq:conf]
Gate | $T_r\hat{c}|Tᵣ · ĉ$ against 0.65 and 0.35, scaled by complexity | $T_r s|Tᵣ · s$ against 0.88, or always-audit
Verifier | LLM verification agent (claims, evidence, citations) | Docstring examples for code, LLM judge otherwise
Attribution | LLM audit of the trajectory | Role whose answer was rejected
Retries | Two to four, then stop | One, then release
Skipping review steps | Yes, by trust threshold | No
::end

## Architecture of the prototype

[fig:arch] shows the prototype. A task reaches a role-specific worker agent. DILS attaches a confidence score to the worker's candidate and reads the current trust value of that role. The decision gate either accepts the answer or routes it to the verification agent. On rejection, the recovery step returns the verifier's reason to the worker, obtains a revised answer and verifies it again. After each task the trust value of the role is updated.

::figure fig_architecture.png | fig:arch | Data flow of the evaluated DILS prototype. Blue boxes are DILS components; the orange box is the recovery path taken only when the verifier rejects a candidate. | 0.98

## Role-level trust

The prototype stores a trust value $T_r \in [0,1]|Tᵣ ∈ [0, 1]$ for every role $r|r$, initialised to 0.85. After a task is resolved, the value moves toward a target that depends on the outcome:

$$ {#eq:trust}
latex: T_r \leftarrow T_r + \alpha\,(\mu - T_r), \qquad \mu = \begin{cases} 1.0 & \text{if the outcome was correct} \\ 0.40 & \text{otherwise} \end{cases}
word: Tᵣ ← Tᵣ + α (μ − Tᵣ),   with μ = 1.0 if the outcome was correct and μ = 0.40 otherwise
$$

with step size $\alpha = 0.15|α = 0.15$. The rule is an exponential moving average, so recent outcomes count more than old ones, and a run of failures pulls trust down toward 0.40 without going below it. In the benchmark runs the outcome signal was the task's correctness as judged by the benchmark scorer. That is an oracle signal, and a deployed system would need a substitute such as unit tests or user feedback. We return to this point in [sec:limits].

## Confidence score

Each candidate receives a score $s \in [0.05, 0.99]|s ∈ [0.05, 0.99]$:

$$ {#eq:conf}
latex: s = \operatorname{clip}\Big(\sigma\big(a\,(0.6\,c + 0.4\,\ell) + b\,(1 - T_r)\big),\; 0.05,\; 0.99\Big), \qquad \ell = \operatorname{clip}\!\left(\frac{|y|}{200},\, 0.2,\, 1\right)
word: s = clip( σ( a·(0.6·c + 0.4·ℓ) + b·(1 − Tᵣ) ), 0.05, 0.99 ),   with ℓ = clip( |y| / 200, 0.2, 1 )
$$

where $\sigma|σ$ is the logistic function, $\lvert y\rvert||y|$ is the length of the candidate in characters, $c|c$ is a self-reported confidence, and $a = 2.85|a = 2.85$ and $b = -1.45|b = −1.45$. The form follows Platt scaling [@platt1999], but the parameters were chosen by hand and not fitted to data. In the evaluated prototype $c|c$ was fixed at 0.82 for every answer, so in practice $s|s$ varies only with answer length and role trust. When a retry is accepted by the verifier, the score is raised by 0.08, capped at 0.95. We treat $s|s$ as a heuristic placeholder for a properly elicited confidence, and [sec:conf] evaluates it on that basis.

## Decision gate

The gate combines trust and confidence into a single decision score and compares it with a threshold $\tau = 0.88|τ = 0.88$:

$$ {#eq:gate}
latex: \text{decision} = \begin{cases} \textsc{accept} & \text{if } T_r \cdot s \ge \tau \text{ and the task type is not marked always-audit} \\ \textsc{verify} & \text{otherwise} \end{cases}
word: decision = ACCEPT if Tᵣ · s ≥ τ and the task is not always-audit, else VERIFY
$$

Task types can be marked always-audit, which forces verification regardless of the score. In the version of the code used for most runs, GSM8K, HumanEval and MMLU carried this mark. The GSM8K runs, however, were executed with an earlier version in which the gate could accept directly, and 11 GSM8K runs were released without verification on that basis. HotpotQA was never marked; in practice every HotpotQA run was still verified because the decision score stayed below the threshold.

## Verification agent

The verifier receives the task, the task type and the candidate. For code, it first extracts the function, checks that it parses, and executes the usage examples written in the task's own docstring. If an example fails, the candidate is rejected with the failing call and the observed output as the reason. Only the public examples in the prompt are used; the benchmark's hidden unit tests are never visible to the verifier. If no runnable examples exist, or the task is not code, the verifier is an LLM prompted to return a JSON object with a decision (ACCEPT or REJECT), a confidence and a reason, and told to reject only on a concrete error. If the verifier's API call fails, the prototype accepts the candidate. This fail-open choice keeps the pipeline running but means verifier outages pass answers through unchecked.

## Critique-guided recovery and attribution

When the verifier rejects a candidate, DILS records an attribution label naming the role whose output was rejected and sends the worker its original task together with the verifier's reason, asking for a corrected answer in the required format. The revised answer is verified once more. If it is accepted, it is released and marked as recovered. If it is rejected again, the prototype still releases the revised answer, on the reasoning that it responds to a concrete critique; such cases are marked as unverified retries. DILS allows at most one retry per task, which bounds the extra cost at two model calls beyond the first verification.

## Prototype parameters

The prototype has role-specific worker agents for mathematics, multi-hop question answering, code and general multiple-choice reasoning, a verification agent, and the baseline pipeline used for comparison. Every parameter stated in this section ($\alpha|α$, the trust targets, $a|a$, $b|b$, $c|c$, $\tau|τ$ and the initial trust) is taken directly from that code and listed in [tab:params].

::table tab:params | Parameters of the evaluated DILS prototype, as set in its source code.
Parameter | Symbol | Value
---
Initial trust per role | $T_r^{(0)}|Tᵣ⁽⁰⁾$ | 0.85
Trust step size | $\alpha|α$ | 0.15
Trust target after a correct / incorrect outcome | $\mu|μ$ | 1.0 / 0.40
Self-reported confidence (fixed) | $c|c$ | 0.82
Logistic weights | $a,\ b|a, b$ | 2.85, −1.45
Length normaliser |  | 200 characters
Gate threshold | $\tau|τ$ | 0.88
Confidence bonus after an accepted retry |  | +0.08 (capped at 0.95)
Maximum retries per task |  | 1
::end

# Experimental Setup {#sec:setup}

## Benchmarks and sampling

We used four public benchmarks that cover different task types. GSM8K contains grade-school mathematics word problems with numeric answers [@cobbe2021gsm8k]; we sampled from its 1,319-problem test split. HotpotQA requires multi-hop reasoning over supplied paragraphs [@yang2018hotpotqa]; we sampled from a 100-question slice of the distractor validation set. HumanEval contains 164 Python function-completion problems scored by hidden unit tests [@chen2021codex]. MMLU covers multiple-choice questions across many subjects [@hendrycks2021mmlu]; we took five questions from each of college computer science, high-school mathematics, formal logic and professional law. Twenty tasks were drawn per benchmark with random seed 42, and the same task instances were used for both conditions and for all model configurations. For GSM8K, HotpotQA and HumanEval the downloaded files were recorded with their source address and SHA-256 hash; the MMLU sample has no such provenance record in the project files.

## Model configurations

All calls went through the NVIDIA NIM hosted inference API between 7 and 9 September 2026 (UTC). Two models were used: Llama 3.2 11B Vision Instruct (`meta/llama-3.2-11b-vision-instruct`, called Llama-11B below) and Nemotron 3.5 Lightning 30B-A3B (`nvidia/nemotron-3.5-lightning-30b-a3b`, called Nemotron-30B). Three configurations were run. In the two homogeneous configurations a single model filled every role. In the mixed configuration the worker and the checking model (the reviewer in the baseline, the verifier in DILS) came from different vendors for HotpotQA and MMLU, and the DILS verifier did so for GSM8K; the GSM8K baseline logs do not record which reviewer model was used. For HumanEval the logs show Llama-11B in both roles, so that cell repeats the Llama-11B configuration. [tab:config] lists the models recorded in the logs for every evaluated cell. Worker temperatures were 0.1 (0.0 for code), the verifier ran at 0.0 and the baseline reviewer at 0.2. The reviewer's output was capped at 1,024 tokens.

::table-auto config | Worker and checking models recorded in the per-task logs for each evaluated configuration and benchmark. In the baseline the checking model acts as peer reviewer; in DILS it acts as verifier.

## Conditions

The baseline is a two-agent pipeline: the worker answers, then a peer-reviewer model reads the task and the draft and writes a final answer, which is accepted as given. It has no trust state, no confidence score, no gate and no retry.

The DILS condition applies the layer of [sec:method]. The logs show that it was run in two modes. For HumanEval and MMLU, DILS supervised the baseline's final answer: every DILS run that involved no retry returned exactly the baseline's text, so differences between the conditions on these benchmarks come only from rejections and retries. For GSM8K and HotpotQA, the DILS arm generated its own first candidate with the worker agent and then applied the gate, verifier and recovery path, so the two conditions differ in their first answer as well. We determined the mode of each cell from the logs, since the project documentation does not describe it, and we analyse the two modes separately where it matters.

## Scoring and statistics

Answers were scored with the benchmark adapters in the project code. GSM8K answers were compared numerically with the gold value. HotpotQA used normalised exact match with a tolerant substring rule. HumanEval executed the generated function against the official unit tests in a separate process with a five-second limit (pass@1). MMLU compared the extracted option letter with the key. To guard against logging errors we re-scored every stored prediction with the same adapters, re-executing all HumanEval programs; all 440 stored outcomes in the evaluated cells were reproduced exactly.

Because both conditions answer the same tasks, we compare them with the exact (binomial) form of McNemar's test on the discordant pairs [@mcnemar1947] and report 95% Wilson intervals for accuracies [@wilson1927]. For the confidence score we report ECE with ten equal-width bins [@naeini2015ece; guo2017calibration], the Brier score [@brier1950] and the area under the ROC curve (AUROC) for separating correct from incorrect answers.

## Data audit and exclusions {#sec:audit}

Before analysis we checked every result file against its checkpoint and against the combined summary file; all agreed. One cell did not pass inspection. In the Llama-11B HotpotQA cell, 18 of 20 baseline predictions are the literal string "Incorrect response", every baseline record reports the same latency (25.0 s) and every DILS record another (28.0 s), the token counts are round numbers, all 40 records share one timestamp, and the archived checkpoint for that cell holds only two tasks with realistic latencies. We concluded that this cell was not produced by real model calls and excluded it entirely. The analysis therefore covers 11 benchmark-configuration cells, 220 paired task runs and 440 scored executions. This paper reports only the external benchmark runs described here. In the harness used for them, a call that still fails after five attempts returns an empty answer, which the scorer marks as wrong; this happened once in 440 executions (the timeout noted in [sec:conf]).

The repository also holds logs of earlier development runs, which made calls to 16 further hosted models, among them Llama 3.1 8B, GPT-OSS 120B, Mistral Nemotron, Step 3.5 Flash and Nemotron 3 Ultra. We leave them out, and the reasons are worth recording. The main development benchmark, run on 7 and 8 July 2026, executed eight tasks with three seeds under each of seven model configurations, and every configuration reported 100% success. Two features of that run explain the score. Its runner counted a task as successful whenever the pipeline finished with a success status, without comparing the answer to any reference. And the API client then in use answered failed calls with a fixed placeholder response that declared the content valid and verified. Of the 7,895 calls attempted in that run, 1,742 were rejected with HTTP 429 (rate limited) and 1,036 failed at the network level. A fallback registry logged 1,706 failure events during the run, among them 354 request-validation errors from one model that never returned an answer, and the response cache from the same period holds 247 entries whose stored response is the placeholder text. The per-domain development runs have a different problem: they cover five tasks per domain and log one fixed confidence value for every task in a domain. A pipeline that hides failures behind a plausible default and scores completion can look perfect without having answered anything, which is why the evaluation in this paper scores every answer against a reference and lets failed calls count as errors.

# Results {#sec:results}

## Accuracy

[fig:acc] and [tab:main] give the per-cell results. DILS answered more tasks correctly than the baseline in seven of the eleven cells and tied in the other four; it never had a lower count. Across all 220 paired runs it was correct on 154 tasks against 139 for the baseline (70.0% versus 63.2%), with 22 tasks moving from wrong to right and 7 from right to wrong. The exact McNemar test on these pooled pairs gives $p = 0.008|p = 0.008$. That pooled figure needs care: the same 20 tasks per benchmark appear in up to three configurations, so the pairs are not independent, and the cells mix the two execution modes described above. At the level of single cells, where each test uses 20 independent pairs, no difference was significant at the 0.05 level; the smallest p-value was 0.180, for the mixed configuration on HotpotQA.

::figure fig_accuracy_by_cell.png | fig:acc | Paired accuracy of the baseline and DILS on 20 tasks per cell. Numbers above the bars are correct answers out of 20. The Llama-11B HotpotQA cell is excluded (see [sec:audit]). | 1.0

::table-auto main | Per-cell results. Gains are tasks the baseline got wrong and DILS got right; losses are the reverse. p is the exact two-sided McNemar test on the 20 paired tasks.

[tab:pooled] pools the configurations for each benchmark. On GSM8K, accuracy rose from 80.0% to 90.0%; on HotpotQA (two configurations) from 47.5% to 60.0%; on HumanEval from 58.3% to 65.0%, with no losses; and on MMLU it stayed at 61.7%, with two gains offset by two losses. The Wilson intervals overlap on every benchmark, which is what one expects with 40 to 60 paired tasks.

::table-auto pooled | Accuracy pooled over configurations for each benchmark, with 95% Wilson intervals. Pooled p-values treat repeated tasks as independent and are therefore optimistic.

## Where the gains come from {#sec:mechanism}

A gain can arise in two ways. If DILS retried, the change may be due to the verifier and the recovery step. If it did not retry, the change can only come from DILS's own first candidate differing from the baseline's answer, which is possible only in the independent-candidate mode. Of the 22 gains, 15 followed a retry and 7 did not. All 7 retry-free gains were on GSM8K, where the DILS arm wrote its own answer and the baseline's answer had been rewritten by the reviewer. In 5 of the 22 gains (counting only cells where the full baseline text was stored), the baseline's final text lacked the answer line the task required (for example "#### <number>" on GSM8K), so part of the advantage reflects the reviewer step damaging usable answers, an effect unrelated to DILS detecting reasoning errors. Of the 7 losses, 5 followed a retry and 2 did not. On HotpotQA, all 9 gains followed a retry, but so did 3 of its 4 losses; the verifier rejected 32 of the 40 first candidates, so recovery was the normal path there.

## Behaviour of the verification gate

In the supervision mode (HumanEval and MMLU, 120 runs) the first candidate is the baseline's answer, whose correctness we know, so we can score the gate directly. [tab:gate] shows the result. The verifier rejected 30 answers, of which 24 were in fact wrong and 6 were right. Of the 48 wrong answers that reached it, it caught 24 and let the other 24 through. Recovery turned 6 of the 24 correctly rejected answers into correct ones, and 2 of the 6 wrongly rejected answers were changed into wrong ones. The two benchmarks behaved very differently. On HumanEval, where the verifier could run the docstring examples, 17 of its 18 rejections were correct. On MMLU, where it relied on an LLM judge, only 7 of 12 rejections were correct and 16 wrong answers were accepted. This matches the self-correction literature, which finds external, executable feedback far more reliable than a model's judgement of another model's reasoning [@kamoi2024selfcorrection; huang2024cannot].

::table-auto gate | Verification gate outcomes in supervision mode, where the first candidate is the baseline's answer. "Initial wrong" refers to that answer.

## The confidence score {#sec:conf}

[fig:rel] and [tab:conf] evaluate the confidence score $s|s$ on the 219 DILS runs that completed (one Nemotron-30B GSM8K run timed out and is counted as incorrect elsewhere). The score is compressed into a narrow, high range: every value lay between 0.795 and 0.95, with a mean of 0.915, while the accuracy of the same runs was 0.703. The expected calibration error is 0.212, the Brier score 0.252, and the AUROC 0.560, only slightly better than chance at separating right from wrong answers. On HumanEval the AUROC fell to 0.347, meaning that higher scores went with wrong answers more often than with right ones. Higher-scored bins did have somewhat higher accuracy overall ([fig:rel]), but every bin with more than two runs sits well below the diagonal. These numbers are a direct consequence of the design choice noted in [sec:method]: with the self-reported component fixed, the score depends only on answer length and role trust, and nothing in it looks at whether the answer is correct. The low ECE on GSM8K (0.010) arises because accuracy there happened to sit near the score's typical value; the score barely ranked GSM8K answers either (AUROC 0.606).

::figure fig_confidence_reliability.png | fig:rel | Reliability of the DILS confidence score over all 219 completed DILS runs (bins of width 0.05; n is the number of runs per bin). Points below the dashed line indicate overconfidence. | 0.55

::table-auto conf | Diagnostics of the DILS confidence score. ECE uses ten equal-width bins. An AUROC of 0.5 corresponds to chance-level ranking.

## Cost

[tab:cost] summarises the logged cost. The prototype logs model calls and wall-clock latency for each condition; it does not log the verifier's tokens and does not count the second verification after a retry, so the call counts for DILS are lower bounds. In supervision mode, DILS's cost is incurred on top of the baseline, because the baseline's answer is its input: on HumanEval and MMLU the layer added on average 1.3 and 1.2 logged calls and about 18 and 25 seconds per task. In independent mode the DILS arm replaces the baseline. On GSM8K it was faster than the baseline (27.9 versus 38.9 seconds) with about the same number of logged calls; only 20% of GSM8K runs needed a retry. On HotpotQA, where 80% of runs were retried, it was slower (116.0 versus 80.1 seconds) and used 2.8 calls against 2.0.

::table-auto cost | Mean logged cost per task. DILS calls exclude the re-verification after a retry. In supervision mode (HumanEval, MMLU) DILS figures are in addition to the baseline's.

## Run-to-run variation

The mixed configuration's HumanEval cell used Llama-11B for every role, the same setting as the Llama-11B configuration. The two runs therefore act as a repeat. Both gave 14 correct answers for the baseline and 15 for DILS, but the outcome of individual tasks differed on 2 of 20 tasks in each condition. A swing of two tasks out of twenty from sampling and API variation is as large as most of the per-cell differences in [tab:main], which reinforces the need for larger samples before drawing firm conclusions.

# Discussion {#sec:discussion}

Adding a verification step with one critique-guided retry to a two-agent pipeline did not reduce accuracy in any of the eleven cells and increased it in seven, with an overall gain of about seven percentage points. The clearest benefit appeared where the verifier had an objective signal: on HumanEval, executing the public examples in the docstring caught almost exclusively real errors, and the layer produced four gains and no losses. This agrees with prior findings that execution feedback is a dependable basis for correction [@chen2024selfdebug; kamoi2024selfcorrection].

Several parts of the result should not be over-read. The GSM8K improvement came entirely from runs without a retry, in the mode where DILS produced its own first answer, so it says more about the baseline's reviewer rewriting correct drafts badly than about supervision. On MMLU the LLM judge was close to uninformative, and the recovery step helped and hurt equally. On HotpotQA most first answers were rejected, so the layer behaved more like a second-pass solver than a selective gate. And the confidence score, which the design relies on to decide when verification can be skipped, did not separate right from wrong answers. In the runs reported here the gate skipped verification only 11 times, all on GSM8K, so the accuracy results mostly reflect the verifier and the retry, and very little of the trust-and-confidence gating.

What DILS contributes at this stage is mainly its structure. It moves the decision of whether to trust an agent's output into one inspectable component, which holds a trust value per role, attaches a confidence score and a verifier verdict to each answer, and follows a fixed recovery policy. Each of these parts can be replaced or improved on its own. The most obvious step is to replace the fixed self-reported confidence with a measured one, for example the agreement rate among several sampled answers [@wang2023selfconsistency] or token-level probabilities [@kadavath2022know], and to fit the logistic parameters on held-out data as Platt scaling intends [@platt1999]. With a confidence score that actually discriminates, the gate could release more answers without verification and reserve the verifier, and its cost, for the doubtful ones.

The complete framework already contains several of the pieces such an improvement needs: an online logistic calibrator, thresholds that tighten with task complexity, a trust rule that forgives a single failure but punishes repeated ones, and an auditor that assigns blame to the agent where an error entered. None of these was exercised by the benchmark runs, so their value is untested. Two design points need attention before they are. The calibrator currently learns from the gate's own accept decisions, so it can only become consistent with the gate, and the routing check compares trust alone with its threshold, so a role can be skipped on the strength of past work regardless of the current answer. Both are straightforward to change once a correctness signal, such as unit tests, retrieved evidence or user feedback, is wired into the loop.

The development runs described in [sec:audit] carry a broader lesson for evaluating agent pipelines. Rate limits and network failures were common on the hosted APIs we used, and a pipeline that silently replaces a failed call with a well-formed default answer will keep running and report success. Scoring every answer against a reference, logging failed calls explicitly and counting them as errors are cheap safeguards, and we recommend them as standard practice.

# Limitations and Threats to Validity {#sec:limits}

**Sample size.** Each cell has 20 tasks and each benchmark at most 60 paired runs. No per-cell comparison was significant, and the repeat run in [sec:results] shows run-to-run swings of the same size as the effects.

**Non-independent pooling.** The pooled p-value of 0.008 counts the same tasks up to three times and combines two execution modes. It should be read as descriptive.

**Protocol differences.** The DILS condition supervised the baseline's answer on HumanEval and MMLU but generated its own first answer on GSM8K and HotpotQA, and the GSM8K runs used an earlier code version in which the gate could accept without verification. These differences arose during development and were identified from the logs after the fact.

**Unequal tools.** On HumanEval the DILS verifier could run the docstring examples, while the baseline reviewer could not execute code. Part of the HumanEval gain may reflect access to execution rather than supervision as such.

**Oracle trust signal.** Role trust was updated with benchmark correctness after each task. A deployed system would not have this signal and would need a proxy for it.

**Uncalibrated confidence.** The self-reported confidence was fixed at 0.82 and the logistic parameters were set by hand. The resulting score is poorly calibrated and barely discriminative ([sec:conf]).

**Incomplete cost logging.** Verifier tokens and the re-verification call after a retry were not logged, so the cost of DILS is underestimated.

**Excluded data.** The Llama-11B HotpotQA cell was excluded as not genuine ([sec:audit]), which leaves HotpotQA with two configurations.

**Models and access.** Only two models were evaluated against ground truth, through one hosted provider, and the runs depend on the model versions served at that time. Hosted model catalogues change; some of the models used here may no longer be available, which limits exact reproduction.

**Baselines.** The comparison is against one simple multi-agent baseline. Stronger alternatives, such as self-consistency, debate, or a verifier with the same tools but no gate, were not run, and no component ablation was performed on real model calls. The ablation results stored in the repository record mean latencies below 0.1 seconds per task, which indicates the simulation mode, and are not reported.

**Framework components not evaluated.** Planning and scheduling, the adaptive trust rules, online calibration, complexity-scaled thresholds, routing and LLM-based failure attribution are implemented but were not part of the benchmark runs. This paper makes no empirical claim about them.

# Conclusion {#sec:conclusion}

We introduced DILS, a decision intelligence layer that supervises the outputs of agents in a multi-agent LLM pipeline through role-level trust, a confidence score, a decision gate, a verification agent and critique-guided retries, with planning, complexity-aware routing and failure attribution around that core. An initial evaluation on GSM8K, HotpotQA, HumanEval and MMLU, recomputed from per-task logs after removing one cell that was not genuine, found that DILS matched or exceeded a two-agent baseline in every cell and raised overall accuracy from 63.2% to 70.0% across 220 paired runs. The gains were concentrated where verification was grounded in execution, no per-cell difference was statistically significant, and the prototype's confidence score was not calibrated.

The next steps follow directly from these limits: larger samples drawn from the full benchmark splits; a single execution protocol for all benchmarks; measured confidence from sampling agreement or token probabilities with fitted calibration; trust updated from signals that exist at deployment time, such as test results; complete token accounting; stronger baselines; and an ablation that removes the gate, the verifier and the retry one at a time on real model calls. The complete framework already implements several of the required components, and the evaluation harness and per-task logs make the remaining steps straightforward to add.

@section-unnumbered Declarations

**Data and code availability.** The benchmark samples, per-task result logs, analysis script that recomputes every number in this paper, and figure script are included with the project materials. [Add a public repository link before submission.]

**Use of AI tools.** [State here, as required by the target journal, how AI writing or coding assistants were used in preparing the software and the manuscript.]

**Author contributions.** [To be completed by the authors.]

**Conflicts of interest.** [To be completed by the authors.]

**Funding.** [To be completed by the authors, or state that no funding was received.]
