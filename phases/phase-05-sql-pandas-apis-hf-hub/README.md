# Phase 5 · SQL, Pandas, APIs, Hugging Face Hub

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 25 | 2 | API to SQLite to model card on the Hub, end to end |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 5](../../docs/roadmap-v2.md#phase-5--sql-pandas-apis-and-the-hugging-face-hub). Evidence in the repo today: none yet; the folders are placeholders.

SQL answers metadata questions alongside vector search, Pandas cleans messy document metadata, and the Hugging Face Hub is where you publish models and datasets for your portfolio. About 25 hours over 2 weeks. Tools: SQL, SQLite, Pandas, Python Requests, `huggingface_hub`.

**Lab.** (1) Fetch dirty tabular data from a public API with `requests`. (2) Clean and transform it with Pandas. (3) Write the records to a local SQLite database. (4) Create a model card in code and push it to the Hugging Face Hub with its metadata fields filled in.

**Gate.** One script runs end to end from an empty database; the model card page on the Hub shows its metadata (license, language, tags); and you can write a `GROUP BY` query and a CTE without notes.

## Where the work goes

| Roadmap subsection | Folder |
| --- | --- |
| 5.1 SQL for data analytics (4 days) | `5.1-sql` |
| 5.2 Pandas (4 days) | `5.2-pandas` |
| 5.3 APIs and scraping (3 days) | `5.3-apis` |
| 5.4 Hugging Face Hub (2 days) | `5.4-hf-hub` |

## Evidence checklist

- [ ] Lab committed (code, plus a README section on how to run it)
- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
