# DILS v2: journal-grade evaluation

This folder is a self-contained re-evaluation of DILS for a Q1/Q2 journal. It does not
change any file outside this folder. Data and the DILS engines were copied in; the
original project still runs exactly as before.

## What is new compared with the earlier results

| Earlier evaluation | This study |
|---|---|
| 20 items per benchmark, 2 models | GSM8K 250, HotpotQA 250, MMLU 250, HumanEval 164 (all of it), on 4 current models (Nemotron 3.5 Lightning 30B, Mistral Large 4, MiniMax M3.1 Flash, Nemotron 3 Ultra) |
| Hardcoded confidence (0.82 / 0.92) | Confidence from self-consistency (agreement of 5 samples), Platt-calibrated on a separate 40% calibration split; ECE, Brier and AUROC reported on the 60% test split |
| Trust and decisions partly simulated | Every item goes through the project's real `TrustEngine` and `DecisionEngine` (byte-identical copies in `vendor/`, SHA-256 manifest) |
| One baseline | Single model, chain-of-thought, self-consistency, multi-agent debate, worker-reviewer, all on the same model and items |
| Simulated ablation | Real ablation: no trust, no confidence, no verification, no retry, plus the engine's own alternative decision and trust calculators |
| No cost data | Calls, prompt + completion tokens and latency per item, from the API's own usage fields |
| No paired tests | Exact McNemar, paired bootstrap 95% CIs, Wilson CIs, Holm correction |
| Hand-written tables | `analysis/build_tables.py` rebuilds every table from the raw logs |

## Models (checked against the live NVIDIA NIM catalogue on 2026-12-14)

| Short name | NVIDIA NIM id | OpenRouter backup (same model) |
|---|---|---|
| nemotron-3.5-lightning-30b | nvidia/nemotron-3.5-lightning-30b-a3b | nvidia/nemotron-3.5-lightning |
| mistral-large-4 | mistralai/mistral-large-4-1t-a52b | mistralai/mistral-large-4-0 |
| minimax-m3.1-flash | minimaxai/minimax-m3.1-flash | minimax/minimax-m3.1-flash |
| nemotron-3-ultra | nvidia/nemotron-3-ultra-550b-a55b | nvidia/nemotron-3-ultra-550b-a55b |

Dropped after live test calls on 2026-12-14: Gemma 3 12B and Gemma 3 4B (404, not served on NIM
although listed), GLM 5.3 Flash (timed out after 120 s), Kimi K3.1 Pro (503, queue full).

Listing in the catalogue is not proof that a key can call a model. `src/llm.py` has a
`probe()` that makes one tiny live call; the pilot runs it first. The backup provider is
only ever the same model, so a fallback cannot change what is measured. Every logged
call records the provider and the model id the server says it served.

## How each item is run (11 calls per model per item)

| Call | Setting | Used by |
|---|---|---|
| direct | T=0, answer only | single-model baseline |
| cot | T=0, step by step | CoT baseline, DILS worker |
| sc1..sc5 | T=0.7 | self-consistency baseline, DILS confidence |
| debate_a, debate_b | T=0, each of sc1/sc2 sees the other and revises | debate baseline |
| review | T=0, the model checks the cot answer | worker-reviewer baseline, DILS VERIFY |
| retry | T=0, solve again after a flag | DILS RETRY / REGENERATE |

`review` and `retry` are run for every item so the ablations replay identical outputs.
Each method is charged only for the calls its own policy uses.

### DILS policy (src/dils.py)
1. Worker answer = `cot`. Confidence = calibrated agreement of `sc1..sc5` with it; risk = 1 - agreement.
2. `DecisionEngine("proposed").evaluate_decision(trust, confidence, risk)` picks a route.
3. ACCEPT keeps the worker answer. VERIFY runs the reviewer; if it says INCORRECT, the retry answer is used.
   RETRY / REGENERATE uses the retry answer. REJECT / ESCALATE falls back to the self-consistency majority and is counted as flagged.
