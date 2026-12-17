# DILS framework

The complete Decision Intelligence Layer system: a multi-agent pipeline (planner, scheduler and
specialist agents) supervised by the five DILS modules. See the [main README](../README.md) for the
overview and results, and [`../paper/architecture/`](../paper/architecture/) for the full flowchart.

## Layout

| Path | What it is |
|---|---|
| `workflows/graph.py` | Orchestrator: plan → schedule → run agent → calibrate → decide → verify / retry → aggregate |
| `agents/` | Planner, dynamic scheduler and the research, writing, citation, reviewer and verification agents |
| `decision_layer/` | Trust, confidence, decision, communication-manager and failure-attribution engines |
| `memory/`, `database/` | Short-term and long-term memory, aggregator, SQLite store (conversations, subtasks, trust history, failures) |
| `backend/app.py` | FastAPI service: `/api/health`, `/api/query`, `/api/trust`, `/api/evaluation`, `/api/evaluate` |
| `app/main.py` | Streamlit dashboard: run tasks, follow trust trajectories, batch experiments |
| `domains/` | Domain agents for finance, law, medicine, software and research |
| `trust_collaboration/` | Compact prototype of the central loop (used for the first version of the paper) |
| `evaluation/`, `experiments/`, `baselines/` | Development benchmark runner, ablations and AutoGen / MetaGPT baselines |
| `tests/` | Unit tests (`pytest`) |
| `config/model_config.json` | Which model serves which role |

## Run

```bash
pip install -r requirements.txt
cp .env.example .env            # add your own keys, or set USE_SIMULATION=true
streamlit run app/main.py       # http://localhost:8501
uvicorn backend.app:app --port 8000
pytest                          # unit tests
docker compose up --build       # Redis + API + dashboard
```

Run all commands from this folder; the packages (`agents`, `decision_layer`, ...) are imported from here.
No API keys are stored in the code: every key is read from the environment.
