# Legacy: earlier phases of the DILS project

This folder keeps everything produced before the large-scale evaluation in [`../study`](../study),
exactly as it was, so the history of the project is complete and auditable.

| Folder | Contents |
|---|---|
| `paper_v1/` | First version of the paper (compact prototype, 4 benchmarks × 20 items, 2 models, 1 baseline), its build scripts, and earlier drafts and summaries |
| `previous_paper_code_and_data/` | Code, prompts and data of the first-version evaluation |
| `domain_runs/` | Domain suites (finance, medicine, law, software, research) and the real-life evaluation runs |
| `experiment_runs/` | Development benchmark results, ablations, interactive visualisations (HTML) and run summaries |
| `audits/` | Audit and finalisation reports written during development |
| `reports/` | Phase documents, Markdown reports, thesis deliverables and publication packages |
| `presentations/` | Review-stage and defense presentations |
| `scripts/` | Helper scripts that generated the phase documents |
| `scratch/` | Model-availability checks and one-off experiments |

## Important: how to read the numbers in this folder

The results here come from development runs and are **superseded** by the study in `../study`.
Section VII of the paper explains why they are not used as evidence: the development runner
counted a task as successful whenever the pipeline finished (answers were not compared with a
reference), a failed API call returned a placeholder marked as valid, the domain runs used a
fixed confidence value and did not invoke the decision layer, and the first version had only
20 items per benchmark. Claims such as "87.5% vs 37.5%" in older reports are not supported by
any log and should not be cited.

## Removed before publishing

- API keys that were hard-coded in some scripts were replaced by environment-variable lookups
  (`NVIDIA_API_KEY_1`, `OPENROUTER_API_KEY_1`, ...). Supply your own keys to run them.
- Local SQLite databases (`*.db`) and Python caches are not included; they are recreated on first run.
- Third-party research papers (PDFs) collected during the literature review are not redistributed
  for copyright reasons; they are cited in the paper's reference list.
