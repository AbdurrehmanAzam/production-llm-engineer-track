# Phase 7 · Production API, Docker, eval CI, security

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 89 | 7 | Lowering faithfulness on purpose blocks the merge |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 7](../../docs/roadmap-v2.md#phase-7--production-api-docker-eval-ci-and-security). Evidence in the repo today: none yet; the folders are placeholders.

This phase separates a demo builder from a production engineer: a streaming API in a container, eval tests that block bad merges, and defences against prompt injection and runaway cost. About 89 hours over 7 weeks; v1 packed it into 5, which needed about 18 hours a week. Tools: FastAPI, Docker, DeepEval, GitHub Actions, Guardrails AI, tiktoken, slowapi.

> **Eval-first law.** No prompt change ships without a passing automated test suite. CI must block the merge if faithfulness falls below 0.85, answer relevancy below 0.80, or hallucination rises above 0.15.

**Lab.** A containerised FastAPI app with (1) a `/chat/stream` endpoint that streams over Server-Sent Events, (2) GitHub Actions CI that runs DeepEval on every push and blocks the merge on threshold violations, (3) security middleware: prompt-injection detection and per-IP rate limiting at 20 requests a minute, (4) token-budget enforcement before every LLM call, and (5) Guardrails AI validation on all outputs. Every CI gate must be green.

**Gate.** Show each defence working in the README: (a) lower faithfulness on purpose and show the merge blocked, then fix it and show green; (b) the 21st request in a minute from one IP gets a 429 with a Retry-After header; (c) an oversize input is rejected by the token budget before any model call; (d) invalid JSON from the model is caught by Guardrails.

| Eval metric | Threshold | Blocks the merge? | Tool |
| --- | --- | --- | --- |
| Faithfulness | at least 0.85 | Yes, CI fails | DeepEval FaithfulnessMetric |
| Answer relevancy | at least 0.80 | Yes, CI fails | DeepEval AnswerRelevancyMetric |
| Hallucination | at most 0.15 | Yes, CI fails | DeepEval HallucinationMetric |
| Contextual recall | at least 0.75 | Warning only | DeepEval ContextualRecallMetric |

These are v1's starting values, not industry constants. The judge model changes the scores, and a small free or local judge is noisier than a large one. Calibrate against about 30 hand-labelled cases (Phase 7B) before you trust a threshold.

> **The CI judge.** GitHub's hosted runners cannot reach the Ollama on your laptop. In CI, call a Gemini free-tier Flash-Lite model with synthetic or public test data only, keeping the key in a repository secret, or run a tiny model on the runner's CPU, which is slower. Keep local-judge runs for your own machine and private data. A free-tier Flash-Lite model is reported at 500 requests a day, so keep the CI test set small and run the full set on your machine.

## Where the work goes

| Roadmap subsection | Folder |
| --- | --- |
| 7.1 FastAPI async streaming (1.5 weeks) | `7.1-fastapi` |
| 7.2 Docker and containers (1 week) | `7.2-docker` |
| 7.3 Eval-first CI/CD (1 week) | `7.3-evals` |
| 7.4 Security and guardrails | `7.4-security` |
| 7.5 Context window management | `7.5-context-window` |
| Lab: the streaming API with eval CI | [`projects/fastapi-eval-ci`](../../projects/fastapi-eval-ci) |

## Evidence checklist

- [ ] Lab committed (code, plus a README section on how to run it)
- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`
- [ ] Eval CI blocks a deliberately worsened change (link the failed and the fixed run in the README)

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
