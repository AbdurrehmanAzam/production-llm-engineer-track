# Laptop and WSL notes

A short, repo-side version of the roadmap's [Your laptop and light-work mode](roadmap-v2.md#your-laptop-and-light-work-mode) section. The roadmap section holds the sources and the full caveats; the facts below were read on 28 Nov 2026, and what could not be checked is listed at the end.

## The setup

| Item | Value |
| --- | --- |
| Laptop | Lenovo V14 (exact generation, CPU, RAM and SSD are not recorded yet; see "Week 1" below) |
| System | Windows with WSL2 and Ubuntu; the repository lives inside Ubuntu |
| GPU | None that CUDA can use. Lenovo's V14 G4 spec sheets list integrated graphics only (Intel UHD or Iris Xe on the Intel model, AMD Radeon 610M on the AMD model). Other V14 generations were not read |
| Training | Never on the laptop. Every training run and every GPU benchmark goes to a free Colab or Kaggle notebook |
| Local models | About 4B parameters or fewer, in 4-bit, on the CPU, for short bursts (speed not measured on a V14) |

If the laptop changes (for example to a Legion), only the model-size rule changes: read the new spec sheet, check `nvidia-smi` inside WSL if it has an NVIDIA GPU, and raise the size limit. The light-work rules and "training goes to a cloud notebook" stay as they are.

## Week 1: write down the real numbers

Put the results at the top of `progress-log.md`.

- Windows Task Manager, Performance tab: CPU model, total memory, GPU name.
- Inside WSL Ubuntu:

```bash
free -h      # memory WSL can use
lscpu        # processor WSL sees
df -h ~      # free disk space
```

- Open Colab and Kaggle, start a notebook in each, switch it to a GPU, and note which one fails from where you study. Kaggle may need a phone-verified account before it gives a GPU.

## Models that fit (rule of thumb, not tested)

Ollama's library lists these download sizes: `qwen3:1.7b` 1.4 GB, `llama3.2:3b` 2.0 GB, `qwen3:4b` 2.5 GB. It gives no RAM figure. WSL gets about half of Windows memory by default:

| Laptop RAM | WSL gets about | Start with |
| --- | --- | --- |
| 8 GB | 4 GB | `qwen3:1.7b` or `llama3.2:3b` |
| 16 GB | 8 GB | `qwen3:4b` is the ceiling |

A 7B or 8B model downloads at roughly 4 to 5 GB (arithmetic from the ratio above), so run those in a notebook.

## Light-work rules

These are working habits, not requirements from the laptop maker.

1. Use the quietest or balanced power mode. Use the performance mode only for a short burst, and only when plugged in.
2. Never train a model on the laptop, not even a small one. Keep other local jobs, such as an embedding benchmark, under about 30 minutes (a rule of thumb) or split them with a cool-down between sessions.
3. Unload models when you stop. Ollama keeps a model in memory for 5 minutes after the last request by default.
4. Load one model at a time and cap what WSL may take.
5. Send judge runs and big batches to a free cloud tier with synthetic or public data. Use Langfuse Cloud Hobby instead of self-hosting Langfuse.
6. Work on a hard, flat surface with the vents clear.

## Settings to apply once

| Setting | Where | Value |
| --- | --- | --- |
| WSL cap | `%UserProfile%\.wslconfig` in Windows, then `wsl --shutdown` in PowerShell | See the example below |
| Ollama unload | Environment variable `OLLAMA_KEEP_ALIVE` | A short time such as `2m`; `0` unloads right after the reply; `ollama stop <model>` unloads now |
| One model at a time | Environment variable `OLLAMA_MAX_LOADED_MODELS` | `1` |

Example `.wslconfig` for a laptop with 16 GB of RAM:

```ini
[wsl2]
memory=8GB
processors=4
swap=4GB
```

Set `processors` to about half of the logical processors that Task Manager shows: the 4 above suits a chip that shows 8, and the V14 chips in the spec sheets show 2 to 12 threads. On an 8 GB laptop leave `memory` and `swap` out: the default of half of Windows memory gives WSL about 4 GB, and raising it starves Windows. Run fewer containers at a time if WSL runs out of memory.

## Ollama inside WSL

Run Ollama in one place only: inside WSL Ubuntu, so that code there reaches it on `localhost`. Ollama's Linux page gives this install command:

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama serve                       # or: sudo systemctl start ollama, where systemd runs
export OLLAMA_KEEP_ALIVE=2m        # before `ollama serve`; add to ~/.bashrc to keep it
```

Ollama's page does not mention WSL or `OLLAMA_KEEP_ALIVE`; the `~/.bashrc` route is untested.

## Where the files live

Keep the repository inside the WSL file system (for example `~/code/production-llm-engineer-track`), not under `/mnt/c`. Microsoft's WSL file-system page says that for the fastest performance in a Linux command line you should store your files in the WSL file system.

## Notebook workflow (Phases 4 and 8)

1. Put the install cells first: a Colab runtime is temporary and its virtual machines are deleted when idle.
2. Use public or synthetic data only: cloud notebooks run on shared servers.
3. Before the session ends, download the notebook file, the loss curve and the adapter (or save them to Google Drive).
4. Commit the exported notebook to [`projects/kaggle-runs/`](../projects/kaggle-runs/) and write the GPU name in its first cell.
5. If neither service gives a GPU in a given week, leave the QLoRA run for the next week and carry on with the rest of Phase 8.

## What is still unverified

- The exact V14 model: CPU, RAM and SSD size. The roadmap plans for 8 GB and for 16 GB of RAM.
- Whether the V14 is the generation (G4) whose spec sheets were read.
- How fast small models run on the CPU: it was not measured.
- Whether Ollama's Linux install and `OLLAMA_KEEP_ALIVE` work in this WSL Ubuntu.
- Whether the integrated graphics can speed up Ollama or vLLM.
- Whether Docker Desktop's WSL 2 backend obeys `.wslconfig` on this setup.
- Whether Colab and Kaggle open from where you study and give a GPU.
