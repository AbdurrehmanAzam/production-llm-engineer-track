# Phase 5B · Document parsing and chunking

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 15 | 1.25 | Ingestion module with 4 switchable chunking strategies and a run log |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 5B](../../docs/roadmap-v2.md#phase-5b--document-parsing-and-chunking). Evidence in the repo today: none yet; the folders are placeholders.

In an enterprise RAG project a large share of the engineering effort goes into ingestion (I found no measured share), and Phase 6 is unusable without clean, structured chunks from real documents. About 15 hours over 1.25 weeks. Tools: Docling, Unstructured, LangChain splitters.

> **Critical.** v1 says ingestion takes 80% of engineering time. That figure is unsourced and I could not verify it, but bad chunks cap every retrieval score downstream.

**Lab.** Build an `ingestion/` module with (1) `parse_document(path, parser="unstructured")`, returning a list of elements for PDF, DOCX and PPTX; (2) `chunk_document(elements, strategy="recursive")`, returning a list of chunks, with all 4 strategies switchable by a config string; (3) `ingest_pipeline.py`: parse, chunk, embed, upsert. Log chunk count, average tokens, parse time in ms and embedding cost for every run.

**Free-stack change.** Embed with Ollama's nomic-embed-text, so the real cost is $0. Log the token count and a shadow cost computed from a price you set in config, so the number still means something. Take that price from the provider's pricing page, not from memory.

**Vector store for this lab.** The pipeline upserts into Qdrant, which Phase 6 teaches properly. For now, use the Qdrant Python client's local mode, `QdrantClient(path='./qdrant_data')`, which needs no server and keeps the vectors in a folder. The client README describes local mode as useful for development, prototyping and testing. If you already run Docker Desktop, you can start a Qdrant server instead with the Docker command from Qdrant's quickstart; Phase 7.2 teaches Docker in depth.

**Gate.** Changing one config string changes the chunk count and the log shows it; a PDF with a table keeps its table structure under Docling; and running the pipeline twice leaves the same number of vectors (upsert, not insert).

## Where the work goes

| Roadmap subsection | Folder |
| --- | --- |
| Lab: the `ingestion/` module | `ingestion/` |
| Parser and splitter experiments | `docling/`, `unstructured/`, `pymupdf/`, `langchain/` |

## Evidence checklist

- [ ] Lab committed (code, plus a README section on how to run it)
- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
