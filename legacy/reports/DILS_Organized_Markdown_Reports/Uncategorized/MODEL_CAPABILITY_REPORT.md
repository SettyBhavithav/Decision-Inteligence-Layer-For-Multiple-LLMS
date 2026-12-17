# MODEL_CAPABILITY_REPORT.md
## Model Pre-flight Capability Verification Report

> CORE capabilities (reasoning, structured_json, instruction_following) are blocking.
> Optional capabilities (summarization, citation_generation, verification) are recorded only.

| Model Name | Capability Domain | Type | Successful completion | Response format validity | Latency |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `mistralai/ministral-14b-instruct-2512` | reasoning | **CORE** | ✅ | ✅ | 0.504s |
| `mistralai/ministral-14b-instruct-2512` | summarization | optional | ✅ | ✅ | 0.828s |
| `mistralai/ministral-14b-instruct-2512` | citation_generation | optional | ✅ | ✅ | 7.418s |
| `mistralai/ministral-14b-instruct-2512` | structured_json | **CORE** | ✅ | ✅ | 0.840s |
| `mistralai/ministral-14b-instruct-2512` | verification | optional | ✅ | ✅ | 1.213s |
| `mistralai/ministral-14b-instruct-2512` | instruction_following | **CORE** | ✅ | ✅ | 0.842s |
| `nvidia/nemotron-3-ultra-550b-a55b` | reasoning | **CORE** | ✅ | ✅ | 2.764s |
| `nvidia/nemotron-3-ultra-550b-a55b` | summarization | optional | ✅ | ✅ | 15.709s |
| `nvidia/nemotron-3-ultra-550b-a55b` | citation_generation | optional | ✅ | ✅ | 30.722s |
| `nvidia/nemotron-3-ultra-550b-a55b` | structured_json | **CORE** | ✅ | ✅ | 2.164s |
| `nvidia/nemotron-3-ultra-550b-a55b` | verification | optional | ✅ | ✅ | 10.145s |
| `nvidia/nemotron-3-ultra-550b-a55b` | instruction_following | **CORE** | ✅ | ✅ | 4.331s |
| `stepfun-ai/step-3.5-flash` | reasoning | **CORE** | ✅ | ✅ | 1.934s |
| `stepfun-ai/step-3.5-flash` | summarization | optional | ✅ | ✅ | 3.589s |
| `stepfun-ai/step-3.5-flash` | citation_generation | optional | ✅ | ✅ | 3.952s |
| `stepfun-ai/step-3.5-flash` | structured_json | **CORE** | ✅ | ✅ | 1.661s |
| `stepfun-ai/step-3.5-flash` | verification | optional | ✅ | ✅ | 5.762s |
| `stepfun-ai/step-3.5-flash` | instruction_following | **CORE** | ✅ | ✅ | 1.034s |
| `openai/gpt-oss-120b` | reasoning | **CORE** | ✅ | ✅ | 1.280s |
| `openai/gpt-oss-120b` | summarization | optional | ✅ | ✅ | 2.621s |
| `openai/gpt-oss-120b` | citation_generation | optional | ✅ | ✅ | 2.860s |
| `openai/gpt-oss-120b` | structured_json | **CORE** | ✅ | ✅ | 2.376s |
| `openai/gpt-oss-120b` | verification | optional | ✅ | ✅ | 2.866s |
| `openai/gpt-oss-120b` | instruction_following | **CORE** | ✅ | ✅ | 2.601s |
| `mistralai/mistral-nemotron` | reasoning | **CORE** | ✅ | ✅ | 0.559s |
| `mistralai/mistral-nemotron` | summarization | optional | ✅ | ✅ | 0.898s |
| `mistralai/mistral-nemotron` | citation_generation | optional | ✅ | ✅ | 5.819s |
| `mistralai/mistral-nemotron` | structured_json | **CORE** | ✅ | ✅ | 0.757s |
| `mistralai/mistral-nemotron` | verification | optional | ✅ | ✅ | 1.893s |
| `mistralai/mistral-nemotron` | instruction_following | **CORE** | ✅ | ✅ | 0.965s |
| `meta/llama-3.1-8b-instruct` | reasoning | **CORE** | ✅ | ✅ | 0.489s |
| `meta/llama-3.1-8b-instruct` | summarization | optional | ✅ | ✅ | 0.697s |
| `meta/llama-3.1-8b-instruct` | citation_generation | optional | ✅ | ✅ | 3.428s |
| `meta/llama-3.1-8b-instruct` | structured_json | **CORE** | ✅ | ✅ | 0.531s |
| `meta/llama-3.1-8b-instruct` | verification | optional | ✅ | ✅ | 0.911s |
| `meta/llama-3.1-8b-instruct` | instruction_following | **CORE** | ✅ | ✅ | 0.626s |
| `google/gemma-2-2b-it` | reasoning | **CORE** | ✅ | ✅ | 0.506s |
| `google/gemma-2-2b-it` | summarization | optional | ✅ | ✅ | 0.755s |
| `google/gemma-2-2b-it` | citation_generation | optional | ✅ | ✅ | 3.012s |
| `google/gemma-2-2b-it` | structured_json | **CORE** | ✅ | ✅ | 0.645s |
| `google/gemma-2-2b-it` | verification | optional | ✅ | ✅ | 0.670s |
| `google/gemma-2-2b-it` | instruction_following | **CORE** | ✅ | ✅ | 0.627s |
