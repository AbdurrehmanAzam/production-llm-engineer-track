<div align="center">
  <img src="https://avatars.githubusercontent.com/u/81901376?v=4" width="120" style="border-radius:50%; border: 2px solid #30363d;"><br/>
  <h1>🚀 Production LLM Engineer Track</h1>
  <p><b>36-Month Curriculum &amp; Audit Trail (2025–2028) · Roadmap v2</b></p>

  <a href="https://github.com/AbdurrehmanAzam/production-llm-engineer-track/actions/workflows/ci.yml"><img src="https://github.com/AbdurrehmanAzam/production-llm-engineer-track/actions/workflows/ci.yml/badge.svg" alt="CI"/></a>
  <a href="https://opensource.org/licenses/MIT"><img src="https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square" alt="License"/></a>
  <img src="https://img.shields.io/github/last-commit/AbdurrehmanAzam/production-llm-engineer-track?color=success&style=flat-square" alt="Last Commit"/>
  <img src="https://img.shields.io/badge/German%20A2-📖%20In%20Progress-yellow?style=flat-square" alt="German A2"/>
</div>

---

## Executive Summary

This repository is a **transparent, reproducible audit trail** of a transition from software engineering foundations to a **Production LLM Application Engineer**. It follows [roadmap v2](docs/roadmap-v2.md): free tools only, video first, and every phase ends in a gate with evidence in this repository. The curriculum follows Track A (LLM Engineering) and leaves out classical ML and MLOps topics that modern generative-AI application work does not need.

| Area | Focus |
| :--- | :--- |
| **Role** | LLM Engineer, AI Application Engineer (RAG, agents, LLM APIs, evals, FastAPI, MCP) |
| **Target** | A first job as an AI / LLM Engineer, then the M.Sc. in AI at FAU Erlangen-Nürnberg (Germany, 2028) |
| **Methodology** | 100% free tools, reproducible environments, code for every concept, eval first |
| **Plan** | 18 phases, about 571 hours, 44 plan weeks at 10–15 hours a week |
| **Machine** | Lenovo V14 laptop under WSL2 Ubuntu. No model training on it: every training run and GPU benchmark goes to a free Colab or Kaggle notebook ([details](docs/laptop-and-wsl.md)) |

---

## Roadmap v2 at a glance

| Phase | Module | Hours | Status |
| :---: | :--- | ---: | :--- |
| [**01**](phases/phase-01-async-python-pydantic/README.md) | Async Python, uv, Pydantic V2 | 60 | 🔄 Lab partly built; gate not taken |
| [**02**](phases/phase-02-algorithms-neetcode/README.md) | Algorithms: daily NeetCode routine | 40 | ⏸ 3 of 37 problems logged |
| [**03**](phases/phase-03-dev-environment-mcp/README.md) | Dev environment, Linux, SSH, MCP | 15 | ❓ Log says done; unverified |
| [**03C**](phases/phase-03c-prompt-context-engineering/README.md) | Prompt and context engineering | 10 | ⏳ Not started |
| [**03D**](phases/phase-03d-ai-assisted-coding/README.md) | AI-assisted coding with free tools (new in v2) | 6 | ⏳ Not started |
| [**04**](phases/phase-04-visual-math/README.md) | Visual math and transformer intuition | 22 | ⏳ Not started |
| [**05**](phases/phase-05-sql-pandas-apis-hf-hub/README.md) | SQL, Pandas, APIs, Hugging Face Hub | 25 | ⏳ Not started |
| [**05B**](phases/phase-05b-parsing-chunking/README.md) | Document parsing and chunking | 15 | ⏳ Not started |
| [**06**](phases/phase-06-embeddings-hybrid-retrieval/README.md) | Embeddings, vector stores, hybrid retrieval, caching | 51 | ⏳ Not started |
| [**07**](phases/phase-07-production-api-evals/README.md) | Production API, Docker, eval CI, security | 89 | ⏳ Not started |
| [**07B**](phases/phase-07b-eval-red-teaming/README.md) | Eval engineering and red-teaming (new in v2) | 20 | ⏳ Not started |
| [**08**](phases/phase-08-model-internals-finetuning/README.md) | Model internals, local serving, fine-tuning | 45 | ⏳ Not started |
| [**09**](phases/phase-09-langgraph-agents-memory/README.md) | LangGraph agents, memory, observability | 68 | ⏳ Not started |
| [**09B**](phases/phase-09b-agent-protocols-sdks/README.md) | Agent protocols and the SDK landscape (new in v2) | 12 | ⏳ Not started |
| [**10**](phases/phase-10-capstone/README.md) | Capstone: enterprise answer engine | 60 | ⏳ Not started |
| [**11**](phases/phase-11-system-design/README.md) | System-design interview prep | 10 | ⏳ Not started |
| [**12**](phases/phase-12-portfolio-site/README.md) | Portfolio site | 8 | ⏳ Not started |
| [**13**](phases/phase-13-launch-job-search-fau/README.md) | Launch, job search, open source, FAU MSc (new in v2) | 15 | ⏳ Not started |

