# Docs

| File | What it is |
| --- | --- |
| [roadmap-v2.md](roadmap-v2.md) | The full roadmap: profile, free toolbox, study plan and resources for every phase, calendar, exclusions, link audit and sources |
| [laptop-and-wsl.md](laptop-and-wsl.md) | The Lenovo V14 and WSL2 Ubuntu notes: light-work rules, `.wslconfig`, Ollama in WSL, the cloud-notebook workflow |
| [migration-v1-to-v2.md](migration-v1-to-v2.md) | Old folder to new folder table and how to merge the layout change into a local clone |
| [archive/](archive/) | The v1 roadmap and the old phase READMEs, kept for reference |

## Refreshing the roadmap snapshot

`roadmap-v2.md` is an export of the roadmap document (the first lines say which revision and date). The document is the source of truth. When it changes, export it again and replace this file, keeping the snapshot note at the top. This repository is public, so before you commit a new snapshot remove the University row of the profile table and every other mention of the university (search for its short name).

Each phase README copies that phase's lab and gate from the roadmap. If the roadmap changes a lab or a gate, change the phase README too; the hours, weeks and gates in [phases/README.md](../phases/README.md) are copies as well.