4. `TrustEngine("proposed").update_trust` is updated after every item from the system's own signals
   (agreement, reviewer verdict). Ground truth is never used inside the policy.
5. Per model, calibration items run first (trust warm-up, not reported), then test items, mixed across datasets in a fixed seeded order.

## Run it

```
copy .env.example .env      # then paste your NVIDIA key(s) into .env
..\.venv\Scripts\python.exe src\collect.py --estimate             # call volume, no calls
..\.venv\Scripts\python.exe src\collect.py --limit 3              # pilot: 3 items x 4 datasets x 4 models
..\.venv\Scripts\python.exe src\collect.py                        # full run (resumable, cached)
..\.venv\Scripts\python.exe analysis\build_tables.py              # all tables -> results\tables
```

Calls are cached in `logs/calls/<model>.jsonl` (full prompt, response, tokens, latency,
provider). Re-running never pays twice, so a stopped run can be restarted. A call that
fails after all retries is logged in `<model>.errors.jsonl` and scored as wrong.

## Rules this study keeps
* Keys come from `.env` only. None are in the code.
* No result is typed by hand. If a table is not produced by `build_tables.py`, it is not a result.
* Calibrators are fitted on the calibration split only; all reported numbers are from the test split.
* DILS pays for its 5 confidence samples, so it must be compared with self-consistency at similar cost (Table 5), not only with single-call baselines.
* Failed calls, unparseable answers and flagged items are counted, not dropped.

## Files
* `data/prepare_data.py` builds `data/*.jsonl` (seed 2026; 40/60 calibration/test split). `data/raw/` holds the downloaded parquet files (git-ignored).
* `src/llm.py` client, cache and logging. `src/tasks.py` prompts, extraction, scoring. `src/collect.py` runs the calls. `src/dils.py` replays the logs through the real engines.
* `analysis/build_tables.py` tables 1-6 and `results/summary.json`.
* `vendor/` byte-identical copies of `decision_layer/trust_engine` and `decision_layer/decision_engine`, plus a stub LLM client so the engines' explanation text uses their built-in template instead of an extra API call.

## Pilot history
* Pilot 1 (2026-12-14, 14:25-14:43): invalid, hidden reasoning emptied about 1 answer in 5. Archived in `archive/pilot_v1_reasoning_on`.
* Pilot 2 (2026-12-14, 14:52-15:12): no empty answers; answer extraction checked by hand on every wrong answer.
  Two problems: no call finished between 14:54 and 15:07 (cause unknown; possibly the laptop slept or the
  network dropped), then a burst of about 190 calls in one minute exceeded the 4-key limit and MiniMax got
  39 refusals (429), scored as wrong.
* Fix (2026-12-15): `src/llm.py` now holds each key to `NVIDIA_RPM_PER_KEY` requests per minute (default 35),
  waits 20-40 s after a 429, allows 10 attempts per call, and logs every failed attempt to
  `logs/attempts.jsonl` for diagnosis. `collect.py` prints time and minutes left. Previous code is in
  `archive/src_before_ratelimit`. Cached calls are unaffected (the cache key did not change).
* 2026-12-16 00:40: NVIDIA retired Mistral Large 4 on 2026-12-15 09:00 UTC ("410 Gone: reached its end of life").
  From 23:21 every Mistral call failed and was retried 10 times, which slowed the full run to about 1 item a
  minute. Fix: `llm.py` treats 410 as permanent (no retries); `collect.py` now runs 3 models (Nemotron 3.5
  Lightning 30B, MiniMax M3.1 Flash, Nemotron 3 Ultra). Mistral's 12 pilot items moved to
  `archive/mistral_large_4_retired` so the tables do not include a model with 12 items. A replacement 4th model
  can be added later; the cache means the other three never need rerunning.
* 2026-12-16 01:15: 4th model chosen from live test calls: **Inkling 2 Small** (`thinkingmachines/inkling-2-small`).
  Also answered: Step 5 Preview (16 s, preview release), Inkling 2 Mini, Nemotron 3.5 Super VL 120B (a third NVIDIA
  model). Failed: Kimi K3.1 Pro and GLM 5.3 Flash (404), Mistral Medium 3.5 / Small 4 / Large 3 and Gemma 4 31B (410).
