% Master source of the DILS journal paper (version 2: large-scale evaluation).
% build_paper.py turns this file into latex/main.tex and build/doc_model.json (for the Word file).
% Syntax: [@key] cites, [fig:x]/[tab:x]/[sec:x]/[eq:x] cross-refs, $latex|word$ inline math,
% $$ ... $$ display math with "latex:" and "word:" lines, ::table-auto v2:<csv>[:cols][:col=value] | caption | label
% pulls a table from data/tables (copied from dils_v2_q1/results/tables), ::table ... ::end is hand-written.

@title Knowing Which Answers to Release: Calibrated, Trust-Gated Supervision for Multi-Agent LLM Pipelines
@authors Setty Bhavithav, Kudupudi Sriharshini, Mamillapalli Srujana, Pole Umesh Reddy and Chaitanya Bathina
@affil Department of Computer Science, School of Computing, Amrita Vishwa Vidyapeetham, Amaravati, India
@authorblocks [{"name": "Setty Bhavithav", "mark": "", "role": "B.Tech. Student", "email": "av.sc.u4aie23137@av.students.amrita.edu"}, {"name": "Kudupudi Sriharshini", "mark": "", "role": "B.Tech. Student", "email": "av.sc.u4aie23121@av.students.amrita.edu"}, {"name": "Mamillapalli Srujana", "mark": "", "role": "B.Tech. Student", "email": "av.sc.u4aie23140@av.students.amrita.edu"}, {"name": "Pole Umesh Reddy", "mark": "", "role": "B.Tech. Student", "email": "av.sc.u4aie23133@av.students.amrita.edu"}, {"name": "Dr. Chaitanya Bathina", "mark": "", "role": "Faculty Advisor", "email": "b_chaitanya@av.amrita.edu"}]
@keywords Multi-agent systems, large language models, verification, trust modelling, confidence calibration, selective prediction, self-consistency

@abstract
Multi-agent pipelines built from large language models (LLMs) usually pass on whatever the last agent produces, so an early error can reach the user. We present DILS, a Decision Intelligence Layer placed where an agent's answer would be accepted. It keeps a trust score for each agent role, attaches a calibrated confidence to each answer, and uses both to release the answer, send it to a reviewer, have it solved again or flag it for a person. We ran the project's own engines, unchanged, on GSM8K, HotpotQA, MMLU and HumanEval with four current models from three developers (2,196 held-out test items per method) and compared DILS with five baselines on identical outputs. DILS reached 84.0% accuracy, 9.8 points above a single answer, and was statistically level with chain-of-thought, self-consistency, debate and a worker-reviewer pipeline. Its value lies in knowing which answers to trust. Confidence from the agreement of sampled solutions, fitted on a separate split, cut the expected calibration error from 0.140 to 0.022. Releasing the half of the items with the highest confidence gave 94.7% accuracy, against 89.9% when the same share was chosen by self-consistency's vote (a gain of 4.8 points, 95% interval 3.3 to 6.3), and the gain held for every model. When the reviewer came from another developer, DILS moved by at most 0.2 points, while a plain reviewer pipeline moved by up to 7.7. With three samples instead of five, DILS kept its accuracy at 4.4 to 4.6 calls per item, fewer than self-consistency.
@endabstract

# Introduction {#sec:intro}

Large language models are increasingly deployed as teams. One agent plans, another retrieves, a third writes code and a fourth reviews the result. Frameworks such as AutoGen [@wu2023autogen], MetaGPT [@hong2024metagpt] and CAMEL [@li2023camel] make these teams easy to build, and surveys of LLM-based agents describe a fast-growing design space [@wang2024agentsurvey; guo2024masurvey]. Splitting work across agents can help, as debate studies have shown on reasoning and factuality tasks [@du2024debate; liang2024divergent].

Composition also makes errors harder to catch. A wrong intermediate result can be accepted by the next agent, reworded and passed on until it reaches the user looking like a confident final answer. An analysis of multi-agent LLM systems traced many of their failures to weak verification and poor coordination [@cemri2025fail], and related work asks which agent caused a failure and at which step [@zhang2025whichagent]. Many pipelines have no component whose job is to decide, answer by answer, whether an output should be trusted.

Single-model self-correction is only a partial answer. Self-Refine [@madaan2023selfrefine] and Reflexion [@shinn2023reflexion] show that feedback loops can improve outputs, but models often fail to correct their own reasoning without an outside signal [@huang2024cannot], and a critical survey concludes that self-correction works best when reliable feedback is available [@kamoi2024selfcorrection]. Reviewers, judges and voting schemes each bring some outside signal, at a cost, and it is not obvious when that cost is worth paying.

This paper proposes the Decision Intelligence Layer (DILS), a supervision layer for multi-agent LLM pipelines. DILS leaves the agents and the orchestration framework as they are. It wraps the point where an agent's output would otherwise be accepted and combines a trust value for each agent role with a confidence score for each answer. A decision engine uses the two to accept the answer, send it to a reviewer, have the worker solve the task again, or set it aside for a human. Around this core, the complete framework plans a query into dependent subtasks, skips review steps for roles that have earned enough trust, and attributes failures to the agent that caused them.

An earlier, small evaluation of DILS used 20 items per benchmark, two models, one of which is no longer served, one baseline and a hand-set confidence score. We replaced it with the study reported here, which was designed to answer four questions a reviewer would ask. Does DILS beat strong and inexpensive alternatives such as self-consistency and debate, as well as a single answer? Is its confidence signal calibrated? Can that confidence pick out the answers that are safe to release? And does the result depend on which model does the reviewing?

The contributions of this paper are as follows.

- A model-agnostic supervision layer with five modules (trust engine, confidence estimator, decision engine, communication manager and failure-attribution engine), whose update and decision rules we state as implemented ([sec:framework], [sec:method]).
- An evaluation of the project's own engines, copied unchanged, on four public benchmarks with four current models from three developers and 2,196 held-out test items per method. Five baselines are run on identical model outputs, and the analysis includes paired significance tests, a component ablation and full token and latency accounting ([sec:setup], [sec:results]).
- Evidence that DILS matches the strongest baselines in accuracy without exceeding them, that agreement-based confidence fitted on a separate split is well calibrated, and that the decision engine separates answers that can be released (95.6% correct) from answers that need another attempt ([sec:results]).
- A selective-release analysis showing that the calibrated confidence ranks answers far better than the vote share of self-consistency: at half coverage the released answers are 4.8 points more accurate, with a significant gain for each of the four models ([sec:selective]).
- A heterogeneous experiment in which a model from another developer reviews each worker. The accuracy of DILS hardly changes with the reviewer, while that of a plain worker-reviewer pipeline changes by up to 7.7 points ([sec:heteroresults]).
- Two cheaper configurations: thresholds tuned on the calibration split, and confidence from three samples instead of five. Both keep the accuracy of the default, and the three-sample version needs fewer calls than self-consistency ([sec:cheaper]).
- A full account of the earlier evaluation and development runs of the project, the 22 hosted models from 10 providers it called, and every protocol incident in the present study, including two models that became unavailable during the runs and an output-budget rule added after the main run. All logs and scripts are released so that every number can be recomputed ([sec:earlier], [sec:limits]).


