# Check before submitting

## You must fill in
1. **Declarations** are filled in (repository link, author contributions, conflicts of interest, funding). The "Use of AI tools" statement was removed at the authors' request; check the target journal's policy on disclosing AI assistance before submitting.
2. **Corresponding author.** The equal-contribution note was removed. Most journals need one corresponding author; Setty Bhavithav is the natural choice as first author.
3. **Journal template.** The LaTeX uses the IEEE journal class. For Springer (Applied Intelligence, Neural Computing and Applications) or Elsevier journals, move the text into their template. The content stays the same.

## Before you share the code
4. **Remove the old API keys.** They are still written in plain text in some files of the original project (for example `Datasets of previouspaper/agents/real_llm_client.py` and `agents/base_agent.py`). Rotate them and delete them before publishing anything on GitHub.
5. **Do not publish `dils_v2_q1/.env`.** It holds your four current NVIDIA keys. Upload `.env.example` only.

## Please read and confirm
6. **The main claim.** The paper says plainly that DILS does not beat self-consistency, debate or a reviewer on accuracy. Its contribution is knowing which answers to release: calibrated confidence, routing (accepted answers 95.6% correct), selective release (94.7% against 89.9% at half coverage, Section VI-D) and robustness to the reviewer. The title now says this ("Knowing Which Answers to Release"). Make sure your advisor agrees with this framing.
7. **The output-budget rule** (Section V-D) was added after the main run, to stop Step 5's empty answers from counting as reasoning errors. It is disclosed, and the results without it are kept in `dils_v2_q1/archive/results_before_budget_retry`.
8. **Replaced models.** Mistral Large 4 (retired by NVIDIA) and Inkling 2 Small (blocked) were replaced. The paper says so in Sections V-B and IX.
9. **Earlier work (Section VII).** The paper now describes version 1 (220 runs, 70.0% against 63.2%), the development runs, the five domain runs with their role assignments, and all 22 models the project called (Tables IX and X), and explains why none of them is used as evidence. It does not repeat the old 87.5% against 37.5% domain claim, because no log produces it. If version 1 was ever shared or submitted anywhere, tell the journal.
11. **Analyses added after the main results (Sections VI-D and VI-G).** Threshold tuning, the three-sample version and selective release replay the same logged outputs with no new model calls, and the tuning used the calibration split only. The Limitations section says they were added after the main results were seen.
12. **Supplementary file.** The paper refers to a detailed flowchart as "Online Resource 1". Upload `architecture/DILS_architecture_flowchart.pdf` as supplementary material when you submit.
10. **Unit tests.** Section III-G says the project has 99 unit tests that were not re-run. Run them (or remove the sentence) before submission.

## Numbers
- Every table is read directly from `data/tables/*.csv`, which `dils_v2_q1/analysis/build_tables.py`, `build_hetero.py`, `extra_analyses.py` and `selective_bootstrap.py` compute from the raw logs (`analysis/make_table_cheaper.py` joins two of them into Table IX).
- Every decimal number in the Results section and the abstract was checked automatically against these tables.
