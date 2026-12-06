# Phase 8 · Model internals, local serving, fine-tuning

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 45 | 4 | Four-model benchmark table; one QLoRA run |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 8](../../docs/roadmap-v2.md#phase-8--model-internals-local-serving-and-fine-tuning). Evidence in the repo today: none yet; the folders are placeholders.

This phase gives you the internals knowledge that separates an engineer who understands models from one who only calls APIs. Byte-pair tokenization explains why context limits exist, why prefix caching saves money, and why some prompts cost more than others. About 45 hours over 4 weeks (v1 allowed 3). Tools: Karpathy's series, Ollama, vLLM, Unsloth with QLoRA, matplotlib.

> **Critical.** Code every line of the three Karpathy videos (micrograd, GPT and the Tokenizer) in a Colab notebook; do not just watch. The tokenizer section alone explains context limits, token pricing and prefix caching, all of which you need for cost control in Phase 10.

**Lab.** Build a benchmark table of 4 models with these columns: tokens per second, peak VRAM in GB, cost per 1K tokens, accuracy rating. Chart it with matplotlib. It proves you understand the cost-quality frontier that every company optimises.

Pick sizes that fit the memory of the GPU your notebook gives you (nvidia-smi prints it), not your laptop. v1 suggested Phi-4, Llama-3.2-3B and Qwen-3 plus one cloud API, but Phi-4 is a 14B model, too big for your laptop and a heavy choice for a free notebook GPU (Unsloth's own minimum for training a 14B model is 8.5 GB). Use a 3B model, a 7B or 8B model in 4-bit, a small Qwen3 and one free-tier cloud model such as a Gemini Flash-Lite. The cost column will read $0 for local and free-tier rows, so add a paid-tier price column from the provider's pricing page, or the chart has no cost axis.

**Gate.** (a) The benchmark table and chart are in the README. (b) A QLoRA run finished once on a 3B or 7B model, with its loss curve saved. (c) Using the tokenizer you built, you can say why text in a less common language such as Urdu usually costs more tokens than the same sentence in English.

**Light-work route.** Run every training job in a free Colab or Kaggle notebook, not on your laptop: the QLoRA fine-tune (Unsloth publishes free notebooks; the catches and starting settings are in [Your laptop and light-work mode](../../docs/roadmap-v2.md#your-laptop-and-light-work-mode)) and every Karpathy code-along (micrograd, the GPT video, the Tokenizer video and any makemore or nanoGPT video). For a code-along, open a new notebook, type along in it, and use a GPU runtime when the video trains the GPT model. Save the notebooks, the loss curve and the adapter, and download them before the session ends. Run the 4-model benchmark in one free Colab or Kaggle GPU notebook as well, so that every row is measured on the same GPU, and write the GPU name that nvidia-smi prints under the table: load one model at a time, free its memory before the next, and write each result to a results file as you go, because a notebook can disconnect. I did not test Ollama or vLLM inside a notebook; if either fails there, measure with the Hugging Face Transformers library instead. Add a fifth row for the small model you actually serve on your V14 CPU, mark its VRAM cell n/a, and note that it ran on a different machine.

## Where the work goes

| Roadmap subsection | Folder |
| --- | --- |
| 8.1 The Karpathy series: code every line (3 weeks) | `8.1-karpathy` (run in a free Colab or Kaggle notebook) |
| 8.2 Local model serving and fine-tuning (1 week) | `8.2-serving` (benchmark and QLoRA run in a notebook) |

**Notebooks.** Every Karpathy code-along, the benchmark and the QLoRA run go to a free Colab or Kaggle notebook, never the laptop ([laptop and WSL notes](../../docs/laptop-and-wsl.md)). Export each notebook to [`projects/kaggle-runs/`](../../projects/kaggle-runs) and write the GPU name in its first cell.

## Evidence checklist

- [ ] Lab committed (code, plus a README section on how to run it)
- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`
- [ ] Exported notebooks committed to `projects/kaggle-runs/` with the GPU name in the first cell

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
