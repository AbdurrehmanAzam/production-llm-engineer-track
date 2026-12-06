# Phase 7B · Eval engineering and red-teaming (new in v2)

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 20 | 2 | Judge agrees with your 30 hand labels; one failure category fixed |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 7B](../../docs/roadmap-v2.md#phase-7b-new--eval-engineering-and-red-teaming). Evidence in the repo today: none yet; the folders are placeholders.

Phase 7 gave you CI gates; this phase makes sure the numbers behind them mean something. You read real failures, label them by hand, build a judge for the biggest failure mode, check it against your labels, and attack your own app. About 20 hours over 2 weeks. Tools: DeepEval, promptfoo, a CSV file for labels.

**Lab.** On your Phase 6 RAG app: (1) log 100 traces (question, retrieved chunks, answer) from synthetic or public data. (2) Read 30 of them and label each pass or fail, with a one-line note on what went wrong. (3) Group the notes into failure categories and count them. (4) Build an LLM judge for the biggest category, run it on the same 30 and compare it with your labels. (5) Add the judge to CI as a non-blocking metric first. (6) Run a promptfoo red-team suite against `/chat/stream` and fix the top finding.

**Gate.** The README reports (a) how many of your fails the judge catches and how many of your passes it keeps, on the 30 labels; (b) the failure categories with counts; (c) one category you fixed, with a before and after number. A judge that misses many of your fails is not ready to gate a merge: fix its prompt first.

## Where the work goes

No subfolders yet. Put the lab code and notes in this folder, and move bigger work to [`projects/`](../../projects/README.md) when it outgrows it.

## Evidence checklist

- [ ] Lab committed (code, plus a README section on how to run it)
- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
