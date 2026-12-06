# Moving from the v1 layout to the roadmap v2 layout

The `roadmap-v2-alignment` change renamed the phase folders so that each folder matches one phase of [roadmap v2](roadmap-v2.md). Git history is kept: the first commit of the change only moves files, so `git log --follow <new path>` shows the old history.

## Old path to new path

| v1 path (under `phases/` unless stated) | v2 path (under `phases/`) |
| --- | --- |
| `ROADMAP.md` (repository root) | `docs/archive/ROADMAP-v1.md`; the new root `ROADMAP.md` is a short map of v2 |
| `phase-1-python-llm/README.md`, `phase-2-dsa/README.md`, `phase-3-dev-tooling-mcp/README.md` | `docs/archive/v1-phase-readmes/` (outside `phases/`) |
| `phase-1-python-llm/1.1-fundamentals` | `phase-01-async-python-pydantic/1.1-python-core` |
| `phase-1-python-llm/bonus-oop` | `phase-01-async-python-pydantic/1.2-python-oop` |
| `phase-4-math/4.5-numpy-matplotlib` | `phase-01-async-python-pydantic/1.3-numpy-matplotlib` |
| `phase-0-foundation/0.1-uv-package-manager` | `phase-01-async-python-pydantic/1.4-uv` |
| `phase-0-foundation/0.2-git-github` | `phase-01-async-python-pydantic/1.5-git-github` |
| `phase-1-python-llm/1.3-pydantic-v2` | `phase-01-async-python-pydantic/1.6-pydantic-v2` |
| `phase-1-python-llm/1.2-asyncio` | `phase-01-async-python-pydantic/1.7-asyncio` |
| `phase-1-python-llm/1.4-type-hints` | `phase-01-async-python-pydantic/extras/type-hints` |
| `phase-1-python-llm/1.5-context-managers` | `phase-01-async-python-pydantic/extras/context-managers` |
| `phase-2-dsa/<category>/` and `phase-2-dsa/leetcode/<category>/` | `phase-02-algorithms-neetcode/problems/<category>/` (both merged into one folder) |
| `phase-2-dsa/phase2_log.md` | `phase-02-algorithms-neetcode/phase2_log.md` |
| `phase-3-dev-tooling-mcp/3.1-linux`, `3.2-ssh`, `3.3-mcp` | `phase-03-dev-environment-mcp/` (same subfolder names) |
| `phase-0-foundation/0.3-wsl2-setup` | `phase-03-dev-environment-mcp/3.1-linux/wsl2-setup` |
| `phase-3c-prompt-engineering` | `phase-03c-prompt-context-engineering` |
| `phase-3-dev-tooling-mcp/3.1-free-inference` | `phase-03d-ai-assisted-coding/free-inference` |
| `phase-3-dev-tooling-mcp/3.2-ai-coding-tools` | `phase-03d-ai-assisted-coding/ai-coding-tools` |
| `phase-0-foundation/0.4-ai-editor` | `phase-03d-ai-assisted-coding/editor-setup` |
| `phase-4-math` (without `4.5-numpy-matplotlib`) | `phase-04-visual-math` |
| `phase-5-data-eng` | `phase-05-sql-pandas-apis-hf-hub` (the two Hugging Face folders merged into `5.4-hf-hub`) |
| `phase-5b-parsing-chunking` | `phase-05b-parsing-chunking` |
| `phase-6-hybrid-rag` | `phase-06-embeddings-hybrid-retrieval` |
| `phase-7-fastapi-evals` | `phase-07-production-api-evals` |
| `phase-8-llm-internals` | `phase-08-model-internals-finetuning` |
| `phase-9-multi-agent` | `phase-09-langgraph-agents-memory` |
| `phase-9-multi-agent/9.2-pydantic-ai` | `phase-09b-agent-protocols-sdks/pydantic-ai` |
| `phase-11-interview-prep` | `phase-11-system-design` |
| (did not exist) | `phase-07b-eval-red-teaming`, `phase-10-capstone`, `phase-12-portfolio-site`, `phase-13-launch-job-search-fau` |

Removed because they were empty duplicates of another folder: `phase-3-dev-tooling-mcp/3.3-linux-cli`, `3.4-ssh`, `3.5-mcp`; `phase-9-multi-agent/9.2-reasoning`, `9.3-extended-thinking`, `9.4-observability-langfuse`, `9.5-memory-architecture`; `projects/capstone` (the capstone lives in `projects/enterprise-answer-engine`); the title-only `phase-0-foundation/README.md`.

## Why the numbering changed

The folder numbers had drifted from the roadmap: the log entry of 24 Jun 2026 says the repository switched to the structure of `LLM_Engineer_Roadmap_2026_FINAL.docx`, while the old root `ROADMAP.md` still described another numbering. Roadmap v2 numbers its Phase 1 subsections the way that old `ROADMAP.md` did: 1.3 is NumPy and Matplotlib, 1.4 is uv, 1.5 is Git and GitHub, 1.6 is Pydantic V2 and 1.7 is AsyncIO. Type hints and context managers have no v2 subsection, so they sit under `extras/`.

## Getting the change into your clone

Do the first step before anything else: **push or back up your local work.** The version of the repository on GitHub that this change was built from has its last commit on 1 Jul 2026; anything you did on your laptop after that and have not pushed is not in it.

Until the pull request is merged, the commands below name the branch `roadmap-v2-alignment`. After the merge that branch is gone: run `git pull` instead of `git switch roadmap-v2-alignment`, and write `origin/main` instead of `origin/roadmap-v2-alignment` in the merge command.

1. In your WSL Ubuntu terminal, inside the repository, run `git status` and `git log --oneline origin/main..HEAD`.
2. **No local commits and a clean `git status`:** switch to the new branch.

   ```bash
   git fetch origin
   git switch roadmap-v2-alignment
   ```

3. **Local commits or edits you want to keep:** commit them on a branch first, then merge the new layout into it.

   ```bash
   git switch -c my-work                 # keep your work on its own branch
   git add -A && git commit -m "wip: local work before the v2 layout"
   git fetch origin
   git -c merge.directoryRenames=true merge origin/roadmap-v2-alignment
   ```

   Git follows renames, so edits to a moved file land in its new location. With `merge.directoryRenames=true`, new files that you added to an old folder are moved into the renamed folder too (tested in a throwaway repository; without the option Git stops with `CONFLICT (file location)` and suggests where each file should go). If Git reports conflicts, fix them, run `git add` on each file and `git commit`. To stop and start over, run `git merge --abort`: it returns to your branch as it was.
4. Check with `git status` where every new file landed. A file that Git cannot place (for example a new solution in an old `phase-2-dsa/leetcode/` folder) may stay at its old path or land somewhere odd; move it with `git mv` using the table above.
5. Run the checks in the root [README](../README.md#checks) once, then push.

## Reviewing the change

The first commit of the change (`refactor: move phases to the roadmap v2 layout (renames only)`) only renames files and rewrites title-only placeholder READMEs: review it alone with `git show --stat -M <commit>`. Every later commit says in its message what it changes (documentation, tool settings, formatting, small code fixes, CI), so you can merge the commits you want and skip the rest. File contents, `uv.lock`, `.python-version`, the license and the dated entries of `progress-log.md` are untouched by the rename commit.
