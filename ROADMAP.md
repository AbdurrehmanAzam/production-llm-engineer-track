# Roadmap

The plan is **roadmap v2**. This page is the map; the full plan (study plans with minutes per resource, labs, gates, the free toolbox and the link audit) is [docs/roadmap-v2.md](docs/roadmap-v2.md). The v1 roadmap is kept in [docs/archive/ROADMAP-v1.md](docs/archive/ROADMAP-v1.md).

## How a phase works

1. Open the phase folder in [phases/](phases/README.md) and read its README: the lab, the gate and an evidence checklist.
2. Study with the video-first resources in the roadmap's Study plan table for that phase and code along. Notes are `.py` files, committed to GitHub.
3. Build the lab. Keep the code in the phase folder, or in [projects/](projects/README.md) when it outgrows the folder.
4. Take the gate without notes. Write one line in [progress-log.md](progress-log.md): date, result and what you missed.
5. Update the status in `phases/README.md` and in the root README table (CI checks that they agree), then move on.

## Rules

- **Free only.** Every tool, course and API route is free; the roadmap states each free tier's limits.
- **Video first.** Docs are the reference you keep open while coding; where no good free video exists, the roadmap says READ.
- **Code every concept.** One commit square a day.
- **Eval first.** No prompt change ships without a passing automated test (Phase 7).
- **No training on the laptop.** Training runs and GPU benchmarks go to free Colab or Kaggle notebooks ([docs/laptop-and-wsl.md](docs/laptop-and-wsl.md)).
- Phase 2 (NeetCode) and Phase 11 (system design) run alongside the other phases, which is why the plan is 44 weeks and not the sum of all phases.

## Where to read more in the roadmap

- [Roadmap map](docs/roadmap-v2.md#roadmap-map): hours, weeks and the gate of every phase.
- [Weekly routine and calendar](docs/roadmap-v2.md#weekly-routine-and-calendar)
- [Absolute exclusions: do not touch](docs/roadmap-v2.md#absolute-exclusions-do-not-touch)
- [Pre-mortem](docs/roadmap-v2.md#pre-mortem)
- [Link audit](docs/roadmap-v2.md#link-audit)

Current status of each phase: [phases/README.md](phases/README.md).
