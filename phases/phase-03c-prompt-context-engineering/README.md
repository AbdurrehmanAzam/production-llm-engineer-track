# Phase 3C · Prompt and context engineering

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 10 | 1 | Prompt optimizer shows a before and after eval score |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 3C](../../docs/roadmap-v2.md#phase-3c--prompt-and-context-engineering). Evidence in the repo today: two empty files, `prompts/loader.py` and `prompts/prompt_optimizer.py`; no templates yet.

Take the DeepLearning.AI prompt course first, then read the Anthropic prompt-engineering guide (two hours) before you write another prompt. I expect that reading to raise output quality in every later phase, and it is the cheapest quality gain on this roadmap; both are my judgement, not a measurement. About 10 hours over 1 week. Patterns: chain-of-thought, ReAct, XML prompts, few-shot, negative prompting, meta-prompting, structured output.

**Lab.** Create a `prompts/` directory with (1) `templates/system_base.yaml`, an XML-structured prompt with `<role>`, `<constraints>`, `<output_format>` and `<examples>`; (2) `loader.py`, a Pydantic V2 model that loads and validates YAML templates; (3) `prompt_optimizer.py`, a meta-prompting loop that sends the failing prompt and its eval score to a model, receives a rewrite, re-scores it, and repeats 5 times. Show the before and after faithfulness scores in the README.

**Free-stack changes.** The rewriting model and the judge can be a local Ollama model (private data) or a Gemini free-tier Flash model (synthetic data), not Claude. DeepEval is taught properly in Phase 7: for this lab read only its Getting Started page and use one faithfulness metric with a local judge. Install Ollama first, inside WSL Ubuntu: docs.ollama.com/linux gives the one-line install command and `ollama serve` to start it (that page does not mention WSL, and I did not test it there). Pull one small model: qwen3:1.7b (1.4 GB download) or llama3.2:3b (2.0 GB) on an 8 GB laptop, and up to qwen3:4b (2.5 GB) on 16 GB. A small local judge is noisier than a large one (see Phase 7), so read its faithfulness score as a trend, not a measurement. The Getting Started page is 30 minutes of the lab's 3 hours. Use 5 test questions, each with a short passage you write as its context, because faithfulness compares the answer with that context.

**Gate.** `loader.py` rejects a malformed template with a clear error, and five optimizer iterations leave a score trend in the README. The score may not rise every round; report what happened.

## Where the work goes

| Roadmap subsection | Folder |
| --- | --- |
| Lab: `prompts/` directory | `prompts/` (YAML templates in `prompts/templates/`, plus `loader.py` and `prompt_optimizer.py`) |

## Evidence checklist

- [ ] Lab committed (code, plus a README section on how to run it)
- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
