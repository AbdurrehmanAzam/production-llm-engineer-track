# Phase 3D · AI-assisted coding with free tools (new in v2)

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 6 | 0.5 | An AI-written feature ships only after your review checklist passes |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 3D](../../docs/roadmap-v2.md#phase-3d-new--ai-assisted-coding-with-free-tools). Evidence in the repo today: none yet; the folders are placeholders.

Use an AI assistant the way professionals do: you own the tests and the review, and the assistant writes drafts. About 6 hours over half a week. Tools: VS Code, Continue.dev with a local Ollama model, GitHub Copilot Free or Student.

**Lab.** Add a fourth tool to your Phase 3 MCP server under four rules: (1) you write the test first, (2) the assistant writes the code from your test, (3) you review the diff against a checklist (does it do only what you asked; did it add a dependency; did a secret or private path enter the prompt or the output; can you explain each line), (4) the commit message records the prompt you used. Then break the code on purpose and confirm that your test fails.

**Gate (about 30 minutes).** The feature ships with a test that failed before the code and passes after, and you can explain every line of the diff to a friend.

> **Privacy rule.** Free hosted tiers may use your prompts to improve their products; Google says so for the Gemini free tier. Never paste secrets, private documents or personal records into one. For private code, use a local model through Ollama.

## Where the work goes

| Roadmap subsection | Folder |
| --- | --- |
| Free inference routes | `free-inference` |
| AI coding tools | `ai-coding-tools` |
| Editor setup | `editor-setup` |
| Lab: a fourth tool for the Phase 3 MCP server | [`3.3-mcp`](../phase-03-dev-environment-mcp/3.3-mcp) |

## Evidence checklist

- [ ] Lab committed (code, plus a README section on how to run it)
- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
