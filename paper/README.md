# DILS journal paper, version 2 (large-scale evaluation)

This folder holds the rewritten paper built on the `dils_v2_q1` study. The first paper, in `journal_paper`, has not been changed.

| File | What it is |
|---|---|
| `DILS_Journal_Paper_v2.docx` | The paper in Word format |
| `DILS_Journal_Paper_v2.pdf` | PDF made from the Word file |
| `DILS_Journal_Paper_v2_LaTeX.zip` | Overleaf-ready LaTeX source (IEEEtran journal class, references, figures) |
| `source/paper.md` | Master text. Edit this, then rebuild |
| `data/tables/*.csv` | Result tables copied from `dils_v2_q1/results/tables`. Every table in the paper is read from these files |
| `analysis/make_figures_v2.py` | Draws the five result figures from the `dils_v2_q1` results |
| `analysis/make_table_cheaper.py` | Joins the tuning and three-sample tables into Table IX |
| `architecture/` | Figure 1 (compact overview, `architecture_compact.py`) and the detailed project flowchart for the supplementary material (`architecture_flow.dot`, rendered to PNG, PDF and SVG with Graphviz) |
| `CHECK_BEFORE_SUBMITTING.md` | What you must confirm or fill in before you submit |

## What changed from version 1

- The evaluation now uses 2,196 held-out test items per method (four models from three developers, four benchmarks) instead of 220 runs on two models.
- DILS is compared with five baselines on identical model outputs, with paired tests, calibration, routing, ablation, cost and a heterogeneous-reviewer experiment.
- The framework description (Section III) is kept. The prototype section is replaced by an exact description of the evaluated engines (Section IV).
- The main claim changed to match the data: DILS matches strong baselines in accuracy, and its contribution is calibrated confidence, reliable routing and robustness to the reviewer.
- 17 Dec 2026: new title; selective release (Section VI-D), tuned thresholds and three-sample confidence (Section VI-G); new compact Figure 1; note on the two candidate models that answered but were not chosen.

## Rebuild after editing `source/paper.md`

Run from the `journal_paper_v2` folder:

```
python source/build_paper.py .
node source/build_docx.js . DILS_Journal_Paper_v2.docx        (needs: npm install docx)
```

`build_paper.py` writes `latex/main.tex` and `build/doc_model.json`. To make the PDF, open the Word file and save it as PDF, or compile the LaTeX zip on Overleaf. Overleaf has the IEEEtran class built in.