✅ gate passed · 🔄 in progress · ⏸ paused · ⏳ not started · ❓ the log says done but the repository has no evidence.
Hours, gates and plan weeks are in [phases/README.md](phases/README.md); the study plans and resources are in [docs/roadmap-v2.md](docs/roadmap-v2.md). Statuses are edited in two places only, this table and `phases/README.md`, and CI fails if they disagree.

---

## Technology Stack

| Category | Tools |
| :--- | :--- |
| **Language** | Python 3.12 |
| **Environment** | WSL2 Ubuntu, uv, Git/GitHub (Actions), Docker Desktop, VS Code |
| **Core computing** | NumPy, Matplotlib, Pandas, SQL |
| **Free LLM access** | Ollama (small models on the CPU), Gemini free tier, OpenRouter, Groq, LiteLLM |
| **Retrieval** | Qdrant, Redis, BM25, FlashRank, Docling, Unstructured |
| **Agents and APIs** | FastAPI, Pydantic V2, LangGraph, MCP |
| **Evals and observability** | DeepEval, promptfoo, Guardrails AI, Langfuse (Cloud Hobby) |
| **Training and GPU work** | Unsloth QLoRA and vLLM benchmarks in free Colab or Kaggle notebooks |
| **Hosting** | Render free tier (capstone demo), Cloudflare Workers (portfolio site, Astro) |

Tools are introduced phase by phase; the toolbox with each tool's free-tier limits is in the [roadmap](docs/roadmap-v2.md#free-toolbox).

---

## Repository map

```text
README.md              this page
ROADMAP.md             short map of roadmap v2 and how a phase works
progress-log.md        dated log of what was done each day
docs/                  roadmap-v2.md (full plan), laptop-and-wsl.md, migration-v1-to-v2.md, archive/
phases/                one folder per phase: README.md (lab, gate, evidence checklist) plus the code
projects/              runnable projects that outgrew a phase folder
scripts/               repository checks that CI runs
language-log/, notes/  German A2 log and loose notes
pyproject.toml, uv.lock, .python-version   the locked Python 3.12 environment
```

---

## Local setup

Run everything in the **Ubuntu terminal of WSL2**, not PowerShell, and keep the repository in the Linux file system (`~/code`), not under `/mnt/c`: Microsoft's WSL documentation says files in the WSL file system give the fastest performance.

```bash
# One-time tools
sudo apt update && sudo apt install -y git curl build-essential
curl -LsSf https://astral.sh/uv/install.sh | sh      # uv's documented installer; follow its last lines or open a new terminal so `uv` is on PATH

# Get the code
mkdir -p ~/code && cd ~/code
git clone https://github.com/AbdurrehmanAzam/production-llm-engineer-track.git
cd production-llm-engineer-track

# Create the environment from uv.lock (uv reads the Python version from .python-version)
uv sync

# Run a script
uv run python projects/text-stats/text_stats.py projects/text-stats/sample.txt
```

Scripts that call a public API (for example `1.7-asyncio/async_rag_client.py`) need internet access. Notes on the laptop, WSL limits and Ollama are in [docs/laptop-and-wsl.md](docs/laptop-and-wsl.md).

---

## Checks

CI (`.github/workflows/ci.yml`) runs these on every push and pull request; run them locally before you push.

```bash
uv run ruff check .                                           # lint
uv run ruff format --check .                                  # formatting (drop --check to fix)
uv run python -m compileall -q phases projects scripts        # every script compiles
uv run mypy projects/text-stats scripts                       # types
uv run python -m unittest discover -s projects/text-stats -v  # tests
uv run python -m unittest discover -s scripts -v
uv run python scripts/check_docs.py                           # links, anchors, status tables
```

mypy runs on the typed project and the check scripts only. Add a folder to the `mypy` line in the workflow when its code is typed (for example `async_rag_client.py` while working through Phase 1's type-hints extra).

---

## Conventions

- Conventional commit messages (`feat:`, `fix:`, `docs:`, `chore:`, `ci:`).
- Notes live in `.py` files committed to GitHub, one commit for each concept.
- A phase is done when its gate is passed: tick the evidence checklist in the phase README, write one line in `progress-log.md`, then update the status in `phases/README.md` and in the table above.
- Free tools only. Never train a model on the laptop; use a free cloud notebook with public or synthetic data.

---

## License

MIT, see [LICENSE](LICENSE). Contributions: see [CONTRIBUTING.md](CONTRIBUTING.md).
