# Phase 9B · Agent protocols and the SDK landscape (new in v2)

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 12 | 1 | Same eval set passes on two agent stacks |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 9B](../../docs/roadmap-v2.md#phase-9b-new--agent-protocols-and-the-sdk-landscape). Evidence in the repo today: none yet; the folders are placeholders.

Agents now talk to tools and to each other through shared protocols, and several agent SDKs compete with LangGraph. This phase teaches the protocols (MCP and A2A) and how to read a second SDK, so you can work with whatever stack a team already has. About 12 hours over 1 week. Tools: MCP, A2A, Agent Skills, OpenAI Agents SDK, PydanticAI.

**Lab.** (1) Expose your Phase 6 retriever as an MCP server, reusing your Phase 3 skeleton. (2) Have your Phase 9 LangGraph agent call it as an MCP client. (3) Re-implement the same 3-node workflow (retrieve, answer, check) in a second SDK, the OpenAI Agents SDK or PydanticAI, in under 150 lines, pointed at a model you can run for free (check the SDK's docs for how it connects to Ollama or Gemini). (4) Write a one-page comparison: state handling, tool calls, tracing, and which you would pick.

**Gate.** The same eval set (Phase 7B) passes on both stacks within a margin you state, and your comparison names one thing each stack makes easier.

## Where the work goes

| Roadmap subsection | Folder |
| --- | --- |
| Lab step 3: the second SDK (OpenAI Agents SDK or PydanticAI) | `pydantic-ai/` (rename it if you pick the other SDK) |

## Evidence checklist

- [ ] Lab committed (code, plus a README section on how to run it)
- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
