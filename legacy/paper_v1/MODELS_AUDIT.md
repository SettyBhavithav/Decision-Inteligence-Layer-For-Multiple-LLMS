# Which models the project used, and which have usable results

I scanned every file in the project for hosted model IDs. I counted 18 language models that were actually called or attempted, plus one more (Ministral 14B) that was configured but never shows a request. No file in the project says "14 models".

## A. Evaluated against ground truth (these are in the paper)

Source: `Datasets of previouspaper/results/real_external_validation/` (GSM8K, HotpotQA, HumanEval, MMLU; answers scored against reference answers and unit tests)

| # | Model ID |
|---|---|
| 1 | meta/llama-3.2-11b-vision-instruct |
| 2 | nvidia/nemotron-3.5-lightning-30b-a3b |

## B. Real API calls, but no answer checking (eight-task development benchmark)

Source: `real_life_evaluation/results/` (checkpoint.json, API_HEALTH_REPORT.md). `runner.py` marks a task successful when the pipeline returns status "success"; it never compares the answer with a reference. Every real config scored 100%, and the ANOVA p-value is 1.0, so these runs cannot tell models apart.

| # | Model ID | Requests logged |
|---|---|---|
| 3 | meta/llama-3.1-8b-instruct | 1,863 |
| 4 | mistralai/mistral-nemotron | 1,472 |
| 5 | stepfun-ai/step-3.5-flash | 1,474 |
| 6 | openai/gpt-oss-120b | 1,205 |
| 7 | nvidia/nemotron-3-ultra-550b-a55b | 920 |
| 8 | google/gemma-2-2b-it | 702 |
| 9 | mistralai/mistral-large-3-675b-instruct-2512 | 205 |
| 10 | meta/llama-3.2-1b-instruct | 54 |
| (configured only) | mistralai/ministral-14b-instruct-2512 | 0 |

## C. Per-domain runs (finance, medicine, legal, software, research)

Source: `ALL_DOMAIN_RESULTS/`. Each domain has 5 tasks per suite, and every task in a domain logs the same confidence value (for example 0.92 for all finance tasks). An earlier audit also found the expected answers leaking into the prompts and the decision layer being skipped.

| # | Model ID |
|---|---|
| 11 | meta/muse-glimmer-30b |
| 12 | minimax/minimax-m3:free |
| 13 | nvidia/nemotron-3-nano-30b-a3b |
| 14 | google/gemma-4-31b-it |
| 15 | meta/llama-3.2-90b-vision-instruct |

## D. Call telemetry only, with no task results

Source: `experiments/api_telemetry_ledger.json` (24 Jul to 31 Aug 2026)

| # | Model ID | Successful / failed calls |
|---|---|---|
| 16 | deepseek-ai/deepseek-v4-flash | 42 / 30 (the model later returned "end of life") |
| 17 | nvidia/nvidia-nemotron-nano-9b-v2 | 10 / 13 |
| 18 | stepfun-ai/step-3.7-flash | 1 / 8 |

The same ledger also shows calls to Llama 3.1 8B, Llama 3.2 11B, Step 3.5 Flash and Gemma 2 2B. Every Gemma 2 2B call in it (144) failed.

## E. Mentioned in code, configs or docs only

These models appear in configs, test scripts or documents but have no result logs: nvidia/llama-3.1-nemoguard-8b-content-safety (listed as the verifier for the mixed domain suites), nvidia/llama-3.1-nemotron-70b-instruct, nvidia/nemotron-4-340b-instruct and -reward, meta/llama-3.3-70b-instruct, qwen/qwen3-next-80b-a3b-instruct, qwen/qwen3.5-122b-a10b, deepseek-ai/DeepSeek-V3-0324, ibm/granite-3-3-8b-instruct, openai/gpt-oss-20b, and a few OpenAI/Meta names in library code.

## What changed in the paper

The results do not change. Only the two models in group A have answers scored against ground truth. Two sentences changed: Section IV-E now says that development runs called 16 more hosted models and explains why they are not reported, and the Limitations section now says "only two models were evaluated against ground truth" instead of "only two models were used".
