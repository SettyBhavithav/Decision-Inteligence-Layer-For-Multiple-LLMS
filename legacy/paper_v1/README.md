# DILS journal paper

| File | What it is |
|---|---|
| `DILS_Journal_Paper.docx` | The paper in Word format |
| `DILS_Journal_Paper_LaTeX.zip` | Overleaf-ready LaTeX source (main.tex, references.bib, figures) |
| `latex/` | The same LaTeX source, unzipped |
| `source/paper.md` | Master text. Edit this, then rebuild |
| `CHECK_BEFORE_SUBMITTING.md` | What you must confirm or fill in |
| `analysis/compute_results.py` | Recomputes every result from the raw per-task logs (read-only on the project) |
| `analysis/project_facts.py` | Reads framework parameters, test counts and development-run telemetry from the project (read-only) |
| `MODELS_AUDIT.md` | Every model the project called, and which have usable results |
| `analysis/fact_check.py` | Confirms each number in the prose matches the recomputed results |
| `analysis/make_figures.py` | Draws the figures from the recomputed results |
| `analysis/output/results.json` | All recomputed results |

## Rebuild after editing `source/paper.md`

Run from the project root (`Final Year Project`):

```
python -B journal_paper/analysis/compute_results.py "<project root>"
python -B journal_paper/analysis/project_facts.py "<project root>"
python journal_paper/analysis/make_figures.py "<project root>"        (needs matplotlib)
python -B journal_paper/analysis/fact_check.py journal_paper
python -B journal_paper/source/build_paper.py journal_paper
node journal_paper/source/build_docx.js journal_paper journal_paper/DILS_Journal_Paper.docx   (needs: npm install docx)
```

Tables in the paper are generated from `results.json`, so they cannot drift from the data.