* 2026-12-16 02:15: NVIDIA throttles MiniMax M3.1 Flash far below the account limit (4,267 refusals in 45 min, about
  13 successful calls/min; 194 calls failed after 10 attempts). Because jobs ran in one shared queue, every worker
  ended up waiting on MiniMax and the other models stood idle. Fix: each model now has its own lane
  (`--workers` = items in flight per model, default 6); MiniMax and Inkling are capped at 6 and 8 calls in flight;
  a 429 no longer uses up one of the 10 attempts (up to 60 waits of 15-30 s). The log prints per-model progress
  every 100 items. Tested offline with a fake client. Previous code: `archive/src_before_per_model_lanes`.

## Heterogeneous extension (src/collect_hetero.py, run_hetero.bat)
A different model reviews each worker model's chain-of-thought answer, with the same review prompt as the
homogeneous study; worker answers, self-consistency samples and retries are reused from the main run, so the
only difference between homogeneous and heterogeneous DILS is the reviewer. Pairs (worker <- reviewer):
Lightning <- MiniMax, MiniMax <- Ultra, Ultra <- Inkling, Inkling <- Lightning (every pair crosses companies).
The script reads worker answers from the cache, never calls the worker, uses 20 req/min per key so it can run
alongside the main run, and starts the MiniMax/Inkling-as-reviewer pairs only after the main run prints
"ALL FINISHED". Output: logs/hetero/<worker>__<reviewer>.jsonl. Tested offline with a fake reviewer on 2026-12-16.
The cross-model debate was left out to avoid about 1,800 extra calls on the two throttled models.
* 2026-12-16 04:20: Inkling 2 Small was limited by our own cap (8 in flight x ~27 s per call = about 7 calls/min)
  and had no 429s, so its cap is now 24 and its timeout 300 s (about 6% of calls had hit 180 s). Inkling ran with
  its default reasoning effort; 10 of 1,063 calls (0.9%) came back empty or cut at 4,096 tokens and are scored wrong.
* 2026-12-16 09:50: Inkling 2 Small blocked by NVIDIA (all calls 429 from 06:08, all keys; still blocked at 09:39)
  after 211/914 items. Replaced by **Step 5 Preview** (`stepfun-ai/step-5-preview`, StepFun): pilot 132 calls,
  0 refusals, 0 empty, median 20 s per call (it reasons by default). Inkling's partial items moved to
  `archive/inkling_2_small_blocked` (its call logs stay in logs/calls). Heterogeneous pairs updated:
  Ultra <- Step 5, Step 5 <- Lightning; only MiniMax-as-reviewer still waits for the main run to finish.
* 2026-12-16 17:45: after the full run, 547 Step 5 calls (5.4%; 115 of 914 retries) and under 1% of the other
  models' calls had come back empty or cut off at 4,096 tokens because the model spent the budget reasoning.
  Rule added for every model and call (decided by the output only, never by correctness): an empty or cut-off
  answer is requested once more with a 16,384-token budget; both calls are logged and their tokens/latency
  charged to the method. Results before this rule are kept in archive/results_before_budget_retry.
* 2026-12-16 18:35: timeouts raised (300 s default, 900 s for 16k re-asks; Step 5 often reasons for minutes on
  re-asks and 55 of them had been cut at 180 s and restarted). Step 5 may have 40 calls in flight (not throttled).
* 2026-12-16 19:12: items in flight per model raised 6 -> 24 (Step 5 re-asked items take ~6 min each; per-model call caps still apply).
* 2026-12-16 22:35: 16k re-asks limited to 3 attempts (the server dropped connections on Step 5 answers that took more than ~4.5 min; some calls had failed 8 times). A re-ask that still fails leaves the original empty/cut-off answer in place, scored as wrong; the number of such cases is reported.
