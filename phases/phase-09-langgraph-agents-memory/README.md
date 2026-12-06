# Phase 9 · LangGraph agents, memory, observability

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 68 | 6 | A preference from session 1 applies in session 5 |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 9](../../docs/roadmap-v2.md#phase-9--langgraph-agents-memory-and-observability). Evidence in the repo today: none yet; the folders are placeholders.

LangGraph gives you cyclic state machines in which agents loop, branch and escalate, far beyond linear chains. Memory is the 2026 addition that matters most: agents without proper memory fail in their first real multi-turn conversation. About 68 hours over 6 weeks (v1 allowed 4). The four subsections add up to 5 weeks; the sixth week is for the lab and the gate. Tools: LangGraph, Gemini free tier or local Qwen3, Langfuse, Qdrant, Redis.

**Lab.** A LangGraph state machine that (1) fetches prompts from Langfuse at run time, (2) routes simple tasks to a free-tier Flash-Lite model, (3) routes complex reasoning to a Gemini Flash model with thinking switched on, or to a small local Qwen3 thinking model, (4) implements all 3 memory types, and (5) traces every node in Langfuse with span-level detail. Demonstrate that a preference from session 1 applies automatically in session 5. Use invented preferences only, never real personal data, because the Gemini free tier may use your prompts to improve Google products. The free Flash models are reported at about 20 requests a day (see the [Free LLM access ladder](../../docs/roadmap-v2.md#free-llm-access-ladder)), so test the reasoning path on 5 to 10 hard questions and use the small local Qwen3 for the rest.

**What changed from v1.** v1 routed simple tasks to Gemini 2.5 Flash and hard ones to Claude with `budget_tokens=8000`. Gemini 2.5 Flash is superseded (Google's release notes of 18 Sep 2026 limit the 2.5 models to users who have actively used them and tell new projects to use 3.5 Flash-Lite or 3.8 Flash; on 1 Nov 2026 the free tier lists Gemini 3.8 Flash, 3.6 Flash, 3.5 Flash-Lite and 3.1 Flash-Lite), and the Claude API is paid. Keep model names in one config file, because they change. Anthropic's docs now deprecate `budget_tokens`, and Claude 4.7 and later reject it with an error; if you ever use Claude, use adaptive thinking with an effort setting instead.

**Gate.** (a) Start a fresh process for session 5 with the short-term state and checkpointer wiped. A preference stored in session 1 still shapes the answer, and the Langfuse trace shows the long-term memory lookup as its own span. (b) The router sends a simple question to the cheap model and a hard one to the reasoning model, and the trace shows both.

## Where the work goes

| Roadmap subsection | Folder |
| --- | --- |
| 9.1 LangGraph state machines (2.5 weeks) | `9.1-langgraph` |
| 9.2 Reasoning models (0.5 week) | `9.2-reasoning-models` |
| 9.3 Prompt registry and observability (1 week) | `9.3-observability` |
| 9.4 Memory architecture for agents (1 week) | `9.4-memory` |

## Evidence checklist

- [ ] Lab committed (code, plus a README section on how to run it)
- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