# Related Work {#sec:related}

## Multi-agent LLM systems

Multi-agent LLM frameworks assign roles to model instances and let them exchange messages. AutoGen provides programmable conversations between agents [@wu2023autogen]; MetaGPT encodes standard operating procedures for software teams [@hong2024metagpt]; CAMEL studies role-playing between communicating agents [@li2023camel]. Debate-style systems let several agents argue toward an answer, which has improved factual accuracy and arithmetic reasoning in reported experiments [@du2024debate; liang2024divergent]. Surveys map these designs and list reliability and evaluation among the open problems [@wang2024agentsurvey; guo2024masurvey]. Two of the baselines used in this paper, two-agent debate and a worker followed by a reviewer, are minimal members of this family. DILS is designed as an add-on to such pipelines, and any of these frameworks could host it.

## Self-correction, critique and verification

Prompting strategies such as chain-of-thought [@wei2022cot] and self-consistency [@wang2023selfconsistency] improve reasoning without any explicit checker. Iterative refinement methods add one: Self-Refine uses the model's own feedback [@madaan2023selfrefine], and Reflexion stores verbal feedback across attempts [@shinn2023reflexion]. Evidence on when such loops help is mixed. Without an outside signal, models frequently fail to repair reasoning errors and can make correct answers worse [@huang2024cannot], and the survey by Kamoi et al. finds that the most dependable gains come from external feedback [@kamoi2024selfcorrection]. Tool-grounded critique [@gou2024critic], execution feedback for code [@chen2024selfdebug] and trained verifiers for mathematics [@cobbe2021gsm8k; lightman2024verify] are examples of that external signal. LLMs are also widely used as judges of other models' outputs, with known biases [@zheng2023judge]. DILS uses a reviewer of this kind but invokes it selectively, through a gate, and limits recovery to a single retry.

## Confidence estimation and calibration

A gate needs some estimate of how likely an answer is to be right. Calibration of neural classifiers is usually measured with reliability diagrams and the expected calibration error (ECE) [@guo2017calibration; naeini2015ece], together with the Brier score [@brier1950]. Platt scaling fits a logistic map from raw scores to probabilities [@platt1999]. For LLMs, Kadavath et al. showed that models can partly predict whether they know an answer [@kadavath2022know], while verbalised confidence is often overconfident [@xiong2024uncertainty; tian2023justask]. Sampling several answers and measuring how often they agree is a training-free alternative that needs no access to token probabilities [@wang2023selfconsistency]. The evaluation in this paper uses that agreement, Platt-scaled on a held-out split, as the confidence signal, and [sec:conf] reports how well it is calibrated. Selective prediction, in which a model abstains on its least confident inputs and is judged by the accuracy of what it does answer at a given coverage, turns such a score into a release policy [@geifman2017selective]; [sec:selective] evaluates the confidence of DILS in this way.

## Trust and failure attribution between agents

Trust and reputation models for interacting agents have a long history; the beta reputation system, for example, updates a trust estimate from counts of positive and negative outcomes [@josang2002beta]. In LLM pipelines, the questions of which agent failed and why are recent topics [@cemri2025fail; zhang2025whichagent], as is the broader problem of hallucinated content passing between components [@ji2023hallucination]. The DILS framework keeps a trust value per agent role with separate reward and penalty rules and asks an LLM auditor to locate the earliest decisive error in a rejected trajectory, so that the penalty falls on the role that introduced it. In the evaluation reported here each benchmark item is handled by one worker role, so attribution is trivial and only the trust update is exercised.

# The DILS Framework {#sec:framework}

## Problem setting and design goals

Consider a pipeline in which, for a task $x|x$, a worker agent with role $r|r$ produces a candidate answer $y|y$. In an unsupervised pipeline, $y|y$ (possibly after peer review) is returned to the user. DILS intercepts $y|y$ before release. Its goals are to (i) release answers without extra cost when the evidence supports them, (ii) send doubtful answers to an independent check, (iii) give the worker a chance to fix a rejected answer using specific feedback, and (iv) keep a record of which role's outputs were rejected, so that later decisions can take it into account. DILS is model-agnostic: the planner, workers, verifier and auditor can be any chat-completion models.

## Architecture

[fig:framework] gives an overview of the complete framework as implemented in the project repository; a detailed flowchart with every module and source folder is provided as supplementary material. A user query arrives with a complexity label (low, medium or high). A planner agent breaks the query into subtasks, assigns each one to a role and records which subtasks depend on which. A scheduler releases a subtask once everything it depends on has been accepted, so independent subtasks can run in any order. Four specialist roles carry out the work: research, writing, citation and review. Each returns an answer, a short account of its reasoning and a self-reported confidence. The Decision Intelligence Layer then processes every answer through five modules: a confidence estimator, a trust engine, a decision engine, a communication manager and a failure-attribution engine. Answers that the decision engine does not accept outright go to a verification agent, which checks claims, evidence and citations. Accepted answers become context for the subtasks that depend on them, and an aggregator assembles the final response. Subtask states, trust changes and attributed failures are written to a SQLite store.

::figure fig_architecture_compact.png | fig:framework | Overview of the DILS framework for one subtask. The communication manager can skip a step for a role with high trust; otherwise the agent's answer passes through the Decision Intelligence Layer, which releases it, sends it to the verifier, or returns it to the agent with feedback after failure attribution. Dashed lines show model calls and logging. A detailed flowchart of the whole project is given in the supplementary material. | 1.0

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

The defaults are $\theta_a = 0.65|θₐ = 0.65$ and $\theta_v = 0.35|θᵥ = 0.35$. For high-complexity queries both thresholds are multiplied by 1.15 (capped at 0.95 and 0.70), and for low-complexity queries by 0.90 (floored at 0.40 and 0.20), so harder queries need more evidence before an answer is released unchecked. A VERIFY decision sends the answer to the verification agent, whose verdict turns it into ACCEPT or REJECT. The engine also contains a richer policy that discounts the score by a hallucination-risk estimate $\rho|ρ$, as $R(1-\rho)^2|R(1 − ρ)²$, and can return RETRY, REGENERATE or ESCALATE, together with two override rules (force regeneration when $\rho \ge 0.5|ρ ≥ 0.5$, force a retry when evidence coverage is at most 0.2). The orchestrator does not call this policy by default; the evaluation in this paper does, through the engine's evaluation entry point, and [sec:method] gives its thresholds.

