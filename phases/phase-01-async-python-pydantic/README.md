# Phase 1 · Async Python, uv, Pydantic V2

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 60 | 5 | Async lab finishes in about the time of its slowest call; CI green |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 1](../../docs/roadmap-v2.md#phase-1--async-python-uv-and-pydantic-v2). Evidence in the repo today: Python core, OOP, NumPy, Matplotlib and Pydantic V2 scripts, the asyncio practice scripts, and `1.7-asyncio/async_rag_client.py`. That script fetches three live API URLs with `asyncio.gather()`, validates them with a Pydantic model and prints concurrent and sequential timings. The lab also asks for a `@field_validator`, an asynchronous write of the results to a file and a green Actions badge; the first two are not in the script yet, and the workflow in `.github/workflows/ci.yml` runs the repo checks, not a test of the lab's timing.

Learn async Python and Pydantic V2 before you touch any LLM API: every production streaming endpoint is async, and every LLM reply has to be validated at the boundary. About 60 hours over 5 weeks. Tools: Python 3.12, uv, Pydantic V2, AsyncIO, Git.

**Lab.** Run `uv init`. Write a script that (1) fetches JSON from 3 mock APIs at once with `asyncio.gather()`, (2) validates the results with a Pydantic V2 `BaseModel` and `@field_validator`, (3) writes them to a file asynchronously, and (4) prints timestamps that prove the calls overlapped. Commit it to GitHub with a green Actions badge.

**Gate (about 1 hour).** From an empty folder and without notes, rebuild the lab in 60 minutes and push it. Total run time must be close to the slowest mock call, not the sum of the three. Then explain `await` versus `gather` in two sentences.

## Where the work goes

| Roadmap subsection | Folder |
| --- | --- |
| 1.1 Python core (3 days) | `1.1-python-core` |
| 1.2 Python OOP (4 days) | `1.2-python-oop` |
| 1.3 NumPy and Matplotlib (5 days) | `1.3-numpy-matplotlib` |
| 1.4 uv package manager (1 day) | `1.4-uv` |
| 1.5 Git and GitHub (1 week) | `1.5-git-github` |
| 1.6 Pydantic V2 (3 days) | `1.6-pydantic-v2` |
| 1.7 AsyncIO: the most important subsection (1 week) | `1.7-asyncio` |
| Not in v2: type hints and context managers | `extras/type-hints`, `extras/context-managers` |
| Small finished tool | [`projects/text-stats`](../../projects/text-stats/README.md) |

## Evidence checklist

- [ ] Lab committed (code, plus a README section on how to run it)
- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`
- [ ] GitHub Actions badge is green (the workflow is `.github/workflows/ci.yml`)

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
