# Things you must check before submitting the DILS paper

Nothing outside this `journal_paper` folder was changed. Every result in the paper was recomputed from the per-task logs in `Datasets of previouspaper/results/real_external_validation/` by `analysis/compute_results.py`, and `analysis/fact_check.py` confirms that all 54 checked statements in the prose match it (44 results, plus 10 project facts gathered by `analysis/project_facts.py`).

## 1. Fill in the placeholders
- Authors are now filled in from your image (four B.Tech. students and Dr. Chaitanya Bathina as Faculty Advisor). I read the * after the student names as "equal contribution" and added that footnote; change it if it means something else (for example, corresponding author).
- Choose a corresponding author if the journal asks for one.
- Declarations section: repository link, use of AI tools, author contributions, conflicts of interest, funding.
- Choose the target journal and reformat if it does not use the IEEE style (the LaTeX uses `IEEEtran`; the Word file is a single-column IEEE-like layout).

## 2. Decisions I made that you should agree with
- **One cell was excluded: Llama-11B on HotpotQA.** Its 40 records look fabricated: 18 baseline answers are the string "Incorrect response", every record has the same latency (25.0 s baseline, 28.0 s DILS), round token counts, and one shared timestamp. The archived checkpoint holds only 2 real tasks. This changes the HotpotQA totals from the earlier "29 vs 21" to 24 vs 19 over two configurations, and the overall run count from 240 to 220. If you have the genuine run, it can be added back.
- **Not used in the paper:** the 80-run domain evaluation (87.5% vs 37.5%, ECE 0.05, p = 0.0044), the simulated ablation table, and any hand-typed figures. The hardcoded confidence values (0.82 / 0.92) are described honestly as fixed constants, and the resulting poor calibration is reported.
- **The pooled p = 0.008** is reported but clearly labelled as descriptive, because the same tasks appear in up to three configurations. No single cell is significant.

## 2b. What the full-project scan added (14 Dec 2026)
- **Section III, The DILS Framework**, now describes the whole system in the repository: planner, scheduler, specialist agents, and the five decision-layer modules (trust engine, confidence estimator, decision engine, communication manager, failure attribution), with their rules and parameters taken from the code. `analysis/project_facts.py` confirms every parameter quoted there by searching the source files.
- **Fig. 1** is a new diagram of the full framework. **Table I** lists how the evaluated prototype differs from it. The earlier prototype description is now Section IV.
- **Section V-E** now explains why the development runs are not used: completion-based scoring, plus a fallback placeholder answer served on failed API calls (1,706 failure events logged, 247 cached placeholder "answers"). The Discussion turns this into a recommendation.
- **Not added, on purpose:** the domain results, the 87.5%/37.5% and ECE 0.05 claims, the "88.46% recovery" claim, the 58.4% token-overhead claim and the stored ablation table (simulation-mode latencies under 0.1 s). None is backed by reference-checked answers.

## 3. Facts only you can confirm
- **Framework description.** Section III is written from the current code in `workflows/graph.py` and `decision_layer/`. Many of those files are modified relative to the last git commit. If you change the code again, re-run `analysis/project_facts.py` and update Section III.
- **Unit tests.** The paper says the repository has 99 test functions in 19 files and explicitly does not claim they pass. If you run them and they pass, you can add that.
- **The fallback client.** The code that served the placeholder answers in July is no longer in the repository; the evidence is the quarantined registry and cache in `experiments/quarantine_pre_hardening_data/`. Confirm this description matches what happened.
- **MMLU sample source.** The project has no download/provenance record for the 20 MMLU questions (the other benchmarks have SHA-256 hashes). Confirm they come from the official MMLU test set and say so.
- **GSM8K baseline reviewer model.** The GSM8K baseline logs do not record which reviewer model was used. Confirm it matched the worker (homogeneous suites) and say what it was for the Mixed suite.
- **Model names.** The paper names `meta/llama-3.2-11b-vision-instruct` and `nvidia/nemotron-3.5-lightning-30b-a3b` exactly as in the logs. The project README says the Mixed suite used MiniMax-M3 and NemoGuard, but the logs show only Llama-11B and Nemotron-30B, so the paper follows the logs.
- **Run dates.** Taken from log timestamps: 7 to 9 September 2026 (UTC).
- **Mode difference.** The logs show DILS supervised the baseline's answer on HumanEval and MMLU but generated its own first answer on GSM8K and HotpotQA (older runner). The paper discloses this. If you can rerun GSM8K and HotpotQA with the newer runner, the results would be cleaner.

## 4. References
All 34 references were checked against OpenAlex (and arXiv for GSM8K) on 14 Dec 2026; DOIs are in `latex/references.bib` and `latex/citation_map.json`. Two older items have no DOI and were confirmed by title search only: Platt (1999) and Jøsang and Ismail (2002). Glance over author spellings once in the final PDF.

## 5. Compile the LaTeX
No LaTeX installation was available on this computer, so `latex/main.tex` has not been compiled. It passed static checks (balanced braces and environments, ASCII only). Upload the `latex` folder (or `DILS_Journal_Paper_LaTeX.zip`) to Overleaf and compile with pdfLaTeX + BibTeX. The Word file was rendered and checked (18 pages, about 8,700 words).

## 6. Honest weaknesses a reviewer will raise (already stated in the paper)
Small samples (20 tasks per cell), mixed execution protocols, an oracle trust signal, an uncalibrated confidence score, unequal tool access on HumanEval, incomplete cost logging, one simple baseline and no real-call ablation. The strongest fix is a rerun at about 200 tasks per benchmark with a measured confidence (self-consistency) through one protocol.

## 7. Plagiarism and AI checks
The text was written from scratch for this paper, not copied from the sources, and edited with your humanizer skill. Still run your institution's similarity checker before submitting, and declare AI assistance if the journal asks for it.