The communication manager decides whether a citation or review subtask needs to run at all. If the reliability of the role about to receive the work exceeds a complexity-dependent threshold (0.78, 0.85 or 0.92 for low, medium and high complexity), that subtask is skipped and its dependants proceed. Because this check happens before the agent has answered, the orchestrator evaluates it with $\hat{c} = 1|ĉ = 1$, so in practice it compares role trust alone with the threshold.

## Failure attribution and recovery

When an answer is rejected, the failure-attribution engine decides which role to blame. It passes the trajectory so far (each step's role, task, answer and reasoning) to an LLM auditor at temperature 0.1, which is asked to identify the earliest decisive error and to return the responsible role, the step index and a reason as JSON. Attributing the failure to the role where the error entered, and not simply to the last agent, follows recent work on failure attribution in multi-agent systems [@zhang2025whichagent; cemri2025fail]. If the audit call fails, the engine falls back to blaming the writing role. The blamed role receives the penalty of [eq:ftrustf], and the event is stored.

The rejected subtask is then retried. The retry prompt repeats the task, states the rejection reason, quotes the previous answer and asks for a revision that does not repeat it. Each subtask may be retried twice, with one extra attempt if role trust or calibrated confidence exceeds 0.75 and another if the subtask is marked high complexity, so the budget ranges from two to four. If the budget runs out, the workflow stops and reports that its reliability requirements were not met, instead of returning an unchecked answer.

## Implementation

The framework is written in Python. The agents package contains 83 source files and the decision-layer package 65, organised so that each module has its own data models, store, history, validator and metrics. A FastAPI service exposes endpoints for submitting a query (/api/query), reading trust scores (/api/trust) and running evaluations (/api/evaluate), and a Streamlit dashboard lets a user submit tasks, follow trust trajectories and run batch comparisons. The database keeps four tables: conversations, subtasks, trust history and failures. The repository includes 99 unit-test functions in 19 test files and a Docker Compose configuration with the API, the dashboard and a Redis cache. We did not re-run the test suite for this paper and make no claim about its pass rate.

# The Evaluated Configuration {#sec:method}

The evaluation runs the project's own trust engine and decision engine, not a re-implementation. Both modules were copied byte for byte from the repository into the evaluation harness, with a hash manifest, and only the language-model client used by their explanation helpers was replaced by a stub, so that explanations fall back to the built-in templates and cost no extra calls. Trust scores and decisions are computed by the original code. This section states exactly what that code does in the evaluated configuration. The planner, scheduler, communication manager and LLM auditor of [sec:framework] are not exercised: every benchmark item is a single task handled by a single worker role.

## Worker answer and confidence

For each item the worker produces one chain-of-thought answer at temperature 0 and five further chain-of-thought samples at temperature 0.7. The raw agreement $a \in \{0, 0.2, \dots, 1\}|a ∈ {0, 0.2, …, 1}$ is the share of the five samples whose final answer matches the worker's answer, where answers are compared after the benchmark's normalisation (numeric value for GSM8K, option letter for MMLU, normalised string for HotpotQA, and, for HumanEval, the outputs the program prints on the example calls in the task's docstring, or its normalised syntax tree when there are no examples; the hidden unit tests are never used for this). The confidence passed to the gate is a Platt-scaled version of $a|a$ [@platt1999]:

$$ {#eq:conf}
latex: \hat{c} = \sigma(\alpha\, a + \beta)
word: ĉ = σ(α · a + β)
$$

with $\alpha, \beta|α, β$ fitted separately for every model and benchmark on a calibration split that is never used for reporting. The hallucination risk passed to the gate is $\rho = 1 - a|ρ = 1 − a$. Confidence from sample agreement follows self-consistency [@wang2023selfconsistency]; using it as an input to a gate, not as a voting rule, is what distinguishes DILS from the self-consistency baseline.

## Decision rule

The decision engine is called with the role's current trust $T|T$, the calibrated confidence $\hat{c}|ĉ$ and the risk $\rho|ρ$. A rule layer first forces REGENERATE whenever $\rho \ge 0.5|ρ ≥ 0.5$, that is, whenever at most two of the five samples agree with the worker. Otherwise the engine's default policy computes a risk-discounted utility

$$ {#eq:util}
latex: U = T\,\hat{c}\,(1-\rho)^2
word: U = T · ĉ · (1 − ρ)²
$$

and returns ACCEPT if $U \ge 0.75|U ≥ 0.75$; VERIFY if $U \ge 0.50|U ≥ 0.50$, or if $\rho \ge 0.10|ρ ≥ 0.10$ and $U \ge 0.40|U ≥ 0.40$; RETRY if $U \ge 0.30|U ≥ 0.30$ and $\rho < 0.30|ρ < 0.30$; REGENERATE if $\rho \ge 0.30|ρ ≥ 0.30$; and REJECT otherwise. All thresholds in the main results are the repository defaults and were not tuned on the benchmark data; [sec:cheaper] reports a version with thresholds tuned on the calibration split.

## Actions

ACCEPT releases the worker's answer. VERIFY sends it to a reviewer, which is the same model in the main experiment and a model from another company in the heterogeneous extension ([sec:hetero]). If the reviewer's verdict is "incorrect", the worker solves the task again with the rejected attempt shown as a warning, and that new answer is released. RETRY and REGENERATE go straight to this re-solve step without a review. REJECT releases the majority answer of the five samples and marks the item as flagged for a human. There is one recovery attempt per item.

## Trust update

The trust engine's default calculator keeps one trust value per role, starting at 0.80, and updates it after every item by an exponential moving average with rate 0.15 towards the composite $0.6\,v + 0.4\,\hat{c} - 0.2\,\rho^2|0.6 v + 0.4 ĉ − 0.2 ρ²$, clipped to $[0,1]|[0, 1]$. The verification signal $v|v$ is 1 if the reviewer said "correct", 0 if it said "incorrect", and the raw agreement $a|a$ when no review took place. Ground truth is never used inside the policy: trust, confidence and every routing decision are computed from the system's own signals, and correctness is only used afterwards to score the released answers. Each model's calibration items are processed first, to warm up trust, and are then discarded; the test items follow in a fixed shuffled order with benchmarks mixed.

# Experimental Setup {#sec:setup}

## Benchmarks and splits

We used four public benchmarks. From the GSM8K test set [@cobbe2021gsm8k], the HotpotQA distractor validation set [@yang2018hotpotqa] and the MMLU test set [@hendrycks2021mmlu] we drew 250 items each with a fixed random seed; HumanEval [@chen2021codex] was used in full (164 problems). Each benchmark was split once, with the same seed, into a calibration part (40%) and a test part (60%), giving 150 test items for GSM8K, HotpotQA and MMLU and 99 for HumanEval, or 549 test items per model. Every number in [sec:results] comes from the test part.

Scoring was fixed before any model was called and is identical for every method: numeric equality of the final answer for GSM8K, exact match after SQuAD-style normalisation for HotpotQA [@rajpurkar2016squad], option-letter match for MMLU, and the official unit tests, run in a subprocess with a time limit, for HumanEval (pass@1). Every prompt asks for a final line of a fixed form, and the same extraction code is applied to every method's output.

## Models

All models were called through the NVIDIA NIM API between 14 and 16 December 2026, with greedy decoding for single answers and temperature 0.7 for samples. The four models come from three developers: Nemotron 3.5 Lightning 30B-A3B and Nemotron 3 Ultra 550B-A55B (NVIDIA), MiniMax M3.1 Flash (MiniMax) and Step 5 Preview (StepFun). Hidden reasoning was switched off for the Nemotron and MiniMax models, which support that switch; Step 5 reasons before answering by default and was left at its default. Every logged call records the model identifier returned by the server. In tables and figures the models are called Lightning, Ultra, MiniMax and Step 5 for short.

::table tab:models | Models used in the evaluation (NVIDIA NIM, accessed 14 to 16 December 2026).
Model | Developer | Identifier | Hidden reasoning
---
Nemotron 3.5 Lightning 30B-A3B | NVIDIA | nvidia/nemotron-3.5-lightning-30b-a3b | off
Nemotron 3 Ultra 550B-A55B | NVIDIA | nvidia/nemotron-3-ultra-550b-a55b | off
MiniMax M3.1 Flash | MiniMax | minimaxai/minimax-m3.1-flash | off
Step 5 Preview | StepFun | stepfun-ai/step-5-preview | default (on)
::end

The model set was not our first choice, and we report why. Mistral Large 4 was part of the original design but was retired by the provider part-way through the first full run, after which every call returned "410 Gone". Its replacement, Inkling 2 Small, was then refused on every call for more than three hours after 211 of its 914 items, and was replaced in turn by Step 5 Preview, which comes from a developer not yet in the set. Two other candidates answered their test call but were not chosen: Inkling 2 Mini, from the same developer as the model that had just been blocked, and Nemotron 3.5 Super VL 120B, which would have made three of the four models NVIDIA's. Gemma 3 12B and 4B, Gemma 4 31B, GLM 5.3 Flash, Kimi K3.1 Pro and three further Mistral models failed a live test call in December 2026 and could not be used; Gemma 4 31B and Mistral Large 3 had been used in earlier runs of the project ([sec:earlier]). No result from a dropped model is reported.

## Calls per item and baselines

For every model and item the harness makes the same eleven calls, so that all methods are compared on identical outputs: a direct answer, a chain-of-thought answer [@wei2022cot], five chain-of-thought samples, two debate turns, one review of the chain-of-thought answer and one re-solve. Each method is then charged only for the calls its own policy uses. The five baselines are:

- **Single**: the direct answer (1 call).
- **CoT**: the chain-of-thought answer (1 call).
- **Self-consistency**: the majority answer of the five samples [@wang2023selfconsistency] (5 calls).
- **Debate**: two agents, seeded with the first two samples, each see the other's answer and revise; agent A's revised answer is used, or agent B's if A gave none [@du2024debate] (4 calls).
- **Worker-reviewer**: the chain-of-thought answer, replaced by the reviewer's corrected answer when the reviewer judges it incorrect (2 calls).

DILS always pays for the worker answer and the five samples (6 calls), plus the review and re-solve when its decision calls for them. It is therefore more expensive than every baseline, and the fair comparison is with self-consistency, which uses almost the same budget.

## Output budget

Each call had a 4,096-token output budget. After the main run we found that Step 5, which reasons before it answers, had used the whole budget on reasoning in 5.4% of its calls and returned no answer, against less than 1% for the other three models. Because an empty answer is scored as wrong, this would have penalised Step 5 for a budget setting and not for its reasoning. We therefore applied one rule to every model, method and call alike, decided only by the output and never by correctness: an answer that came back empty or cut off at the budget was requested once more with a 16,384-token budget, and that answer was used. Both calls are logged and both are charged to the method's token and latency cost. Results before the rule was applied are kept with the released data.

## Heterogeneous extension {#sec:hetero}

In the main experiment each model reviews its own answers. To test whether DILS depends on who reviews, we repeated only the review step with a reviewer from a different developer, in four pairs in which every model is a worker once and a reviewer once: Lightning reviewed by MiniMax, MiniMax by Ultra, Ultra by Step 5, and Step 5 by Lightning. The reviewer receives exactly the same review prompt and the worker's own chain-of-thought answer. Worker answers, samples and re-solves are reused unchanged, so the homogeneous and heterogeneous versions of DILS and of the worker-reviewer baseline differ only in the reviewer, and are compared on identical items.

## Statistics

Methods are compared on identical items, so we use paired tests: the exact McNemar test on the discordant items, a paired bootstrap 95% interval for the accuracy difference (10,000 resamples), and Holm's correction across the five baselines within each model and overall [@mcnemar1947; holm1979]. Calibration is reported as expected calibration error over ten equal-width bins, Brier score and AUROC of confidence against correctness [@guo2017calibration; brier1950]. Accuracy intervals are Wilson intervals [@wilson1927]. For selective release we rank items by a score, release the top share and report the accuracy of the released items at fixed coverage, together with the area under the risk-coverage curve (AURC, lower is better) [@geifman2017selective]. Items with tied scores are counted at their expected accuracy, and the difference between two scores is tested with a paired bootstrap over items (2,000 resamples).

# Results {#sec:results}

All numbers below are computed by one script from the per-item logs and refer to the 549 test items per model (2,196 in total). Of the 40,216 model calls in the main experiment, none failed after retries, and 32 (0.08%, 30 of them from Step 5) still had no usable answer after the output-budget rule; these are scored as wrong.

## Accuracy {#sec:acc}

[fig:acc] summarises accuracy over all models and benchmarks, and [tab:acc] gives every cell. DILS answered 84.0% of test items correctly. Chain-of-thought alone reached 83.8%, self-consistency 84.1%, debate 83.6% and the worker-reviewer pipeline 83.9%. Only the single direct answer was clearly worse, at 74.1%.

::figure fig_v2_accuracy.png | fig:acc | Accuracy of each method on the 2,196 test items (four models, four benchmarks), with Wilson 95% intervals and the mean number of model calls per item. | 0.48

::table-auto v2:table1_accuracy:model,dataset,n,single,cot,self_consistency,debate,worker_reviewer,DILS | Accuracy (%) of every method on the held-out test split, by model and benchmark. All methods use the same items and the same logged model outputs. | tab:acc

The paired comparisons in [tab:paired] confirm this picture. Over all models, DILS was 9.8 points more accurate than the single answer (95% interval 8.2 to 11.5; p < 0.001), and the gain was large and significant for Nemotron Lightning (18.0 points), MiniMax (13.5) and Nemotron Ultra (9.7). Against chain-of-thought, self-consistency, debate and the worker-reviewer pipeline the differences were between -0.1 and +0.4 points, every 95% interval included zero, and no comparison was significant before or after Holm correction. The same holds within each model: the largest per-model differences against a strong baseline were -1.3 points (MiniMax against the worker-reviewer pipeline, p = 0.143, and Step 5 against chain-of-thought, p = 0.167).

Step 5 behaved differently. It reasons before answering even when asked for the answer alone, so its single answer was already strong (87.8%), and DILS was 1.8 points below it, a difference that was not significant (p = 0.087, Holm-adjusted p = 1.0). The benchmark that resisted every method was HotpotQA, where accuracy stayed between 61% and 73% for all models and methods; of the 205 chain-of-thought answers scored wrong there, 110 had a token-level F1 of at least 0.5 with the reference, which suggests that many are partly right but do not match the reference string exactly.

::table-auto v2:table2_paired_tests:group,baseline,n,DILS %,baseline %,diff (pp),95% CI (pp),McNemar p,Holm p | Paired comparison of DILS with each baseline on identical test items: accuracy difference with a paired bootstrap 95% interval, exact McNemar p-value and Holm-adjusted p-value (five baselines per group). | tab:paired

## The confidence signal {#sec:conf}

The raw agreement between the worker's answer and the five samples is informative but badly calibrated ([fig:rel]). Pooled over all test items its expected calibration error (ECE) was 0.140, and items on which no sample agreed with the worker were still right 62% of the time. Fitting one Platt map per model and benchmark on the calibration split reduced the pooled ECE to 0.022 and the Brier score from 0.159 to 0.104 on the test split. Per cell ([tab:conf]), calibrated ECE stayed at or below 0.087 in all sixteen cells, against up to 0.404 before calibration. Discrimination is moderate: AUROC was 0.691 pooled and ranged from 0.597 to 0.840 across cells. Calibration cannot change AUROC, so these values describe what agreement itself can separate.

::figure fig_v2_reliability.png | fig:rel | Reliability of the confidence signal on the pooled test items: raw sample agreement and the Platt-calibrated confidence, against the observed accuracy of the worker's answer. Bins with fewer than 20 items are omitted. | 0.48

::table-auto v2:table3_calibration:model,dataset,n,CoT acc %,ECE raw,ECE calibrated,Brier raw,Brier calibrated,AUROC | Calibration of the confidence signal on the test split, by model and benchmark. The Platt map was fitted on the separate calibration split. | tab:conf

## How the decision engine routed items {#sec:routing}

[fig:routing] and [tab:routing] show what the decision engine did with the test items and how accurate the released answer was in each route. It accepted 43.9% of items outright, and those answers were 95.6% correct. Per model, the accuracy of accepted answers ranged from 94.8% to 96.8%. It sent 29.0% of items to the reviewer (84.4% correct after review and any re-solve), asked for a re-solve without review on 8.2% (73.9%), regenerated 16.7% because at most two samples agreed with the worker (59.9%), and flagged 2.3% for a human (66.0%). The routes therefore order items by how likely the final answer is to be right, and the accepted group is reliable enough to release without further checks. For a pipeline that can afford human review of only some outputs, this ordering is the most useful thing the layer provides.

::figure fig_v2_routing.png | fig:routing | Routes chosen by the decision engine on the 2,196 test items: share of items in each route and accuracy of the released answer within it. | 0.48

::table-auto v2:table6_decisions:group,decision,n,share %,final acc % in this bucket:group=ALL | Routes chosen by the decision engine over all test items and accuracy of the released answer in each. | tab:routing

## Selective release {#sec:selective}

The routes use fixed thresholds. A more general question is how well the confidence signal ranks answers, whatever threshold is chosen: if a pipeline can release only its most trustworthy answers and must send the rest to a person, which answers should it release? [fig:selective] and [tab:selective] answer this by ranking the 2,196 test items by a score and releasing the top share.

Ranked by the calibrated confidence of DILS, the worker's answers were 96.9% correct at 25% coverage, 94.7% at 50% and 92.4% at 75%. Self-consistency offers its own score, the share of samples that agree with the majority answer, and ranked by that score its answers were 89.9% correct at all three coverages. The reason is that all five samples agreed on 79% of the items, so the vote share cannot tell these items apart, and their accuracy (89.9%) sets a ceiling on what it can release. Fitting one Platt map per model and benchmark places the same agreement on a common scale, so a unanimous vote from a model that is often wrong on a benchmark ranks below a unanimous vote from one that is rarely wrong. At 50% coverage the gain over the vote share was 4.8 points (95% interval 3.3 to 6.3), and the AURC fell from 0.107 to 0.060, a reduction of 44% (interval 0.036 to 0.059 in absolute terms). The gain held for each model separately: at 50% coverage, released answers were more accurate by 2.7 points for Ultra (95% interval 0.2 to 5.1), 4.9 for Lightning (2.3 to 7.7), 5.3 for MiniMax (1.9 to 8.7) and 5.4 for Step 5 (2.4 to 8.4). Confidence from three samples ranked almost as well (AURC 0.063).

::figure fig_v2_selective.png | fig:selective | Accuracy of the released answers when only the most confident share of the 2,196 test items is released. Calibrated confidence ranks the worker's answer; the raw vote share ranks the self-consistency answer and is flat up to 79% coverage because all five samples agree on those items. | 0.48

::table-auto v2:table10_selective | Selective release on the pooled test items: accuracy (%) of the released answers at 25%, 50%, 75% and 100% coverage, and the area under the risk-coverage curve (AURC, lower is better). Tied scores count at their expected accuracy. | tab:selective

## Ablation {#sec:ablation}

[tab:ablation] replays the same logged outputs through the engines with one part removed or replaced. Removing trust, confidence, verification or the re-solve step, or swapping the default decision and trust calculators for the alternatives built into the engines, changed overall accuracy by at most 0.3 points, and no variant differed significantly from full DILS. Removing verification saved about 0.3 calls per item at no measurable loss. Removing confidence made the engine flag no items at all, and removing trust reduced the flagged share from 2.3% to 0.7%, so these components mainly shape which items are flagged and checked, not the overall accuracy. We read this as further evidence that the strength of DILS lies in routing and not in accuracy gains. [sec:cheaper] tests whether tuned thresholds change this.

::table-auto v2:table4_ablation:variant,n,acc %,vs full (pp),McNemar p vs full,calls/item,tokens/item,flagged %:group=ALL | Ablation over all test items. Each variant replays the same logged outputs with one component removed or replaced. | tab:ablation

## Cost {#sec:cost}

DILS is the most expensive method in the comparison ([tab:cost]). It always pays for the worker answer and five samples, and in addition for a review or a re-solve on about half of the items, for an average of 6.6 calls and 6,075 tokens per item, against 5 calls and 4,355 tokens for self-consistency. With the five samples run in parallel, its estimated latency was 45.8 seconds per item against 21.6 for self-consistency; the high average is driven by Step 5, whose calls are slow. In a setting where only accuracy matters, chain-of-thought gives the same accuracy for one call. The extra cost of DILS buys the routing information of [sec:routing], the selective release of [sec:selective] and the robustness of [sec:heteroresults], and [sec:cheaper] shows that most of it can be removed.

::table-auto v2:table5_cost:method,calls/item,tokens/item,latency s/item,acc %:group=ALL | Cost per item over all test items. Tokens are prompt plus completion as reported by the API; latency assumes that independent samples run in parallel and dependent steps in sequence. | tab:cost

## Tuned thresholds and fewer samples {#sec:cheaper}

Two changes could reduce this cost without new model calls, and [tab:cheaper] reports both. Neither uses the test split for any choice.

The first is to tune the decision thresholds. We searched 248 combinations of the accept threshold (0.55 to 0.90), the verify threshold (0.30 to 0.70) and the risk at which regeneration is forced, on the calibration split only, pooled over models, and kept the most accurate combination, breaking ties by fewer calls. On the test split the tuned thresholds gave 84.1% accuracy at 6.4 calls and 5,880 tokens per item, against 84.0% at 6.6 calls and 6,075 tokens with the defaults. They accept more items outright (62.4% against 43.9%) at a slightly lower accuracy within that route (93.9% against 95.6%). The cheapest setting within half a point of the best on the calibration split gave almost the same result. The defaults were therefore close to the best that this policy can reach, and tuning trades a little routing precision for a little cost.

The second change is to estimate confidence from three samples instead of five. DILS-3 uses the first three of the logged samples, has its own Platt maps fitted on the calibration split in the same way, and falls back to the majority of its three samples when it flags an item; the review and re-solve calls are the same as before. With the default thresholds it reached 84.0% accuracy at 4.6 calls and 4,367 tokens per item; with tuned thresholds, 84.1% at 4.4 calls and 4,183 tokens. Five-sample self-consistency needs 5 calls and 4,355 tokens for 84.1%, and three-sample self-consistency reached 83.7% at 3 calls. DILS-3 thus matches the accuracy of the stronger self-consistency baseline at fewer calls and about the same number of tokens, while keeping the calibrated confidence, the routes and the selective-release behaviour, which self-consistency does not provide. No difference in [tab:cheaper] between DILS and self-consistency was significant.

::table-auto v2:table_cheaper | Tuned thresholds and three-sample confidence on the 2,196 test items. Thresholds were tuned on the calibration split only. Differences are paired against five-sample self-consistency (SC-5), with bootstrap 95% intervals and exact McNemar p-values. | tab:cheaper

## Heterogeneous reviewers {#sec:heteroresults}

[fig:hetero] and [tab:hetero] compare each worker reviewed by itself with the same worker reviewed by a model from another developer, on identical items. For DILS the change was +0.2, -0.2, 0.0 and +0.2 points in the four pairs, and none was significant. The worker-reviewer pipeline changed by +2.4 points when Nemotron Ultra reviewed MiniMax (p = 0.024), by +0.4 and +0.9 points in two further pairs, and by -7.7 points when Nemotron Lightning reviewed Step 5 (p < 0.001).

The reason is visible in how often each reviewer objected. Step 5 judged 2.0% of its own test answers incorrect, but Lightning judged 24.3% of them incorrect (133 items). Of those 133 answers, 113 had in fact been right, and only 63 of Lightning's 132 corrected answers were right, so the worker-reviewer pipeline, which adopts the reviewer's correction, lost accuracy. DILS behaves differently for two reasons: it consults the reviewer only for the items the decision engine sends to VERIFY, and when the reviewer objects, the worker solves the task again and the reviewer's own answer is not used. A harsh or weak reviewer therefore costs DILS some re-solves but very little accuracy, while it can damage a pipeline that trusts the reviewer outright. Mixed-model pipelines often use a smaller, cheaper model as the reviewer, which is the situation in which the plain pipeline lost 7.7 points.

::figure fig_v2_hetero.png | fig:hetero | Change in accuracy when each worker is reviewed by a model from another developer instead of by itself, with paired bootstrap 95% intervals. Labels read "worker ← reviewer". | 0.48

::table-auto v2:table7_hetero:worker,reviewer (hetero),method,n test,homogeneous %,heterogeneous %,diff (pp),95% CI (pp),McNemar p | Homogeneous against heterogeneous review on identical items. Only the reviewer differs; worker answers, samples and re-solves are the same. | tab:hetero

# Earlier Evaluations of the Project {#sec:earlier}

DILS was developed over several months before the study above, and three earlier sets of runs exist in the project repository: development runs of the complete framework, runs on five application domains, and a preliminary benchmark evaluation that formed the first version of this paper. We describe all three here, together with every model they used, because they show how the evaluation protocol of [sec:setup] came about and because a reader of the repository will find their logs. None of their numbers is used as evidence in [sec:results], and the reasons are given for each.

## Development runs of the complete framework

The complete framework of [sec:framework] was exercised on an eight-task development benchmark in July 2026, with three seeds under each of seven model configurations, and every configuration reported 100% success. The runner counted a task as successful whenever the pipeline finished with a success status and never compared the answer with a reference. In addition, the API client then in use answered a failed call with a fixed placeholder that declared the content valid and verified. Of the 7,895 calls attempted, 1,742 were refused for exceeding the rate limit and 1,036 failed at the network level; a fallback registry logged 1,706 failure events, and the response cache from the same period holds 247 entries whose stored answer is the placeholder. A related ablation file records mean latencies below 0.1 seconds per task, which indicates that it was produced in simulation mode. These runs tested that the framework's components connect and run end to end. They say nothing about accuracy.

## Domain runs

The project also ran the framework on five application domains: finance, medicine, law, software engineering and research. Each domain had five tasks written for the project, and each task was run under three or four model suites in which a planner, a researcher, a writer and a verifier shared the work. [tab:roles] lists the role assignments. Every domain had two homogeneous suites, one with Llama 3.2 11B and one with Nemotron 3.5 Lightning in all four roles, and most had a third homogeneous suite with a model chosen for that domain. The heterogeneous suites gave each role to a model from a different developer.

The project's reports from this period state an accuracy of 87.5% for DILS against 37.5% for a baseline on these domains. We do not repeat that claim. The figures appear only as text inside report-generation scripts and are not produced by any log; every task in a domain logged the same confidence value (0.92 for all finance tasks, for example), which shows the value was fixed in code; an audit of the prompts found the expected answers inside them; and the runs passed through a fixed chain of calls that did not invoke the decision layer. With five tasks per domain, the design could not have separated the conditions even without these problems. The domain suites are nonetheless the clearest record of how the framework was meant to be deployed, with specialist roles and mixed developers, and they motivated the heterogeneous experiment of [sec:hetero].

## Preliminary benchmark evaluation

The first version of this paper evaluated a compact prototype of the framework's central loop on the same four public benchmarks, with 20 items per benchmark, through the NVIDIA NIM API on 7 to 9 September 2026. It used three model configurations ([tab:roles]): two homogeneous ones, with Llama 3.2 11B or Nemotron 3.5 Lightning in every role, and a mixed one in which the worker and the checking model came from different developers on HotpotQA and MMLU. The only baseline was a worker followed by a peer reviewer. One cell, Llama 3.2 11B on HotpotQA, was excluded after an audit showed it had not been produced by real model calls: 18 of its 20 baseline answers were the literal string "Incorrect response", and all its records shared one timestamp and identical latencies. Over the remaining 220 paired runs, DILS answered 154 correctly against 139 for the baseline (70.0% against 63.2%). No benchmark-configuration cell was significant on its own, a repeat run showed swings of the same size as the effect, and the prototype's confidence score, built from a constant self-reported value of 0.82 and hand-set logistic parameters, had an expected calibration error of 0.212.

The present study was designed to remove each of these weaknesses. It uses 549 test items per model instead of 20 per benchmark, current models that can still be called, five baselines instead of one, measured and calibrated confidence instead of a constant, the project's own decision engines instead of a simplified copy, and confidence fitted on a calibration split that is never used for reporting. Its result also corrects the preliminary one: the gap of 6.8 points over a worker-reviewer pipeline shrinks to 0.1 points when both are run on the same 2,196 items.

::table tab:roles | Role assignments in every evaluated setting of the project. Only the first two rows contribute results to this paper.
Setting | Tasks | Roles and models
---
This study, homogeneous | GSM8K, HotpotQA, MMLU, HumanEval (914 items) | One model in every role (worker, five samplers, two debaters, reviewer, re-solver), run separately for Nemotron 3.5 Lightning, Nemotron 3 Ultra, MiniMax M3.1 Flash and Step 5 Preview
This study, heterogeneous | Same four benchmarks | As above, but the reviewer is a model from another developer: Lightning reviewed by MiniMax, MiniMax by Ultra, Ultra by Step 5, Step 5 by Lightning
First version, homogeneous | GSM8K, HotpotQA, MMLU, HumanEval (20 items each) | Llama 3.2 11B in all roles; Nemotron 3.5 Lightning in all roles (Llama HotpotQA cell excluded)
First version, mixed | Same four benchmarks | Worker and checker from different developers on HotpotQA and MMLU; only the DILS verifier differed on GSM8K; Llama 3.2 11B in both roles on HumanEval
Domain runs, homogeneous | Finance, medicine, law, software, research (5 tasks each) | Planner, researcher, writer and verifier all Llama 3.2 11B, or all Nemotron 3.5 Lightning; third suite: Muse Glimmer 30B (finance, medicine), Nemotron 3 Nano 30B (law), MiniMax M3 (software)
Domain runs, heterogeneous | Finance | Planner Gemma 4 31B, researcher Muse Glimmer 30B, writer Nemotron 3.5 Lightning, verifier Llama 3.2 11B
Domain runs, heterogeneous | Law, medicine | Planner MiniMax M3, researcher Nemotron 3 Nano 30B, writer Nemotron 3.5 Lightning, verifier Llama 3.2 11B
Domain runs, heterogeneous | Software | Planner MiniMax M3, researcher Llama 3.2 90B, writer Nemotron 3.5 Lightning, verifier Llama 3.2 11B
Domain runs, heterogeneous | Research | Four models from different developers; the per-role assignment is not recorded in the logs
::end

## Models used across the project

Across all of this work the project called 22 hosted language models, not counting the candidates that failed a single test call during model selection ([sec:setup]). [tab:inventory] lists them by where they were used. Four models produced the results of this paper. Two more produced the preliminary results, which this study supersedes. The remaining models were called during development, in the domain runs, or only in short tests, and none of their outputs was checked against reference answers in a way that could support a claim.

::table tab:inventory | Every hosted language model called by the project, grouped by use, and whether its outputs are reported as results.
Use | Models | Reported as results
---
This study | Nemotron 3.5 Lightning 30B-A3B, Nemotron 3 Ultra 550B-A55B, MiniMax M3.1 Flash, Step 5 Preview | Yes ([sec:results])
This study, replaced | Mistral Large 4 (retired by the provider during the run); Inkling 2 Small (refused after 211 items) | No
First version | Llama 3.2 11B Vision Instruct, Nemotron 3.5 Lightning 30B-A3B | Superseded ([sec:earlier])
Development runs | Llama 3.1 8B, Mistral Nemotron, Step 3.5 Flash, GPT-OSS 120B, Nemotron 3 Ultra, Gemma 2 2B, Mistral Large 3, Llama 3.2 1B | No: answers were never checked
Domain runs | Muse Glimmer 30B, MiniMax M3, Nemotron 3 Nano 30B, Gemma 4 31B, Llama 3.2 90B Vision (with Llama 3.2 11B and Nemotron 3.5 Lightning) | No: see above
Call logs only | DeepSeek V4 Flash, Nemotron Nano 9B v2, Step 3.7 Flash | No: no task results
::end

# Discussion {#sec:discussion}

On 2,196 paired items, a decision layer of this kind did not make the pipeline more accurate than strong and simple alternatives. Chain-of-thought prompting already closed most of the gap to a single answer, and self-consistency, debate, a reviewer and DILS all ended within half a point of it. The 9.8-point gain over a single answer is real, but every method that reasons step by step shares it, so it should not be credited to DILS.

DILS adds two things that the other methods lack. The decision engine sorted items into routes whose accuracy ranged from 59.9% to 95.6%, and the accepted route, which covered 43.9% of items, was reliable enough to release without further checks. A pipeline that has to decide which outputs a person should look at can use this directly, for example by sending only the flagged and regenerated items for review. The calibrated confidence makes that decision quantitative: after one Platt fit per model and benchmark on 40% of the data, the predicted probability of being right matched the observed rate closely. The second addition is stability. The reviewer is consulted only when the engine is unsure, and an objection leads to a fresh attempt by the worker, so a reviewer that is too harsh or simply wrong does little harm. A plain worker-reviewer pipeline lost 7.7 points in exactly that situation.

The clearest gain is in selective release. A pipeline that can afford human review for only part of its output needs a score that ranks its answers, and the vote share of self-consistency is a poor one: it is unanimous on four items in five, and the items it calls unanimous are still wrong about one time in ten. The calibrated confidence of DILS is built from the same agreement but placed on a common scale for each model and benchmark, and at half coverage its released answers were 4.8 points more accurate. For an application that must decide which answers a person checks, this is the result that matters most.

In its default form DILS uses about a third more calls than self-consistency, mainly because it always draws five samples. That cost is not essential. With three samples and its own calibration, DILS kept the same accuracy at fewer calls than five-sample self-consistency and ranked answers almost as well, and thresholds tuned on the calibration split saved a little more. Token log-probabilities, where a provider exposes them, could reduce the cost further.

The preliminary evaluation ([sec:earlier]) reported a 6.8-point advantage over a worker-reviewer pipeline from 220 runs, of the same size as the run-to-run variation it also reported; with 2,196 items per method and five baselines, the difference between DILS and the same kind of pipeline is 0.1 points. The development runs that preceded it scored 100% because a failed call returned a well-formed placeholder and success meant only that the pipeline finished. Scoring every answer against a reference, logging and counting failed calls, and producing every table from the raw logs with one script are what made the present results trustworthy, and we recommend the same practice to anyone evaluating agent pipelines on hosted models, whose catalogues and limits can change during a study, as ours did twice.

# Limitations and Threats to Validity {#sec:limits}

**Scope of the evaluation.** Each benchmark item is a single task for a single worker role. The planner, scheduler, communication manager and failure attribution of the complete framework were not exercised, and the paper makes no empirical claim about them.

**Model availability.** Mistral Large 4 was retired by the provider during the first full run and Inkling 2 Small became unavailable after 211 of its items; both were replaced and neither contributes results. The four models used are served by one provider, and their versions may change or disappear, which limits exact reproduction. All logs, including every prompt and response, are released for that reason.

**Output-budget rule.** The rule that re-requests empty or cut-off answers with a larger budget was added after the main run, once we saw that Step 5 often used its whole budget on reasoning. It was applied uniformly and decided only by the output, and results without it are kept, but it is a protocol change made after seeing data. Without it, Step 5's DILS accuracy was markedly lower because more of its re-solve answers were empty.

**Reasoning settings.** Hidden reasoning was switched off for three models and left at its default for Step 5, which supports no switch. Comparisons between methods are made within each model and are not affected, but comparisons between models are.

**Benchmark size and choice.** With 549 test items per model, differences of about two points within a model are at the edge of what the study can detect. HotpotQA is scored by exact match, which counts some correct but differently worded answers as wrong for every method alike.

**Defaults and tuning.** The main results use the repository defaults of the trust and decision engines. Thresholds tuned on the calibration split changed accuracy by 0.1 points, but the search covered only three thresholds of one policy, pooled over models, and other policies or per-model tuning could behave differently. The selective-release and three-sample analyses were added after the main results had been seen; they replay the same logged outputs and make no new model calls.

**Heterogeneous design.** Only the review step was made heterogeneous, in four fixed pairs. The cross-model debate was not run, to limit calls to the two models that the provider throttled most, and one test item is missing from one pair.

**Latency.** Latency figures are computed from logged call times under the assumption that independent calls run in parallel; they are estimates of an ideal schedule, not measured wall time, and they depend on provider load.

# Conclusion {#sec:conclusion}

We presented DILS, a decision intelligence layer that supervises the outputs of agents in a multi-agent LLM pipeline through role-level trust, a calibrated confidence score and a decision engine that accepts, reviews, re-solves or flags each answer. On 2,196 held-out items from GSM8K, HotpotQA, MMLU and HumanEval, answered by four current models from three developers, DILS was 9.8 points more accurate than a single answer and level with chain-of-thought, self-consistency, debate and a worker-reviewer pipeline. Its contribution lies in what those methods do not provide: a confidence signal that is well calibrated after a simple fit, routes that separate reliable answers (95.6% correct) from doubtful ones, a ranking that releases half of the answers at 94.7% accuracy where the vote of self-consistency reaches 89.9%, and accuracy that barely moves when the reviewer is replaced by a model from another developer, where a plain reviewer pipeline moved by up to 7.7 points. With three samples, DILS needs fewer calls than self-consistency for the same accuracy. An evaluation of the full planning, communication and attribution framework on multi-step tasks is the main next step.

@section-unnumbered Declarations

**Supplementary material.** A detailed flowchart of the complete project, covering the user interfaces, orchestration, every decision-layer module, memory, model access and the evaluation pipeline, is provided as Online Resource 1 and in the repository (folder paper/architecture).

**Data and code availability.** The benchmark samples and splits, every logged model call (prompt, response, token counts, latency and served model), the per-item records, the analysis scripts that produce every table and figure in this paper, and the byte-identical copies of the trust and decision engines with their hash manifest are publicly available at https://github.com/SettyBhavithav/Decision-Inteligence-Layer-For-Multiple-LLMS, together with the complete framework source code.

**Author contributions.** Setty Bhavithav led the project. He conceived the DILS framework and its architecture, designed and implemented the trust and decision mechanisms, integrated the system, designed the evaluation, performed the statistical analysis and wrote the manuscript. Pole Umesh Reddy developed the domain agents, the verification and debate workflows and the communication between agents. Kudupudi Sriharshini prepared the benchmark scenarios and ground-truth protocols and ran the comparative trials. Mamillapalli Srujana developed the calibration methods, analysed the failure modes and produced the figures. Chaitanya Bathina supervised the work and reviewed the manuscript. All authors read and approved the final manuscript.

**Conflicts of interest.** The authors declare that they have no conflicts of interest.

**Funding.** The authors declare that no funding was received for this work.
