# Phase 10 · Capstone: enterprise answer engine

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 60 | 5 | Capstone checklist complete; live demo URL; CI green |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 10](../../docs/roadmap-v2.md#phase-10--capstone-enterprise-answer-engine). Evidence in the repo today: none yet; the folders are placeholders.

This is your primary portfolio project, and recruiters will read the code: every function typed, async, tested and documented, with eval CI green on every commit. It is a production-grade system, not a prototype. About 60 hours over 5 weeks (v1 allowed 4). Tools: FastAPI, Redis, Qdrant, LiteLLM, LangGraph, Langfuse, Render, and everything from Phases 1 to 9.

> **Critical.** Eval CI must be green on every single commit. Free hosts sleep when idle: a cold Render free service takes about a minute to wake, so record a 2-minute demo video that a reviewer can watch without waiting.

**The request path.** User JSON enters FastAPI's async loop, then the Redis semantic cache, then the LangGraph router.

- Cache hit: return the cached JSON instantly.
- Cache miss, simple task: a free-tier Flash-Lite model (v1: Gemini 2.5 Flash).
- Cache miss, complex task: a reasoning model (Gemini Flash with thinking, or local Qwen3), then a confidence check. Below 70% confidence, a Slack webhook asks a human (v1: Claude with extended thinking).
- `/dashboard/costs`: the LiteLLM spend endpoints give a per-model cost breakdown.

&#91;embedded content: capstone request path · cache, router, two models, human check\]

A cache hit returns at once. A miss goes to the router, then to a cheap model or a reasoning model, and a low-confidence reasoning answer goes to a human on Slack.

## Where the work goes

| Roadmap subsection | Folder |
| --- | --- |
| The capstone | [`projects/enterprise-answer-engine`](../../projects/enterprise-answer-engine) |

## Evidence checklist

- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
