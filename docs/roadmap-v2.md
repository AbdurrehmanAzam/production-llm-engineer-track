# LLM Application Engineer Roadmap v2 · 2026 Ultimate Edition

> **Snapshot of the roadmap document, revision 401, exported 29 Nov 2026.** The document is the source of truth; this copy lets the phase READMEs link to exact sections. The university's name is left out of this public copy. Refresh it when the roadmap changes (see [docs/README.md](README.md)).

Your 2026 roadmap rebuilt: the same phases and labs plus four new phases, now free end to end and video first, with every link checked or flagged, a time budget for every resource, and a light-work mode for your laptop. Last checked on 15, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27 and 28 Nov 2026.

## What changed in v2

v2 keeps every v1 phase, lab, gate, badge and checklist, the 37 problems, the five design questions, the weekly routine, the exclusions and the closing line. The audit found that v1's numbers, links and costs did not hold up, so six things changed in the first rewrite; your second request added two more (time per resource and your laptop), and the final checks added one.

| Area | v1 | v2 |
| --- | --- | --- |
| Schedule | The header said about 571 hours, but the phase table summed to 476 hours without Phase 2, and Phases 6, 7 and 9 asked for 17 to 17.8 hours a week against a stated pace of 10 to 15. | 571 hours built bottom-up: 476 from v1's phases, 2 for the Phase 4 attention video, 53 for four new phases and 40 for Phase 2. Every phase runs 10 to 12.8 hours a week: 44 weeks, about 53 with a 20% buffer, with a dated quarter calendar. |
| Cost | Needed paid pieces: the Claude API for extended thinking, OpenAI and Cohere embeddings, Railway, Hugging Face Docker Spaces and Gemini CLI. | Free end to end: local Ollama first, the Gemini free tier second, OpenRouter and Groq as backups; Render, Qdrant, Redis and Langfuse free tiers, each with its catch stated. Paid options sit in a Not required table. |
| Links | The header said 220+ resources; the file holds 141 links. Of 38 single-video links, 17 did not match their title. 17 documentation links sat on addresses that had moved, and 28 of 37 LeetCode slugs could not be confirmed. | Every link is checked or tagged, and none of the 17 mismatched videos is used. All 37 LeetCode addresses came back in live searches on 25 Nov 2026. See Link audit. |
| Facts | Ten claims were wrong or stale, from two algorithm complexities and the OWASP list year to `budget_tokens` and the free status of Railway, Gemini CLI and Hugging Face Docker Spaces. | Corrected where each topic is taught, and listed under Link audit. |
| Teaching order | The Phase 1 lab asked for a green Actions badge before Actions was taught, and Phase 4 had no video on attention. | Phase 1.5 teaches the Actions basics first, and Phase 4.4 adds the attention video, which closes the Phase 4 gate. |
| New phases | 14 phases. | 18: Phase 3D AI-assisted coding with free tools (6 h), Phase 7B eval engineering and red-teaming (20 h), Phase 9B agent protocols and the SDK landscape (12 h), and Phase 13 launch, job search, open source and the FAU MSc gap check (15 h). |
| Time per resource | Resources were listed with day counts per subsection and no time per resource. | Every phase has a Study plan table: minutes per resource, the week to take it in, optional rows marked, and a split of the phase's hours into study, practice, lab, gate and review. The rules are under How to use it. |
| Hardware | One laptop: an RTX 4060 with 8 GB of VRAM. | Adds a light-work mode for your laptop: no model training on it, free Colab or Kaggle notebooks for every training run, and settings that cap WSL and unload models. The Legion plan from your second request was removed on 19 Nov, because you do not have that laptop. On 28 Nov you said your laptop is a Lenovo V14 under WSL2 Ubuntu, whose spec sheets list integrated graphics only, so the plan no longer assumes an RTX 4060: the laptop serves small models (about 4B parameters or fewer) on its CPU, and the benchmark, vLLM and every fine-tune run in free cloud notebooks. |
| Final review | Not a v1 problem: these were errors in v2's own first draft. | A last check against official pages corrected the Docker pull window (200 per 6 hours, not per day), FAU's tuition for non-EU students (4,000 euros a semester from summer 2027), FAU's GRE rule (by nationality, with the Mathematics Subject Test), the Qdrant free-cluster inactivity rule (suspended after 1 week) and the Hugging Face Spaces wording (one free exception). A further read on 15 Nov 2026, with fixes applied on 16 to 21 Nov, corrected contradictions inside the plan: the Phase 2 timing (three new problems a week, 40 minutes each), weeks 1 to 13 running 13 to 15.6 hours, the WSL and Docker wording, four badges that disagreed with their minutes, the Phase 1 pytest forward reference, the Phase 5B vector-store setup, the Phase 8.1 duration and the Vercel terms wording. On 18 Nov the English row of the FAU table was corrected: FAU's language page gives no scores and points to its orientation guide, which lists them, and ETS has reported TOEFL iBT on a 1 to 6 scale since 21 Jan 2026. On 22 Nov the FAU GRE and costs rows were updated from ETS's and FAU's own pages: the Mathematics Subject Test is still offered, the 4,000 euro tuition is confirmed, and a tuition waiver row was added. On 23 Nov the DeepLearning.AI, LangChain Academy, Qdrant and Ollama pages were read again: the LangChain Academy course is confirmed free, and a note on DeepLearning.AI's beta and course totals was added. On 24 Nov the Gemini, OWASP and GitHub pages were read again: Google's release notes limit the 2.5 models to existing users and tell new projects to use 3.5 Flash-Lite or 3.8 Flash, OWASP's own list page confirms the ten risk names, and the GitHub student-pack row now lists the requirements. On 25 Nov the Docker, Vercel, OpenRouter, Groq, Copilot and Gemini CLI pages were read again: the numbers held, but Copilot Free and Student now carry a GitHub AI Credits allowance, Google's own announcement confirms that Gemini CLI stopped serving free-tier individual accounts on 18 Jun, and the Groq page names both plans in its table header, so the Groq row now says which numbers I cannot attribute. On 25 and 26 Nov all 37 LeetCode addresses were matched against live search results and 26 of the 37 pages opened in my reader. On 26 Nov the OWASP detail pages for all ten risks were read; the LLM02, LLM03 and LLM07 rows of the Phase 7 table were widened to match them, and the Sources note on LLM08 was corrected (its page uses the phrase system prompt leakage once). The calendar example now starts on 30 Nov. On 27 Nov the Cloudflare, Docker, Ollama, Cursor, Windsurf and MCP SDK pages were read: Cloudflare's own pages now tell new projects to start on Workers, so Phase 12 deploys the portfolio there (it had said Pages); the EmbeddingGemma and Qwen3-Embedding facts were filled in from Ollama's pages and the model makers' pages; and the notes on the Anthropic Academy price, the Docker WSL memory cap, Cursor and Windsurf were sharpened. The MCP SDK's own documentation still gives the Phase 3 install command. On 28 Nov your message said the laptop is a Lenovo V14, not an RTX 4060 machine, so the hardware premise was rewritten: no local GPU is assumed, small models run on the CPU, the benchmark and vLLM move to cloud notebooks, and the plan now names WSL Ubuntu. Lenovo's V14 G4 spec sheets, Ollama's model and Linux pages, the vLLM quickstart and Microsoft's WSL file-system page were read for it (see Sources). See Sources re-checked on 10 Nov 2026, which also lists the later re-reads. |

Every phase has a Gate with a pass test, listed in the Roadmap map, and most also have a Lab. v1 resources that were dropped or replaced are usually explained in the phase that used them: look for sentences that begin with v1.

## Student profile and current status

| Field | Detail |
| --- | --- |
| Name | Muhammad Abdurrehman Azam |
| Track | LLM Application Engineer (Track A): RAG · Agents · LLM APIs · Evals · FastAPI · LiteLLM · MCP |
| Goal | First job as an AI / LLM Engineer within 12–15 months, then the MSc in AI at FAU Erlangen-Nürnberg |
| Languages | Native Urdu/Hindi, fluent English. CampusX (Hindi/Urdu) stays as native-language reinforcement for DSA and ML |
| Hardware | Lenovo V14 laptop under WSL2 Ubuntu (your message of 28 Nov; the exact model, CPU and RAM are not in your profile). The V14 G4 spec sheets I read list integrated graphics only, so this plan assumes no NVIDIA GPU. Light-work mode: no model training on the laptop; small Ollama models run on the CPU for short bursts, free; every training run and every GPU benchmark goes to a free Colab or Kaggle notebook (see Your laptop and light-work mode) |
| Tools | Python 3.12 · uv · VS Code + Continue.dev + Cursor · WSL2 (Ubuntu) · Git · GitHub |
| Pace | 10–15 hours a week |
| Status (2026-05-30) | Phase 1 ✅ · Phase 2 🔄 (3 problems) · Phase 3 ✅ · Phase 3B ✅ |

That status is five months old: update it before you start Phase 3C. Phase 3B appears in your v1 status but v1 never defines it, so v2 keeps your line as written; write one line under the table on what it covered, because the plan does not schedule it.

## How to use it

Work one phase at a time, in order. Most phases give you a lab to build; every phase gives you a gate that proves you are done and a checklist of resources. Tick the boxes as you go.

| Rule | What it means |
| --- | --- |
| Free only | Every tool, course and API route below costs nothing, except that two rows are tagged price unconfirmed (the Groq limits and one optional academy); neither is needed to pass a gate. Where a free tier has limits or can change, the row says so. DeepLearning.AI's course pages say access is free for a limited time during its platform beta; its homepage lists watching every course video under the Free plan and hands-on coding labs and practice quizzes under Pro, so count on the videos, not the labs (see rule 8 under How much to read and watch). Paid options appear only under "not required". |
| Video first | Each topic starts with a video course or lecture. Docs are the reference you keep open while you code. Where no good free video exists, the row says READ. |
| Code every concept | Notes live in .py files committed to GitHub, not in a text file. One green commit square a day. |
| Eval first | No prompt change ships without a passing automated test (Phase 7). |

CampusX (Hindi/Urdu) stays as an optional second explanation for Python, OOP, Pandas, DSA and ML.

### Action badges (kept from v1)

| Badge | What to do |
| --- | --- |
| WATCH ALL | Watch every minute at 1x to 1.25x and code along. |
| SELECTIVE | Watch or read only the parts the note names. Skipping the rest is correct. |
| PRACTICE | Hands-on only: write real code or use the interactive site, then commit. |
| READ | Read fully and keep the tab open while you code. |
| SKIM | Lighter reference. Read the headings first; open it when the main resource is unclear. |

### Check tags

| Tag | Meaning |
| --- | --- |
| no tag | The page was opened, or its URL came back from a live search with a matching title, on 31 Oct to 1 Nov 2026 (on 10 Nov 2026 for the pages under Sources re-checked on 10 Nov 2026). |
| \[v1, unchecked\] | Carried over from your v1 roadmap. My tools could not reach it, so it may have moved. |
| \[price unconfirmed\] | The official page does not state the price or, for an API, the free-plan limits. Check before you enrol or depend on it. |

For a single YouTube video, no tag means the video ID resolved to the exact title shown; playlist and channel pages could not be opened, and Link audit explains how they are marked. Search results do not show channel names, so a channel comes from the title or the well-known series. Skim the first minute before you commit hours.

### How much to read and watch

Every phase has a Study plan table that says how much of each resource to take, in minutes, and in which week of the phase (Wk). A phase's hours split into study (the table), practice (the exercises and the `.py` file you write for each concept, as Code every concept asks), lab, gate and review. The minutes in a table include pausing and typing along.

| Badge | How much to take | Time budget |
| --- | --- | --- |
| WATCH ALL | Every minute at 1x to 1.25x. Pause to type and run the code | About the video's printed length: playing at 1.25x saves 20%, and the pauses use it. Videos you code along line by line (Phase 8's Karpathy series) get 1.5 to 2 times their length |
| SELECTIVE | Only the parts the note names | The table counts those parts only. Where the length is unknown, it gives a cap |
| READ | The sections the note names, running each snippet. Stop when you can do the lab step | 15 to 45 minutes for a page or an article, up to 60 for a long guide; the table gives the number |
| SKIM | Headings, first lines and code samples. No notes | 15 minutes, hard stop |
| PRACTICE | The exercises, then commit | The minutes in the table; stop at the scope named |

Rules:

1. Do the core rows in order. Bracketed rows are optional, sit outside the phase's hours and fill a gap you found while coding. Never take one before the core rows.
2. A cap is a stop. At the cap, stop even mid-video and write one line in progress\_log.md on what you did not follow. Look it up in Sunday's review only if the lab needs it.
3. If a resource without a cap runs past 1.5 times its budget, stop the same way. A row with a cap stops at the cap, and the minutes for code-along videos already include the typing time.
4. Never watch for more than 90 minutes in a row, and take a 5-minute break at least once an hour.
5. During a code-along, pause every 10 to 15 minutes and type the idea from memory before you play on. Rules 2 to 5 are my working habits, not research findings.
6. Video first, then the docs page you keep open while you code.
7. For Phases 1 and 3, take the gate cold first (about 1 hour each). If you pass it, skip that phase's study rows.
8. The minutes are my budgets, not measured lengths. Course pages state their own lengths and the tables use them; for everything else I used the usual length of that kind of resource, and YouTube could not be opened to check. Skim a video's first minute before you commit to it. DeepLearning.AI's own pages disagree on course lengths: the MCP page shows a total of 1 h 58 min, its own lesson list adds up to 113 minutes (93 of video, a 10-minute reading and a 10-minute graded quiz), and the table uses 1 h 38 min. The budgets here cover the video and leave out the reading and the quiz. If the labs move to Pro, code along from what the video shows.
9. A week follows the weekly routine: Monday, Wednesday and Friday sessions (1.5 to 2 hours) take one or two table rows each plus the practice for that topic; Tuesday and Thursday are lab sessions; Saturday is for the capstone or portfolio work; Sunday is review.

## Free toolbox

Every tool here has a free route that fits a student laptop with no dedicated GPU (your Lenovo V14). Limits are as read on 1 Nov 2026; free tiers change, so re-check before you depend on one.

### Build and run locally

| Tool | Use it for | How it stays free | Source |
| --- | --- | --- | --- |
| uv | Python projects, packages, scripts | Free command-line tool | [uv docs](https://docs.astral.sh/uv/guides/projects/) |
| VS Code + Continue.dev | Editor plus an open-source AI assistant | Free; point Continue at local Ollama or a free API key | [Continue docs](https://docs.continue.dev/intro) |
| WSL2 | Linux on Windows for Docker Desktop and vLLM | Windows feature | [Microsoft guide](https://learn.microsoft.com/windows/wsl/install) |
| Docker Desktop | Containers and docker-compose | Free under Docker Personal for individuals, students, educators and firms under 250 staff and $10M revenue; 200 Docker Hub pulls every 6 hours when signed in (100 for an anonymous IP address) | [Docker Personal](https://www.docker.com/products/personal/) |
| Ollama | Local chat, embedding and reasoning models | Free; runs on your CPU (small models) or in a cloud notebook | [Embedding models post](https://registry.ollama.ai/blog/embedding-models), [thinking docs](https://docs.ollama.com/capabilities/thinking) |
| vLLM | OpenAI-compatible model server | Free, self-hosted | [Quickstart](https://docs.vllm.ai/en/latest/getting_started/quickstart/) |
| Unsloth | QLoRA fine-tuning, run in a free Colab or Kaggle notebook | Free. 4-bit minimum VRAM: 3B 3.5 GB, 7B 5 GB, 8B 6 GB, 9B 6.5 GB, 11B 7.5 GB, 14B 8.5 GB (the page calls these "the absolute minimum") | [Requirements](https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements.md) |
| FastAPI + Pydantic | API layer and validation | Free libraries; FastAPI 0.135 and later has built-in Server-Sent Events | [FastAPI SSE](https://fastapi.tiangolo.com/tutorial/server-sent-events/) |
| Qdrant | Vector search with built-in hybrid queries | Run it in Docker; cloud free tier is 1 GB RAM, 0.5 vCPU and 4 GB disk, without high availability or backups, and an inactive free cluster is suspended after 1 week and deleted after 4 weeks (Qdrant's cluster documentation) | [Qdrant plans](https://qdrant.tech/pricing/comparison/) |
| pgvector | Vectors inside Postgres | Free Postgres extension | [pgvector on PGXN](https://pgxn.org/dist/vector) |
| Redis | Semantic cache and episodic memory | Run it in Docker; Redis Cloud free plan is 30 MB, 30 connections, 100 ops/s, 5 GB bandwidth a month | [Redis Cloud plans](https://redis.io/docs/latest/operate/rc/subscriptions/view-essentials-subscription/essentials-plan-details/) |

### Quality, safety and observability

| Tool | Use it for | How it stays free | Source |
| --- | --- | --- | --- |
| LiteLLM | One API for many models, budgets, spend logs | Free, self-hosted. Spend tracking needs a database; the spend report and tag-based tracking are Enterprise features | [Cost tracking docs](https://docs.litellm.ai/docs/proxy/cost_tracking.md) |
| Langfuse | Tracing, prompt management, evals | Self-hosting is free (Docker Compose). Cloud Hobby plan: 50k units a month, 30 days of data, 2 users | [Pricing](https://langfuse.com/pricing.md), [self-hosting](https://langfuse.com/docs/self-hosting) |
| DeepEval | Eval metrics and CI gates | Free Python library. Its metrics call a judge model, so point it at a free or local one | [DeepEval docs](https://deepeval.com/docs/getting-started) |
| promptfoo | Prompt tests and red-teaming | Free command-line tool | [Intro](https://promptfoo.dev/docs/intro/) |
| Guardrails AI | Output validation | Free open-source library | [GitHub](https://github.com/guardrails-ai/guardrails) |
| Docling, Unstructured | Document parsing | Free open-source libraries | [Docling](https://docling-project.github.io/docling/getting_started/quickstart/), [Unstructured](https://docs.unstructured.io/open-source/core-functionality/partitioning) |
| FlashRank | CPU cross-encoder reranking | Free; no API key | [GitHub](https://github.com/PrithivirajDamodaran/FlashRank) |
| bm25s | Fast BM25 keyword search | Free library | [Paper](https://arxiv.org/html/2407.03618v1) |
| tiktoken | Token counting | Free library | [GitHub](https://github.com/openai/tiktoken) |
| slowapi | Rate limiting for FastAPI | Free library | [GitHub](https://github.com/laurentS/slowapi) |

### Accounts and hosting

| Service | Use it for | What is free, and the catch | Source |
| --- | --- | --- | --- |
| GitHub | Code, CI, green squares | Copilot Free gives 2,000 completions a month; Copilot Student is free for verified students | [Copilot plans](https://docs.github.com/en/copilot/get-started/plans) |
| Hugging Face Hub | Models, datasets, model cards | Free account. Static Spaces are free for everyone. Gradio and Docker Spaces run on compute and need a paid plan to create (PRO for a personal account), even though CPU Basic hardware (2 vCPU, 16 GB) has no hourly cost. The one exception: a free personal account in good standing can host up to 2 Gradio Spaces on ZeroGPU | [Spaces overview](https://huggingface.co/docs/hub/spaces-overview) |
| Render | Live demo of the capstone API | Free web service: 750 instance hours a month, sleeps after 15 idle minutes, about 1 minute cold start. Free Postgres expires after 30 days | [Render free](https://render.com/docs/free) |
| Cloudflare | Portfolio site | Static asset requests are free and unlimited; Workers free plan is 100,000 requests a day | [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/index.md) |
| Vercel Hobby | Portfolio alternative | Free, for personal or non-commercial use under Vercel's terms (section 4) | [Hobby plan](https://vercel.com/docs/plans/hobby) |

### Not required (paid or not really free)

| Item | Why it is out |
| --- | --- |
| Claude API | Paid. Anthropic docs are free to read, so they stay as reading. |
| OpenAI and Cohere embeddings | Paid per token. Ollama embeddings cover the same labs. |
| Gemini Pro models | Not available on the free tier (3.1 Pro Preview); Google's release notes of 18 Sep 2026 limit access to the 2.5 models to users who have actively used them in the past, so a new account should not plan on 2.5 Pro. Google's latest-model page (27 Oct 2026) says its newest model, Gemini 4 Argon, is not on the free tier either. Flash and Flash-Lite are free. |
| Hugging Face Docker and Gradio Spaces | Need a paid plan (PRO for a personal account); the one free exception is up to 2 Gradio Spaces on ZeroGPU. Use Static Spaces or Render. |
| Railway | The free plan is $1 of credit a month; the trial is a one-time $5 grant. Too small for a capstone that runs all week. [Plans](https://docs.railway.com/pricing/plans) |
| Gemini CLI | Free access for personal accounts ended on 18 Jun 2026 when Antigravity CLI replaced it. Google's announcement (blog post of 19 May 2026, repository notice of 18 Jun) says Gemini CLI stopped serving free-tier individual accounts that day, although the notice page's body still shows the old free limits. [Notice](https://geminicli.com/docs/resources/quota-and-pricing/) |

## Free LLM access ladder

Use the lowest rung that works. Never build something that only runs on a free tier you cannot replace: every rung below the first can change or vanish, as Gemini CLI's free access did in June 2026.

| Rung | What you get | Limits as read on 1 Nov 2026 | Use it for | Source |
| --- | --- | --- | --- | --- |
| 1. Local Ollama | Models that run on your own laptop (on the CPU, for a V14) with no account and no quota | Your RAM and CPU speed. Stay at about 4B parameters or smaller in 4-bit (my rule of thumb; I did not measure it on a V14), with short contexts, and unload the model when you stop | Daily development, embeddings, private data, thinking-mode experiments | [Ollama thinking docs](https://docs.ollama.com/capabilities/thinking) |
| 2. Gemini API free tier | Gemini 3.8 Flash, 3.6 Flash, 3.5 Flash-Lite and 3.1 Flash-Lite at no cost | No current Pro model on the free tier: Gemini 3.1 Pro Preview is not available, and Google's release notes of 18 Sep 2026 limit access to the 2.5 models to users who have actively used them in the past, so a new account should not plan on Gemini 2.5 Pro. Google's latest-model page (27 Oct 2026) says its newest model, Gemini 4 Argon, is not on the free tier either. Rate limits are not on the pricing page; read them in your AI Studio project. Reports dated Sept and Oct 2026 give 5 requests a minute and 20 a day for 3.8 Flash and 3.6 Flash, and 10 a minute and 500 a day for the two Flash-Lite models (secondary sources and a user post on Google's developer forum, see Sources re-checked on 10 Nov 2026, which also lists the 24 Nov re-read), so use Flash-Lite for anything that loops. Free-tier content is used to improve Google products | Routing tests, the CI judge, the capstone's cheap model. Synthetic or public data only | [Gemini pricing](https://ai.google.dev/pricing) |
| 3. OpenRouter free models | Models whose ID ends in :free | 20 requests a minute; 50 a day, or 1,000 a day once you have bought at least 10 credits | Trying other model families | [Limits](https://openrouter.ai/docs/api-reference/limits) |
| 4. Groq | Fast hosted open models | The rate-limit page I opened calls its table the Developer plan's base limits, although the web version's table header also reads Free Plan Limits, so I cannot say which plan the numbers belong to. For gpt-oss-120b it lists 30 requests a minute, 1,000 a day, 8,000 tokens a minute and 200,000 tokens a day. Your own limits are on the limits page in your account settings \[price unconfirmed\] | Speed demos | [Groq limits](https://console.groq.com/docs/rate-limits.md) |
| 5. GitHub Copilot | Editor assistant | Free plan: 2,000 completions a month. Student plan: free for verified students, with unlimited completions and auto model selection only. Both plans carry an allowance of GitHub AI Credits, and the pages give no amount for it | Phase 3D coding help | [Copilot plans](https://docs.github.com/en/copilot/get-started/plans) |
| 6. Student programs | GitHub Student Developer Pack | GitHub's docs (read on 24 Nov 2026, linked in Sources) ask for a personal GitHub account, an age of at least 13, enrolment in a degree- or diploma-granting programme and proof of current student status: a photo of a school ID showing current enrolment, a class schedule, a transcript or an enrolment verification letter. They carry no country notes, and I could not check whether your university's documents are accepted, so treat it as a bonus, not a dependency | Extras | [GitHub Education](https://github.com/education/students) |

### Rules for free tiers

- Keep one provider switch (LiteLLM, Phase 10) so a quota change is a config edit, not a rewrite.
- Anything private goes to rung 1 only. Rung 2 content may be used to improve Google products.
- Free hosted APIs may not serve every country. Check each provider's supported-regions page before you build on it. Ollama needs no network after the model download.
- Log tokens per call from day one. It tells you what the same work would cost on a paid plan.

### If a site is blocked where you are

I cannot tell which of these sites open from where you study, so in week 1 open one link each from YouTube, GitHub, Docker Hub, Hugging Face, PyPI and the Gemini API page, start a Colab notebook and a Kaggle notebook and switch each to a GPU, and note which fail. Every video row names a doc, course or lecture alternative where one exists; some rows have none (for example Essence of Linear Algebra, Essence of Calculus and How I use LLMs), so if YouTube is blocked for you, those are the ones to replace. Imperial College's guidance for people working in China lists Google services such as Gmail, Maps and Docs, and YouTube, as blocked (the text I read shows no date), and I found no source on whether Colab or Kaggle open there. If neither opens for you, the Alibaba Cloud row in the cloud GPU table is a China-hosted fallback for training. Ollama runs offline after the model download. For Python packages, the Tsinghua TUNA mirror documents a PyPI mirror setup: [TUNA PyPI help](https://mirror.tuna.tsinghua.edu.cn/help/pypi). Third-party re-uploads of videos exist, but I did not check any, so treat them as unofficial.

## Your laptop and light-work mode

You work on a Lenovo V14 under WSL2 Ubuntu (your message of 28 Nov). Light-work mode keeps the laptop on light work: it edits code, runs small scripts and tests, and serves a small model on the CPU for short bursts, but it never trains a model. Every training run goes to a free cloud notebook on Colab or Kaggle, and only Phase 8's QLoRA run is a long, sustained GPU job, so the notebook route below matters most there. With no dedicated GPU, the RAM and CPU of the laptop set the model sizes you can serve: about 4B parameters or fewer in 4-bit. Anything larger, every GPU benchmark and every training run goes to a free cloud notebook or a free API tier.

### What this roadmap assumes about your laptop

| Item | Your laptop |
| --- | --- |
| GPU | Integrated graphics only, as far as I could tell. Lenovo's spec sheets for the V14 G4 (linked in Sources) list Intel UHD or Iris Xe graphics on the Intel model (IRU) and AMD Radeon 610M on the AMD model (AMN), all sharing system memory. I did not read other V14 generations. No NVIDIA GPU, so no CUDA on the laptop |
| CPU | Not in your profile. The same spec sheets list Intel Core i3-1315U (8 threads), i5-1335U and i7-1355U (12 threads) on the IRU, and AMD Athlon Silver 7120U (2 threads), Athlon Gold 7220U (4), Ryzen 3 7320U and Ryzen 5 7520U (8 each) on the AMN. Task Manager shows which one you have |
| RAM and SSD | Not in your profile. The spec sheets list 8 GB or 16 GB of RAM: on the Intel model 8 GB soldered plus an 8 GB module, or 16 GB soldered with one empty slot; on the AMD model 8 GB or 16 GB soldered and not upgradable. Storage is an M.2 SSD of up to 512 GB. This doc plans for 8 GB and for 16 GB of RAM, so check which you have |
| Effect on this roadmap | Models of about 4B parameters or fewer in 4-bit run on the CPU in short bursts; I did not measure the speed on a V14. Every training run, every GPU benchmark and every vLLM run, including QLoRA on a 3B to 7B model, runs in a free cloud notebook |

**Check your real numbers in week 1.** Task Manager's Performance tab shows your CPU model, total memory and GPU name. Inside WSL Ubuntu, `free -h` shows the memory WSL can use, `lscpu` the processor it sees and `df -h ~` the free disk space. Write all of them at the top of your progress log.

**Models that fit.** Ollama's library pages list these download sizes: qwen3:1.7b 1.4 GB, llama3.2:3b 2.0 GB and qwen3:4b 2.5 GB (pages linked in Sources, read on 28 Nov 2026); they give no RAM figure. My rule of thumb, which I did not test: with 8 GB of RAM, where WSL gets about 4 GB by default, start with qwen3:1.7b or llama3.2:3b; with 16 GB, qwen3:4b is the ceiling. By the same size-per-parameter ratio a 7B or 8B model downloads at roughly 4 to 5 GB (my arithmetic), so run those in a notebook, not on the laptop.

**If you move to a Legion.** I do not know which model you would buy. Read its spec sheet, check what `nvidia-smi` reports in WSL if it has an NVIDIA GPU, and raise only the model-size rule above. The light-work rules and the rule that every training run goes to a cloud notebook stay as they are, because you said you would not train on it either.

### Light-work rules

These are my working habits, not requirements from your laptop maker, whose guidance on heat and batteries I did not read. Heat can wear fans and batteries over the years, so keeping the laptop on light work is a sensible choice.

1. Study and code in your laptop's quietest or balanced power mode. Use its performance mode only for a short burst, and only when plugged in.
2. Never train a model on the laptop, not even a small one. Run every training job in a free cloud notebook (Colab or Kaggle): the QLoRA run and every Karpathy code-along in Phase 8, and the NumPy network code-along in Phase 4. Keep other local jobs, such as an embedding benchmark, under about 30 minutes, or split them into sessions with a cool-down between them. The 30 minutes is my rule of thumb.
3. Unload models when you stop. Ollama keeps a model in memory for 5 minutes after the last request by default.
4. Load one model at a time, cap what WSL may take, and check Docker Desktop's own resource settings (the WSL and Ollama settings are below).
5. Send judge runs and big batches to a free cloud tier with synthetic or public data (Phases 7 and 7B). Use Langfuse Cloud Hobby instead of self-hosting it: a self-hosted Langfuse runs two application containers plus Postgres, ClickHouse, Redis or Valkey and blob storage.
6. Work on a hard, flat surface with the vents clear, and, if your laptop has a battery charge limit setting, turn it on when the laptop stays on a desk.

### What loads the laptop, phase by phase

| Phases | What runs | Load | Light-work route |
| --- | --- | --- | --- |
| 1, 2, 3, 3C, 3D, 4, 5, 11, 12, 13 | Editor, terminal, browser and small scripts; short Ollama tests in 3C and 3D | Low | Nothing to change, except that the NumPy network code-along in Phase 4 runs in a Colab notebook. Unload the model when a session ends |
| 5B, 6 | Document parsing, small Ollama embedding models, Qdrant and Redis in Docker, a benchmark of 3 or more embedding models | Medium, in bursts | Start with a small corpus, run the benchmark once and save the results to a file. Embedding models are small, so a small corpus should take minutes, not hours (I did not time it on a V14) |
| 7, 7B | Docker and FastAPI; CI runs on GitHub's servers; a judge model for DeepEval; 100 traces; promptfoo red-team runs | Medium | Use the Gemini free-tier judge with synthetic data (see the note called The CI judge in Phase 7); keep any local judge run to a few test questions, because CPU-only generation is slow (I did not time it on a V14). A free-tier Flash-Lite model is reported at 500 requests a day and one trace can cost several judge calls, so count the calls before a 100-trace run and spread it over days |
| 8 | Karpathy code-alongs, a 4-model benchmark, one QLoRA run | High, for any training, which stays off the laptop | Run the benchmark, the QLoRA fine-tune and every Karpathy code-along in a free Colab or Kaggle notebook (below); the laptop only edits files and starts notebooks |
| 9, 9B | LangGraph, Qdrant, Redis, Langfuse; an optional small local Qwen3 thinking model | Medium | Use the Gemini free tier for the reasoning path and Langfuse Cloud Hobby for traces |
| 10 | The capstone stack in Docker Compose, then the demo on Render | Medium | Start only the services you are testing (on 8 GB of RAM, two or three at a time is my estimate, not a measurement), and deploy in week 5 so the demo runs on Render, not on your laptop |

### Settings to apply once

| Setting | Where | Value | Why |
| --- | --- | --- | --- |
| WSL cap | `%UserProfile%\.wslconfig`, then `wsl --shutdown` | The example below | The defaults are half of Windows memory, all logical processors, and swap of 25% of memory ([Microsoft](https://learn.microsoft.com/en-us/windows/wsl/wsl-config)) |
| Ollama unload | Environment variable `OLLAMA_KEEP_ALIVE`, or `keep_alive` in a request | A short time such as `2m`; `0` unloads right after the reply; `ollama stop <model>` unloads now | The default is 5 minutes, and a request's `keep_alive` overrides the variable ([Ollama FAQ](https://github.com/ollama/ollama/blob/main/docs/faq.mdx)) |
| One model at a time | Environment variable `OLLAMA_MAX_LOADED_MODELS` | `1` | The default is 3 times the number of GPUs, or 3 for CPU-only ([Ollama FAQ](https://github.com/ollama/ollama/blob/main/docs/faq.mdx)) |

Example `.wslconfig` for a laptop with 16 GB of RAM:

```ini
[wsl2]
memory=8GB
processors=8
swap=4GB
```

Set `processors` to about half of the logical processors that Task Manager shows on its Performance tab, and lower `memory` only if WSL takes too much. On a 16 GB laptop the memory and swap lines repeat the defaults, so only the processors line caps anything; 8 suits a CPU that shows 16 logical processors, but the V14 chips in the spec sheets show 2 to 12 threads, so use half of your own number (4 to 6 on the Core i3 to i7 and Ryzen chips). Save the file, run `wsl --shutdown`, then start WSL again. Docker Desktop's WSL 2 backend runs inside WSL, so I expect this cap to cover your containers too. Docker's WSL 2 best-practices page (updated 26 Mar 2026) tells you to limit memory, CPU and swap through the WSL configuration, but it does not say in so many words that containers obey it, and forum users report Docker Desktop going past the limit. Watch Task Manager while Docker runs, and check Docker Desktop's settings page.

**On an 8 GB laptop**, leave `memory` and `swap` out of the file: the default of half of Windows memory gives WSL about 4 GB, and raising it starves Windows. If WSL runs out of memory, run fewer containers at a time instead (my rule of thumb, not measured on a V14).

**Ollama inside WSL.** Run Ollama in one place only, inside WSL Ubuntu, so that your code there reaches it on localhost; I did not test a Windows-side Ollama from WSL. Ollama's Linux page (docs.ollama.com/linux, linked in Sources) gives `curl -fsSL https://ollama.com/install.sh | sh` to install, `ollama serve` to start it (or `sudo systemctl start ollama` where systemd runs) and `sudo systemctl edit ollama` to add an `Environment=` line under `[Service]` (its example is `OLLAMA_DEBUG=1`). The page does not mention WSL or `OLLAMA_KEEP_ALIVE`; setting that variable the same way is my guess, and I did not test it on WSL. Without systemd, `export OLLAMA_KEEP_ALIVE=2m` in `~/.bashrc` before you run `ollama serve` is the simplest route (mine, untested).

**Where your files live.** Keep your repository inside the WSL file system (for example in your home folder), not under `/mnt/c`: Microsoft's WSL file-system page (linked in Sources) says that for the fastest performance when you work in a Linux command line, you should store your files in the WSL file system.

### Free cloud GPU: where every training run goes

| Service | What it gives | Catches |
| --- | --- | --- |
| Google Colab, free | A GPU runtime. Google's FAQ does not name the GPU; users report a T4 | Usage is not guaranteed and limits change without notice; a session lasts at most 12 hours and idle sessions time out ([Colab FAQ](https://research.google.com/colaboratory/intl/en-GB/faq.html)) |
| Kaggle Notebooks | T4 or P100-class GPUs and 12-hour sessions | A weekly GPU quota that floats. Kaggle's own post announcing it says it may give more than 30 hours depending on demand (linked in Sources). A secondary source says the quota in your account settings is commonly around 30 hours, a figure that is not from Kaggle ([gpuperhour.com, 21 Sep 2026](https://gpuperhour.com/blog/free-cloud-gpus-and-credits)) |
| Alibaba Cloud PAI-DSW, new-user trial (a China-hosted fallback) | DSW (interactive modeling) instances on a 24 GB A10 or a V100 GPU. The trial grants 750 compute-hours over 3 months, and an A10 instance uses 6.991 of them per hour, about 107 hours of A10 time | New users only, one claim per real-name-verified user, and the page is in Chinese; I did not check whether a foreign passport passes that verification. An instance still running when the trial ends switches to pay-as-you-go billing, so stop it after every session (page last modified 19 Oct 2026; linked in Sources) |

Unsloth publishes free notebooks for Colab and Kaggle, and its guide recommends beginners start with them ([Unsloth guide](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide)). Its quick-run settings are `max_seq_length = 2048`, `per_device_train_batch_size = 2`, `gradient_accumulation_steps = 4`, `max_steps = 60`, `learning_rate = 2e-4` and `load_in_4bit = True`. For a full run it suggests `num_train_epochs = 1` and says 1 to 3 epochs are recommended to avoid overfitting. Treat these as a starting point, not tuned values. Cloud notebooks run on shared servers, so use public or synthetic data only.

**Using a notebook.** A Colab runtime is temporary: Google's FAQ says virtual machines are deleted when idle for a while and have a maximum lifetime, and it advises setup cells that reinstall libraries and reload files. Put your install cells first, and download your notebook file, the loss curve and the adapter (or save them to your Google Drive, which Colab can mount) before the session ends. If neither service gives you a GPU in a given week, leave the QLoRA run for the next week and carry on with the rest of Phase 8. In week 1 open Colab and Kaggle, start a notebook in each, switch it to a GPU and note which one fails from where you study; I could not open Kaggle's documentation pages, but two course pages (fast.ai and Neuromatch, not Kaggle's own) say a Kaggle account must be phone-verified before it can use a GPU, so verify your phone number first. If neither Colab nor Kaggle opens from where you study, use the Alibaba Cloud row of the table above.

### What I could not verify

- Your exact V14 model: the CPU, RAM and SSD are not in your profile, so this doc plans for 8 GB and for 16 GB of RAM and assumes no SSD size; check free space before you pull models or Docker images.
- Chip temperature limits for your CPU: I did not look any up for your laptop, so this doc gives none. Check Lenovo's guidance.
- Whether your V14 is the generation I read: the two spec sheets I opened are for the G4 (Intel IRU, last modified 20 Mar 2023; AMD AMN, 9 Feb 2023), and a later generation may differ.
- How fast small models run on your CPU: I did not measure it, and Ollama's model pages give download sizes, not RAM use or speed.
- Whether Ollama's Linux install and `OLLAMA_KEEP_ALIVE` work in your WSL Ubuntu: Ollama's Linux page does not mention WSL, and I did not test it.
- Whether your integrated graphics can speed up Ollama or vLLM: vLLM's quickstart lists NVIDIA, AMD, Intel GPU (XPU), TPU, Ascend NPU and Apple Silicon support and gives no CPU-only steps, and I did not check your chip.
- Whether Docker Desktop's WSL 2 backend obeys `.wslconfig` on your setup.
- Whether Colab and Kaggle open from where you study and give you a GPU: week 1 includes the check (see If a site is blocked where you are).
- Whether Alibaba Cloud's real-name verification, to which its trial page ties the one-claim rule, accepts a foreign passport.

## Roadmap map

The plan is 18 phases and about 571 hours: 44 working weeks at 13 hours a week, because Phase 2 (40 hours) and Phase 11 (10 hours) run alongside the other phases instead of after them. Phases 3D, 7B, 9B and 13 are new in v2; every other phase keeps its v1 number and lab.

*[Chart in the roadmap document: plan timeline · 18 phases over 44 plan weeks.]*

The bars are to scale in plan weeks. The table below gives each phase's hours and the gate you pass before moving on.

| Phase | Title | Weeks | Hours | Gate: pass this before you move on |
| --- | --- | --- | --- | --- |
| 1 | Async Python, uv, Pydantic V2 | 5 | 60 | Async lab finishes in about the time of its slowest call; CI green |
| 2 | Algorithms: daily NeetCode routine | parallel | 40 | 28 core problems logged (37 with Trees and Heap); 5 random re-solves from memory |
| 3 | Dev environment, Linux, SSH, MCP | 1.25 | 15 | MCP server with 3 typed tools works inside a client |
| 3C | Prompt and context engineering | 1 | 10 | Prompt optimizer shows a before and after eval score |
| 3D (new) | AI-assisted coding with free tools | 0.5 | 6 | An AI-written feature ships only after your review checklist passes |
| 4 | Visual math and transformer intuition | 2 | 22 | Pure-NumPy cosine similarity matrix; attention explained aloud |
| 5 | SQL, Pandas, APIs, Hugging Face Hub | 2 | 25 | API to SQLite to model card on the Hub, end to end |
| 5B | Document parsing and chunking | 1.25 | 15 | Ingestion module with 4 switchable chunking strategies and a run log |
| 6 | Embeddings, vector stores, hybrid retrieval, caching | 4 | 51 | Recall@5 on a 20-question gold set; hybrid beats dense-only |
| 7 | Production API, Docker, eval CI, security | 7 | 89 | Lowering faithfulness on purpose blocks the merge |
| 7B (new) | Eval engineering and red-teaming | 2 | 20 | Judge agrees with your 30 hand labels; one failure category fixed |
| 8 | Model internals, local serving, fine-tuning | 4 | 45 | Four-model benchmark table; one QLoRA run |
| 9 | LangGraph agents, memory, observability | 6 | 68 | A preference from session 1 applies in session 5 |
| 9B (new) | Agent protocols and the SDK landscape | 1 | 12 | Same eval set passes on two agent stacks |
| 10 | Capstone: enterprise answer engine | 5 | 60 | Capstone checklist complete; live demo URL; CI green |
| 11 | System-design interview prep | parallel | 10 | Five answers spoken in 4 to 5 minutes each |
| 12 | Portfolio site | 0.7 | 8 | Portfolio checklist complete |
| 13 (new) | Launch, job search, open source, FAU MSc | 1.3 | 15 | 10 applications sent; FAU gap check done |
| **Total** |  | **44** | **571** |  |

**Where to start.** Your v1 status says Phases 1 and 3 are done. Take the Phase 1 and Phase 3 gates now (about 2 hours). If you pass both, start at Phase 3C: about 496 hours remain (counting all of Phase 2, so slightly fewer), roughly 38 weeks at 13 hours a week. If you miss a gate, redo only the subsection it points to. Your GitHub repository (read on 28 Nov 2026; last commit 1 Jul 2026) holds Phase 1 code and no Phase 3 code: its phase-3-dev-tooling-mcp folder contains only empty placeholder files, although your progress log says the MCP server is built. Push the server, or build it again for the Phase 3 gate.

**Pace and buffer.** The sequential phases run 10 to 12.8 hours a week, and the Phase 2 morning slot adds about 3 hours a week for the first 13 weeks, so weeks 1 to 13 run about 13 to 15.6 hours (the Phase 5 weeks are the peak), slightly above the top of your 10 to 15 pace. A 20% buffer for exam weeks turns 44 weeks into about 53, the 12-month end of your 12 to 15 month target. In an exam week use the minimum routine and let the date slide; do not shorten a phase to catch up.

## Phase 1 · Async Python, uv and Pydantic V2

Learn async Python and Pydantic V2 before you touch any LLM API: every production streaming endpoint is async, and every LLM reply has to be validated at the boundary. About 60 hours over 5 weeks. Tools: Python 3.12, uv, Pydantic V2, AsyncIO, Git.

**Lab.** Run `uv init`. Write a script that (1) fetches JSON from 3 mock APIs at once with `asyncio.gather()`, (2) validates the results with a Pydantic V2 `BaseModel` and `@field_validator`, (3) writes them to a file asynchronously, and (4) prints timestamps that prove the calls overlapped. Commit it to GitHub with a green Actions badge.

**Gate (about 1 hour).** From an empty folder and without notes, rebuild the lab in 60 minutes and push it. Total run time must be close to the slowest mock call, not the sum of the three. Then explain `await` versus `gather` in two sentences.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| Python Full Course (Bro Code), 1.1 | Chapters 1 to 9 only, typing the code. Stop at chapter 9 or at 4 hours, whichever comes first | 240 | 1 |
| 100 Days of Python (CampusX), 1.1 | Optional second explanation in Hindi/Urdu: days from 1 to 60, only for topics Bro Code left unclear. Cap 6 hours in total | (360) | 1-2 |
| CS50P (Harvard), 1.1 | Optional replacement for Bro Code, not an addition: if you take it, drop the Bro Code row and cap CS50P at 6 hours; because it replaces a counted row, the 2 extra hours come out of practice time and the phase stays at 60 hours | (360) | 1-2 |
| Python OOP series (Corey Schafer), 1.2 | Videos 1 to 6, typing every example | 120 | 2 |
| OOP in Python (CampusX), 1.2 | Optional: 2 videos, only if Corey is unclear | (90) | 2 |
| NumPy tutorial (freeCodeCamp), 1.3 | Whole video at 1.25x | 60 | 2 |
| Matplotlib Parts 1 and 2 (Corey Schafer), 1.3 | Parts 1 and 2 only; skip the rest of the playlist | 60 | 3 |
| uv: working on projects, 1.4 | Read it, running `uv init`, `uv add`, `uv run` and `uv sync` as you go | 30 | 3 |
| Astral blog post on uv, 1.4 | Skim, hard stop | 15 | 3 |
| Git and GitHub crash course (freeCodeCamp), 1.5 | Whole video at 1.25x, repeating each command in a test repository | 60 | 3 |
| Learn Git Branching, 1.5 | Introduction and Ramping Up sections only | 30 | 3 |
| GitHub Actions tutorial (TechWorld with Nana), 1.5 | Workflow, trigger and secrets basics only: enough to turn the lab's badge green | 30 | 4 |
| Pydantic 2 Crash Course, 1.6 | Whole video, first, if the docs feel abstract | 45 | 4 |
| Pydantic: validators, 1.6 | Read it, then `model_json_schema()` from the sidebar | 45 | 4 |
| AsyncIO in Python (Real Python), 1.7 | Tasks, `asyncio.gather()` and async generators; run each snippet | 60 | 4 |
| Asyncio Finally Explained, 1.7 | Whole video, after the article | 45 | 5 |
| Asyncio in Python, Full Tutorial, 1.7 | Only the async generators part (Phase 7 needs it). Watch the rest only if the first video moved too fast (+30 minutes) | 15 | 5 |

**Core study: 14.25 h** (855 minutes). **Split of the 60 hours:** study 14.25, practice 31.75, lab 10, gate 1, review 3.

### 1.1 Python core (3 days)

- [ ] **SELECTIVE** · [Python Full Course for free](https://www.youtube.com/watch?v=XKHEtdqhLK8) · Bro Code, about 12 h. Chapters 1 to 9 only. The best free first pass: it bridges syntax to real problems.
- [ ] **SELECTIVE** · [100 Days of Python, CampusX (Hindi/Urdu)](https://www.youtube.com/@campusx-official/playlists) · Open the channel's playlists and pick 100 Days of Python; days 1 to 60, beside Bro Code. Native-language reinforcement lowers the load. The channel page is confirmed; v1's direct playlist link could not be checked.
- [ ] **SELECTIVE** · [CS50P: Harvard's Python course](https://cs50.harvard.edu/python) · Free video lectures, notes and problem sets (new in v2). Use it instead of Bro Code if you want exercises with feedback. It budgets 2 hours more than Bro Code (360 minutes against 240); take them from practice time.

### 1.2 Python OOP (4 days)

- [ ] **WATCH ALL** · [Python OOP Tutorial series](https://www.youtube.com/playlist?list=PL-osiE80TeTsqhIuOqKhwlXsIBIdSeYtc) · Corey Schafer. Videos 1 to 6: classes, inheritance, dunder methods, properties. Direct prerequisite for FastAPI and Phase 8. v1's link to this playlist had a typo; this is the confirmed address.
- [ ] **SELECTIVE** · [OOP in Python, CampusX (Hindi/Urdu)](https://www.youtube.com/@campusx-official/playlists) · Use only if Corey is unclear: 2 videos from the OOP playlist.

### 1.3 NumPy and Matplotlib (5 days)

- [ ] **WATCH ALL** · [Python NumPy Tutorial for Beginners](https://www.youtube.com/watch?v=QUT1VHiLmmI) · freeCodeCamp, about 1 h. Watch at 1.25x. Arrays, broadcasting, dot product.
- [ ] **SELECTIVE** · Corey Schafer's Matplotlib series: [Part 1](https://www.youtube.com/watch?v=UO98lJQ3QGI) and [Part 2](https://www.youtube.com/watch?v=nKxLfUrkLE8) are the core and feed the Phase 8 benchmark charts. The rest of the [playlist](https://www.youtube.com/playlist?list=PL-osiE80TeTvipOqomVEeZ1HRrcEvtZB_) is optional.

### 1.4 uv package manager (1 day)

uv replaces pip and venv entirely.

- [ ] **READ** · [uv: working on projects](https://docs.astral.sh/uv/guides/projects/) · About 30 minutes. Master `uv init`, `uv add`, `uv run`, `uv sync`; every project starts with uv. No video is needed because you run each command as you read.
- [ ] **SKIM** · [Astral's blog post on uv](https://astral.sh/blog/uv) \[v1, unchecked\] · A quick companion with real-world examples.

### 1.5 Git and GitHub (1 week)

- [ ] **WATCH ALL** · [Git and GitHub for Beginners, Crash Course](https://www.youtube.com/watch?v=RGOj5yH7evk) · freeCodeCamp, Gwen Faraday, about 1 h. Commit, branch, push, pull request, merge: the foundation for a green square every day.
- [ ] **PRACTICE** · [Learn Git Branching](https://learngitbranching.js.org/) \[v1, unchecked\] · Interactive game. The Introduction and Ramping Up sections only (30 minutes).
- [ ] **SELECTIVE** · [GitHub Actions Tutorial: Basic Concepts and CI/CD Pipeline with Docker](https://www.youtube.com/watch?v=R8_veQiYBjI) · TechWorld with Nana. Only the workflow, trigger and secrets basics now, enough to turn the lab's badge green with `uv sync` and `uv run python lab.py` (pytest arrives in Phase 7). You watch the rest of the video there too. v1 asked for the badge here but taught Actions only in Phase 7.

### 1.6 Pydantic V2 (3 days)

- [ ] **READ** · [Pydantic: validators](https://docs.pydantic.dev/latest/concepts/validators/) · The primary reference. `BaseModel`, `@field_validator`, `@model_validator`; then `model_json_schema()` from the same docs sidebar.
- [ ] **WATCH ALL** · [Pydantic 2 Crash Course](https://www.youtube.com/watch?v=ToKhyARQgCA) · Title-checked; channel not confirmed. Watch it first if the documentation feels abstract. It replaces v1's Pydantic video, whose ID I could not match to a Pydantic title.

### 1.7 AsyncIO: the most important subsection (1 week)

> **Critical.** Every production LLM streaming endpoint uses AsyncIO, and synchronous code kills performance. Learn this before FastAPI in Phase 7 or the streaming lab will make no sense.

- [ ] **READ** · [AsyncIO in Python (Real Python)](https://realpython.com/async-io-python/) · Focus on tasks, `asyncio.gather()` and async generators. The best structured text guide and the primary reference.
- [ ] **WATCH ALL** · [Asyncio Finally Explained: What the Event Loop Really Does](https://www.youtube.com/watch?v=RIVcqT2OGPA) · Event loop, coroutines, tasks and cancellation, explained visually. Watch it after the article.
- [ ] **SELECTIVE** · [Asyncio in Python, Full Tutorial](https://www.youtube.com/watch?v=Qb9s3UiMSTA) · Use it if the first video moves too fast. It covers the async generators you need for Phase 7 streaming.

## Phase 2 · Algorithms: the daily NeetCode routine

Thirty minutes each morning builds pattern recognition for the algorithm families behind most software-engineering screens. Budget: 40 hours, about 13 weeks of morning slots, with three new problems a week (Monday, Wednesday and Friday; week 13 has one); after that the slot goes to re-solving and, from Phase 10, to Phase 11. It runs alongside every other phase from week 1. Target: 37 problems in 7 categories, where the Trees and Heap categories are optional. Your v1 status shows 3 problems done.

**Method.** Start a 15-minute timer. If you are stuck when it ends, watch the solution video, then close it. The attempt and the video fit in a 30-minute morning slot, so a new problem is budgeted at 40 minutes: start the next morning by implementing the solution from memory (10 minutes), then log it.

**Log format.** One line per problem in `phase2_log.md`: `Contains Duplicate · hash set · O(n) time · O(n) space`.

**Sunday.** Re-solve 3 to 5 problems from earlier weeks. That is worth more than solving new ones.

**Gate.** All 28 core problems logged (37 with the optional Trees and Heap), and 5 random ones re-solved from memory in 20 minutes each.

> **Excluded here:** backtracking, dynamic programming, graph algorithms, linked lists, bit manipulation and advanced sorting from scratch have zero return for this track. Generate Parentheses stays because NeetCode files it under Stack. Add Trees and Heap only if your target companies run rigorous screens.

### Study plan

Phase 2 runs in the morning slots for 13 weeks, about 3 hours a week. Minutes are budgets (see How much to read and watch).

| Part | Take | Min |
| --- | --- | --- |
| freeCodeCamp NeetCode 150 plan | Read once before problem 1 | 15 |
| Trees section of the binary-tree course | Only if you do the optional Trees problems: about 90 minutes | 90 |
| 37 new problems | 40 minutes each: a 15-minute attempt, up to 15 minutes of the NeetCode solution video, then 10 minutes to re-implement it from memory and log it | 1480 |
| Sunday re-solves | 45 minutes a week for 13 weeks: 3 to 5 earlier problems from memory | 585 |
| Gate | 5 random problems re-solved from memory, 20 minutes each | 100 |
| Buffer | Hard problems and exam weeks | 130 |

**Total: 40 h** (2400 minutes). The CampusX data-structures playlist is optional: use it only when NeetCode's explanation is unclear, with a cap of 2 hours outside the 40. The 40 hours include the Trees video and the 9 optional Trees and Heap problems; skipping them frees about 7.5 hours, which you can spend on re-solves.

| Week | New problems (in the order of the list below) | Also |
| --- | --- | --- |
| 1 | Contains Duplicate, Valid Anagram, Two Sum | Read the NeetCode 150 plan |
| 2 | Group Anagrams, Top K Frequent Elements, Product of Array Except Self |  |
| 3 | Valid Sudoku, Longest Consecutive Sequence, Valid Palindrome |  |
| 4 | Two Sum II (Input Array Is Sorted), 3Sum, Container With Most Water |  |
| 5 | Trapping Rain Water, Best Time to Buy and Sell Stock, Longest Substring Without Repeating Characters |  |
| 6 | Longest Repeating Character Replacement, Permutation in String, Minimum Window Substring |  |
| 7 | Valid Parentheses, Min Stack, Evaluate Reverse Polish Notation |  |
| 8 | Generate Parentheses, Daily Temperatures, Binary Search |  |
| 9 | Search a 2D Matrix, Koko Eating Bananas, Find Minimum in Rotated Sorted Array |  |
| 10 | Search in Rotated Sorted Array (the 28th core problem), then the optional Invert Binary Tree and Maximum Depth of Binary Tree | Watch the Trees section first |
| 11 | Same Tree, Subtree of Another Tree, Lowest Common Ancestor of a Binary Search Tree |  |
| 12 | Binary Tree Level Order Traversal, Kth Largest Element in an Array, K Closest Points to Origin |  |
| 13 | Task Scheduler | Gate: 5 random re-solves |

If you skip the optional Trees and Heap problems, the 28 core problems are done after week 10: spend weeks 10 to 13 on re-solves and the gate.

### 2.0 Watch first: foundations

- [ ] **SELECTIVE** · [NeetCode on YouTube](https://www.youtube.com/@NeetCode) \[v1, unchecked\] · A free solution video for every problem below. Watch a solution only after your 15-minute timer fails; never watch first.
- [ ] **READ** · [Prepare for technical interviews using NeetCode 150 (freeCodeCamp)](https://www.freecodecamp.org/news/prepare-for-technical-interviews-using-neetcode-150/) · The study plan behind the list. Read it once before you start (new in v2).
- [ ] **SELECTIVE** · [Binary Tree Algorithms for Technical Interviews, Full Course](https://www.youtube.com/watch?v=fAAZixBzIAI) · freeCodeCamp. The Trees section only, about 90 minutes; watch it before the Trees problems.
- [ ] **SELECTIVE** · [CampusX, Hindi/Urdu](https://www.youtube.com/@campusx-official/playlists) · Open the channel's playlists and pick its data-structures playlist when NeetCode feels unclear.

v1 also listed NeetCode's Algorithms and Data Structures for Beginners course as free. That course page is only partly free, so v2 does not depend on it; the channel's solution videos teach the same method at no cost.

### 2.1 Problem list (37)

The LeetCode links are v1's. On 25 Nov 2026 all 37 addresses came back in live searches under matching titles. 26 of the 37 pages also opened in my reader on 25 and 26 Nov. None of those showed a Premium marker or a sign-in prompt in the text the reader returned. The other 11 could not be opened: LeetCode's server returned an error to my reader for them, so I could not look for a Premium marker there. Search the title if a link fails. The video link opens a YouTube search for that problem's NeetCode solution; I did not pin individual video IDs.

**Arrays and hashing (8)**

- [ ] [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) · hash set · time O(n) · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Contains+Duplicate)
- [ ] [Valid Anagram](https://leetcode.com/problems/valid-anagram/) · hash map count · time O(n) · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Valid+Anagram)
- [ ] [Two Sum](https://leetcode.com/problems/two-sum/) · hash map · time O(n) · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Two+Sum)
- [ ] [Group Anagrams](https://leetcode.com/problems/group-anagrams/) · count-tuple key map (the sorted-key version is O(n·k log k), which v1 mislabelled O(nk)) · time O(n·k) · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Group+Anagrams)
- [ ] [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) · bucket sort or heap · time O(n) · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Top+K+Frequent+Elements)
- [ ] [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) · prefix and suffix products · time O(n) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Product+of+Array+Except+Self)
- [ ] [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) · hash set per row, column and box · time O(1) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Valid+Sudoku)
- [ ] [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) · hash set · time O(n) · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Longest+Consecutive+Sequence)

**Two pointers (5)**

- [ ] [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) · two pointers · time O(n) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Valid+Palindrome)
- [ ] [Two Sum II, Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) · two pointers · time O(n) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Two+Sum+II+Input+Array+Is+Sorted)
- [ ] [3Sum](https://leetcode.com/problems/3sum/) · sort plus two pointers · time O(n²) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+3Sum)
- [ ] [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) · greedy two pointers · time O(n) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Container+With+Most+Water)
- [ ] [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) · two pointers with min tracking · time O(n) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Trapping+Rain+Water)

**Sliding window (5)**

- [ ] [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) · min tracker · time O(n) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Best+Time+to+Buy+and+Sell+Stock)
- [ ] [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) · set window · time O(n) · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Longest+Substring+Without+Repeating+Characters)
- [ ] [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) · frequency-map window · time O(n) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Longest+Repeating+Character+Replacement)
- [ ] [Permutation in String](https://leetcode.com/problems/permutation-in-string/) · fixed window plus frequency map · time O(n) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Permutation+in+String)
- [ ] [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) · shrink and expand window · time O(n) · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Minimum+Window+Substring)

**Stack (5)**

- [ ] [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) · stack plus map · time O(n) · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Valid+Parentheses)
- [ ] [Min Stack](https://leetcode.com/problems/min-stack/) · stack of pairs · time O(1) per operation · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Min+Stack)
- [ ] [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) · stack · time O(n) · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Evaluate+Reverse+Polish+Notation)
- [ ] [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) · stack with backtracking · time O(4ⁿ/√n) · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Generate+Parentheses)
- [ ] [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) · monotonic stack · time O(n) · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Daily+Temperatures)

**Binary search (5)**

- [ ] [Binary Search](https://leetcode.com/problems/binary-search/) · binary search · time O(log n) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Binary+Search)
- [ ] [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) · binary search · time O(log mn) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Search+a+2D+Matrix)
- [ ] [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) · binary search on the answer · time O(n log m) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Koko+Eating+Bananas)
- [ ] [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) · binary search · time O(log n) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Find+Minimum+in+Rotated+Sorted+Array)
- [ ] [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) · binary search · time O(log n) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Search+in+Rotated+Sorted+Array)

**Trees (6, optional)**

- [ ] [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) · recursive DFS · time O(n) · space O(h) · [video](https://www.youtube.com/results?search_query=neetcode+Invert+Binary+Tree)
- [ ] [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) · recursive DFS · time O(n) · space O(h) · [video](https://www.youtube.com/results?search_query=neetcode+Maximum+Depth+of+Binary+Tree)
- [ ] [Same Tree](https://leetcode.com/problems/same-tree/) · recursive DFS · time O(n) · space O(h) · [video](https://www.youtube.com/results?search_query=neetcode+Same+Tree)
- [ ] [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) · recursive DFS · time O(n·m) · space O(h) · [video](https://www.youtube.com/results?search_query=neetcode+Subtree+of+Another+Tree)
- [ ] [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) · BST property · time O(h) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Lowest+Common+Ancestor+of+a+Binary+Search+Tree)
- [ ] [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) · BFS with a queue · time O(n) · space O(n) · [video](https://www.youtube.com/results?search_query=neetcode+Binary+Tree+Level+Order+Traversal)

**Heap (3, optional)**

- [ ] [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) · min-heap of size k · time O(n log k) · space O(k) · [video](https://www.youtube.com/results?search_query=neetcode+Kth+Largest+Element+in+an+Array)
- [ ] [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) · max-heap of size k · time O(n log k) · space O(k) · [video](https://www.youtube.com/results?search_query=neetcode+K+Closest+Points+to+Origin)
- [ ] [Task Scheduler](https://leetcode.com/problems/task-scheduler/) · max-heap plus cooldown queue (only 26 task types, so v1's O(n log n) tightens to O(n)) · time O(n) · space O(1) · [video](https://www.youtube.com/results?search_query=neetcode+Task+Scheduler)

## Phase 3 · Dev environment, Linux, SSH and MCP

Set up the tools every later phase assumes, then ship a Model Context Protocol (MCP) server: MCP is the standard way to connect LLMs to tools and data, and a working server in your portfolio is an immediate differentiator. About 15 hours over 1.25 weeks. Tools: Linux CLI, SSH, WSL2, VS Code, the MCP Python SDK.

> **Check the date on every MCP tutorial.** The latest MCP specification (2026-07-28) is stateless: each request carries the protocol version and capabilities, and a client finds a server's features with `server/discover`. Tutorials written for 2025 show an `initialize` handshake. Follow the SDK version you install, not the tutorial's code.

**Lab.** Build an MCP server with `uv add "mcp[cli]"`. Expose 3 tools: (1) search a local folder by filename pattern, (2) read the schema of a SQLite database, (3) query a public weather API that needs no key. Connect it to a client and check that all three tools run and return typed responses. Use a client you already have (Cursor or Claude Desktop), or write a short Python client with the SDK. Primer: tools 1 and 2 need only the standard library (pathlib for the folder search, and the built-in sqlite3 module querying sqlite\_master for the schema), and tool 3 is one HTTP GET with a library such as httpx. Look each one up in its docs: each is a few lines, and Phase 5 teaches SQLite and HTTP requests properly.

**Gate (about 1 hour).** The server starts from a clean clone with `uv run`; its three tools appear in a client and return typed results; you have generated an SSH key, added it to GitHub and pushed over SSH; and you can use `cd`, `ls`, `mkdir`, `chmod`, `grep`, `sed`, `awk`, pipes and redirects without looking them up.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| 50 Most Popular Linux Commands (freeCodeCamp), 3.1 | Up to the file-permissions section, typing every command. Stop there or at 90 minutes, whichever comes first | 90 | 1 |
| Linux Journey, 3.1 | Grasshopper and Journeyman sections in the browser terminal | 90 | 1 |
| MIT Missing Semester, 3.1 | Optional: open it only when a command confuses you. Cap 15 minutes | (15) | 1 |
| Install WSL, 3.1 | Read the page and install it first if WSL2 is not set up; Docker Desktop and vLLM use it | 45 | 1 |
| SSH Crash Course (Traversy Media), 3.2 | Whole video (about 20 minutes), then make a key and push to GitHub over SSH | 30 | 1 |
| MCP: Build Rich-Context AI Apps (DeepLearning.AI), 3.3 | Whole course, 1 h 38 min | 105 | 1 |
| Build Your First MCP Server in Python, 3.3 | Whole video, building along | 45 | 2 |
| MCP Crash Course, 3.3 | Only the hosts, clients and servers picture | 15 | 1 |
| MCP architecture, 3.3 | Read before you build anything | 30 | 1 |
| MCP examples, 3.3 | Read; copy patterns for your 3 tools | 15 | 1 |
| mcp on PyPI, 3.3 | Skim the install notes and the version; hard stop | 15 | 2 |

**Core study: 8 h** (480 minutes). **Split of the 15 hours:** study 8, practice 1.25, lab 4, gate 1, review 0.75.

### 3.1 Linux command line (2 days)

- [ ] **SELECTIVE** · [The 50 Most Popular Linux and Terminal Commands](https://www.youtube.com/watch?v=ZtqBQ68cfJc) · freeCodeCamp. Watch up to the file-permissions section. Commands: `cd`, `ls`, `mkdir`, `chmod`, `grep`, `sed`, `awk`, pipes, redirects.
- [ ] **PRACTICE** · [Linux Journey](https://linuxjourney.com/) \[v1, unchecked\] · The Grasshopper and Journeyman sections, in a browser terminal. Faster than reading.
- [ ] **SKIM** · [MIT Missing Semester, 2026](https://missing.csail.mit.edu/2026) · Course notes and lectures on the shell, command-line tools and Git (new in v2). Open it when a command above confuses you; check the page for the video links.
- [ ] **READ** · [Install WSL](https://learn.microsoft.com/windows/wsl/install) · Linux on Windows. If WSL2 is not set up, do this one first and then come back to the items above: it is the Linux shell you type their commands in. Docker Desktop and vLLM use it too.

### 3.2 SSH (1 day)

- [ ] **WATCH ALL** · [SSH Crash Course](https://www.youtube.com/watch?v=hQWRp-FdTpc) · Traversy Media, about 20 minutes. Key generation, handshakes, port forwarding, `scp`. One video covers it.

### 3.3 Model Context Protocol (4 days)

- [ ] **WATCH ALL** · [MCP: Build Rich-Context AI Apps with Anthropic](https://learn.deeplearning.ai/courses/mcp-build-rich-context-ai-apps-with-anthropic) · DeepLearning.AI, 1 h 38 min, free to audit (new in v2). The structured video start. Its notebooks call Claude inside DeepLearning.AI's environment; the MCP parts work with any model.
- [ ] **WATCH ALL** · [Build Your First MCP Server in Python (Step-by-Step for Beginners)](https://www.youtube.com/watch?v=3stccV03raI) · Title-checked; channel not confirmed. Build along with it.
- [ ] **SELECTIVE** · [MCP Crash Course: Model Context Protocol Explained (Simply)](https://www.youtube.com/watch?v=JJK_XtQpd1g) · Title-checked; channel not confirmed. Use it for the hosts, clients and servers picture.
- [ ] **READ** · [MCP architecture](https://modelcontextprotocol.io/specification/latest/architecture) · Hosts, clients, servers, transports and message types, from the current specification. Read it before you build anything.
- [ ] **READ** · [MCP examples](https://modelcontextprotocol.io/docs/examples) · Example servers to copy patterns from.
- [ ] **SKIM** · [mcp on PyPI](https://pypi.org/project/mcp) · The Python SDK: install notes and the latest version. The SDK's own documentation (py.sdk.modelcontextprotocol.io, read on 27 Nov 2026) says it documents v2, the current stable release line, and still gives the Phase 3 install command, `uv add "mcp[cli]"`; its quickstart imports MCPServer from mcp.server.

v1's links to the MCP introduction, the server quickstart and the Anthropic cookbook are dropped: the two MCP pages have moved on the MCP site, and the cookbook is not specific to MCP.

## Phase 3C · Prompt and context engineering

Take the DeepLearning.AI prompt course first, then read the Anthropic prompt-engineering guide (two hours) before you write another prompt. I expect that reading to raise output quality in every later phase, and it is the cheapest quality gain on this roadmap; both are my judgement, not a measurement. About 10 hours over 1 week. Patterns: chain-of-thought, ReAct, XML prompts, few-shot, negative prompting, meta-prompting, structured output.

**Lab.** Create a `prompts/` directory with (1) `templates/system_base.yaml`, an XML-structured prompt with `<role>`, `<constraints>`, `<output_format>` and `<examples>`; (2) `loader.py`, a Pydantic V2 model that loads and validates YAML templates; (3) `prompt_optimizer.py`, a meta-prompting loop that sends the failing prompt and its eval score to a model, receives a rewrite, re-scores it, and repeats 5 times. Show the before and after faithfulness scores in the README.

**Free-stack changes.** The rewriting model and the judge can be a local Ollama model (private data) or a Gemini free-tier Flash model (synthetic data), not Claude. DeepEval is taught properly in Phase 7: for this lab read only its Getting Started page and use one faithfulness metric with a local judge. Install Ollama first, inside WSL Ubuntu: docs.ollama.com/linux gives the one-line install command and `ollama serve` to start it (that page does not mention WSL, and I did not test it there). Pull one small model: qwen3:1.7b (1.4 GB download) or llama3.2:3b (2.0 GB) on an 8 GB laptop, and up to qwen3:4b (2.5 GB) on 16 GB. A small local judge is noisier than a large one (see Phase 7), so read its faithfulness score as a trend, not a measurement. The Getting Started page is 30 minutes of the lab's 3 hours. Use 5 test questions, each with a short passage you write as its context, because faithfulness compares the answer with that context.

**Gate.** `loader.py` rejects a malformed template with a clear error, and five optimizer iterations leave a score trend in the README. The score may not rise every round; report what happened.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| ChatGPT Prompt Engineering for Developers (DeepLearning.AI) | Whole course, 1 h 30 min. Start here, before the reading | 90 | 1 |
| Anthropic prompt engineering overview | The overview and the technique pages it links: XML tags, system prompts, chain of thought, anti-patterns. This is the two hours the phase intro names | 120 | 1 |
| Anthropic: best practices for prompt engineering | Read | 30 | 1 |
| Effective context engineering for AI agents | Read | 30 | 1 |
| Instructor: structured outputs with Pydantic | Skim the start-here page, hard stop | 15 | 1 |
| Anthropic tool use overview | Skim; if the address fails, search the title | 15 | 1 |

**Core study: 5 h** (300 minutes). **Split of the 10 hours:** study 5, practice 1, lab 3, gate 0.5, review 0.5.

### 3C.1 The 7 core patterns

| Pattern | When to use | Key implementation rule |
| --- | --- | --- |
| Chain-of-thought (CoT) | Multi-step reasoning | Add 'Think step by step' or 2 to 3 worked examples. Skip it for simple factual lookups: it adds latency for no gain. Reasoning models (Gemini Flash with thinking, Qwen3 with Ollama's think option) already reason first, so control thinking with the model setting in Phase 9, not with the prompt. |
| ReAct (reason and act) | Every tool-calling agent | Interleave Thought, Action and Observation lines. LangGraph encodes this loop, so understand the raw text first. |
| XML system prompts | All production prompts | Wrap each section in tags: `<role>`, `<constraints>`, `<output_format>`, `<examples>`. Tags separate sections cleanly for any model; v1 said Claude responds best to them. |
| Few-shot prompting | Consistent output format | 3 to 5 input and output examples that cover edge cases, not only the happy path. Load them from JSON and rotate them by query type. |
| Negative prompting | Reducing hallucination | Explicit 'Do not' lines, such as 'Do not invent citations.' The cheapest hallucination fix available. |
| Meta-prompting | Automated prompt iteration | Send the failing prompt and its eval score to a model: 'Rewrite this to score above 0.85 faithfulness.' Build it as `prompt_optimizer.py`. |
| Structured-output prompting | JSON output required | Give the exact schema, use the provider's JSON-schema or tool-calling mode (or Instructor), and validate with Pydantic V2. |

### 3C.2 Learning resources

- [ ] **READ** · [Anthropic prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) · The most important text in this phase (read it after the DeepLearning.AI course): XML tags, system-prompt structure, chain-of-thought, anti-patterns. The docs are free to read even though the Claude API is paid, and the techniques carry over to Gemini and local models.
- [ ] **READ** · [Anthropic: best practices for prompt engineering](https://claude.com/resources/articles/best-practices-for-prompt-engineering) · A shorter companion article (new in v2).
- [ ] **WATCH ALL** · [ChatGPT Prompt Engineering for Developers](https://learn.deeplearning.ai/courses/chatgpt-prompt-eng) · DeepLearning.AI, 1 h 30 min, free to audit. The best structured intro to chain-of-thought, few-shot and output formatting. Start here.
- [ ] **READ** · [Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents) · How to choose what goes into the context window (new in v2).
- [ ] **SKIM** · [Instructor: structured outputs with Pydantic](https://python.useinstructor.com/start-here/) · Pydantic-validated outputs from any provider, including Ollama and Gemini. v1 linked its old GitHub address.
- [ ] **SKIM** · [Anthropic tool use overview](https://docs.anthropic.com/en/docs/build-with-claude/tool-use) \[v1, unchecked\] · Parallel tool calling and tool chaining, the pattern behind Phase 9 agents. The address is v1's and sits on the old docs domain; if it fails, search the title on platform.claude.com.

## Phase 3D (new) · AI-assisted coding with free tools

Use an AI assistant the way professionals do: you own the tests and the review, and the assistant writes drafts. About 6 hours over half a week. Tools: VS Code, Continue.dev with a local Ollama model, GitHub Copilot Free or Student.

**Lab.** Add a fourth tool to your Phase 3 MCP server under four rules: (1) you write the test first, (2) the assistant writes the code from your test, (3) you review the diff against a checklist (does it do only what you asked; did it add a dependency; did a secret or private path enter the prompt or the output; can you explain each line), (4) the commit message records the prompt you used. Then break the code on purpose and confirm that your test fails.

**Gate (about 30 minutes).** The feature ships with a test that failed before the code and passes after, and you can explain every line of the diff to a friend.

> **Privacy rule.** Free hosted tiers may use your prompts to improve their products; Google says so for the Gemini free tier. Never paste secrets, private documents or personal records into one. For private code, use a local model through Ollama.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| How I use LLMs (Karpathy) | Whole video at 1.25x, pausing at the coding examples. Cap 105 minutes | 105 | 1 |
| Continue docs | Read, then set up Continue with a local Ollama model | 30 | 1 |
| GitHub Copilot plans | Read the Free and Student rows | 15 | 1 |

**Core study: 2.5 h** (150 minutes). **Split of the 6 hours:** study 2.5, lab 2.75, gate 0.5, review 0.25.

### 3D.1 Resources

- [ ] **WATCH ALL** · [How I use LLMs](https://www.youtube.com/watch?v=EWvNQjAaOHw) · Andrej Karpathy. A long, practical tour of what models do well and badly, including coding. Watch it at 1.25x.
- [ ] **READ** · [Continue docs](https://docs.continue.dev/intro) · Set Continue up with a local Ollama model: free and private.
- [ ] **READ** · [GitHub Copilot plans](https://docs.github.com/en/copilot/get-started/plans) · Copilot Free gives 2,000 completions a month. Copilot Student is free for verified students, with unlimited completions and automatic model selection only. Both plans also carry an allowance of GitHub AI Credits, with no amount stated. Whether an account from your university verifies is unconfirmed, so treat it as a bonus.
- [ ] **PRACTICE** · Your own repository · Do the lab on the MCP server and commit the checklist as `REVIEW.md`.

Cursor and Windsurf stay in your v1 toolset, and neither of the pages I read (27 Nov 2026) gives numbers for its free plan. Cursor's help page says the free plan has its core features with limited usage; Windsurf's quota page says the free plan has a daily and weekly allowance and that you wait for the next reset once it is used up. Check each plan page before you rely on either. Continue plus Copilot is the route that is guaranteed free.

## Phase 4 · Visual math and transformer intuition

You need to understand why attention works, not derive it from first principles, so 3Blue1Brown plus one hands-on NumPy script is the whole approach. About 22 hours over 2 weeks (v1 had 20; v2 adds the transformer and attention videos v1 promised but never listed). Do not open MIT OpenCourseWare or a textbook.

**Lab.** Write a pure-NumPy script that computes cosine similarity across a batch of vectors, plus a pairwise similarity matrix for N vectors. The same code reappears in your Phase 6 embedding evaluation, so build it once, here.

```latex
\cos(\theta) = \frac{a \cdot b}{\lVert a \rVert \, \lVert b \rVert}
```

**Gate.** Identical vectors give 1, orthogonal vectors give 0, opposite vectors give -1, and a zero vector is handled without a crash. Then explain in two minutes what the query, key and value do in attention.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| Essence of Linear Algebra (3Blue1Brown), 4.1 | Chapters 1 to 6 only, pausing to sketch each idea | 90 | 1 |
| Essence of Calculus (3Blue1Brown), 4.2 | Chapters 1 to 5 only | 105 | 1 |
| StatQuest Statistics Fundamentals, 4.3 | The first 4 videos plus Bayes' theorem. Cap 75 minutes | 75 | 1-2 |
| But what is a neural network?, 4.4 | Whole video | 30 | 2 |
| Transformers, the tech behind LLMs | Whole video | 45 | 2 |
| Attention in transformers, step-by-step | Whole video; it closes this phase's gate | 45 | 2 |
| How might LLMs store facts | Optional: what the feed-forward blocks add | (30) | 2 |
| Large Language Models, Explained Briefly | Whole video, as a recap | 15 | 2 |
| Intro to Large Language Models (Karpathy) | Whole talk at 1.25x | 60 | 2 |
| Neural network from scratch, NumPy only (Samson Zhang) | Whole video, coding along in a Colab notebook (it needs no GPU) | 90 | 2 |

**Core study: 9.25 h** (555 minutes). **Split of the 22 hours:** study 9.25, practice 8.25, lab 3, gate 0.5, review 1.

### 4.1 Linear algebra (4 days)

- [ ] **SELECTIVE** · [Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab) · 3Blue1Brown. Chapters 1 to 6 only: vectors, dot products, matrix transformations. The visual foundation for embedding spaces. Start with [Vectors, what even are they?](https://www.youtube.com/watch?v=fNk_zzaMoSs).

### 4.2 Calculus (3 days)

- [ ] **SELECTIVE** · [Essence of Calculus](https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr) · 3Blue1Brown. Chapters 1 to 5 only: derivatives and integrals, enough for gradient intuition. Chapter 1 is [The Essence of Calculus](https://www.youtube.com/watch?v=WUvTyaaNkzM).

### 4.3 Statistics (3 days)

- [ ] **SELECTIVE** · [StatQuest, Statistics Fundamentals](https://www.youtube.com/@statquest/playlists) · Josh Starmer. Open the channel's playlists and pick Statistics Fundamentals: the first 4 videos plus Bayes' theorem only. This is the probabilistic reasoning behind every eval metric. The channel page is confirmed; I did not check the exact video list.

### 4.4 Neural network and transformer intuition (3 days)

- [ ] **WATCH ALL** · [But what is a neural network?](https://www.youtube.com/watch?v=aircAruvnKk) · 3Blue1Brown, deep learning chapter 1. Weights, layers and what learning means.
- [ ] **WATCH ALL** · [Transformers, the tech behind LLMs](https://www.youtube.com/watch?v=wjZofJX0v4M) · 3Blue1Brown. How a transformer turns text into a next-word guess.
- [ ] **WATCH ALL** · [Attention in transformers, step-by-step](https://www.youtube.com/watch?v=eMlx5fFNoYc) · 3Blue1Brown. Queries, keys and values: the video that closes this phase's gate.
- [ ] **SELECTIVE** · [How might LLMs store facts](https://www.youtube.com/watch?v=9-Jl0dxWQs8) · 3Blue1Brown. Optional: what the feed-forward blocks add after attention.
- [ ] **WATCH ALL** · [Large Language Models, Explained Briefly](https://www.youtube.com/watch?v=WMcwoIyK4DA) · 3Blue1Brown. A short recap of the series.
- [ ] **SELECTIVE** · [Intro to Large Language Models (1 hour talk)](https://www.youtube.com/watch?v=zjkBMFhNj_g) · Andrej Karpathy. How a model is trained and used: the big picture before Phase 8.
- [ ] **SELECTIVE** · [Building a neural network from scratch, NumPy only](https://www.youtube.com/watch?v=w8yWXqWQYmU) · Samson Zhang, about 1 h. A NumPy-only code-along on MNIST for weights, gradients and the forward pass, before Phase 8. It trains a small network, so run it in a Colab notebook, not on your laptop; it needs no GPU.

## Phase 5 · SQL, Pandas, APIs and the Hugging Face Hub

SQL answers metadata questions alongside vector search, Pandas cleans messy document metadata, and the Hugging Face Hub is where you publish models and datasets for your portfolio. About 25 hours over 2 weeks. Tools: SQL, SQLite, Pandas, Python Requests, `huggingface_hub`.

**Lab.** (1) Fetch dirty tabular data from a public API with `requests`. (2) Clean and transform it with Pandas. (3) Write the records to a local SQLite database. (4) Create a model card in code and push it to the Hugging Face Hub with its metadata fields filled in.

**Gate.** One script runs end to end from an empty database; the model card page on the Hub shows its metadata (license, language, tags); and you can write a `GROUP BY` query and a CTE without notes.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| SQL for Data Analytics in 4 Hours (Luke Barousse), 5.1 | `SELECT`, `JOIN`, `GROUP BY` and CTEs only, typing the queries. Cap 2 hours | 120 | 1 |
| SQLBolt | The lessons on the same four patterns, right after the video | 60 | 1 |
| PG Exercises | Optional, for when SQLBolt feels easy. Cap 1 hour | (60) | 1 |
| Mode SQL Tutorial | Optional: v1's practice site. Cap 1 hour | (60) | 1 |
| Python SQLite Tutorial (Corey Schafer) | Whole video; build the lab's database as you go | 45 | 1 |
| Pandas playlist (CampusX), 5.2 | DataFrames, filtering, missing values and groupby only. Cap 4 hours: stop at the cap even if the playlist goes on | 240 | 1-2 |
| Complete Python Pandas Data Science Tutorial (Keith Galli) | Optional English alternative to the CampusX block: take it instead of that block, not on top of it. About 1 hour of video | (75) | 2 |
| Python Requests Tutorial (Corey Schafer), 5.3 | Whole video; try GET and POST against a public API | 45 | 2 |
| Model cards with huggingface\_hub, 5.4 | Read; create and push a card in code | 30 | 2 |
| Hugging Face LLM course | Find and read only the sections on sharing models | 30 | 2 |
| Spaces overview | Read the limits | 15 | 2 |

**Core study: 9.75 h** (585 minutes). **Split of the 25 hours:** study 9.75, practice 8.25, lab 5, gate 1, review 1.

### 5.1 SQL for data analytics (4 days)

- [ ] **SELECTIVE** · [SQL for Data Analytics, Learn SQL in 4 Hours](https://www.youtube.com/watch?v=7mz73uXD9DA) · Luke Barousse. `SELECT`, `JOIN`, `GROUP BY` and CTEs only: these four patterns cover most LLM-pipeline queries.
- [ ] **PRACTICE** · [SQLBolt](https://sqlbolt.com/) · Interactive lessons in the browser. Practise the four patterns right after the video (new in v2).
- [ ] **PRACTICE** · [PG Exercises](https://pgexercises.com/) · Free PostgreSQL exercises in the browser, for when SQLBolt feels easy (new in v2).
- [ ] **PRACTICE** · [Mode SQL Tutorial](https://mode.com/sql-tutorial/) \[v1, unchecked\] · v1's browser practice site.
- [ ] **WATCH ALL** · [Python SQLite Tutorial: Complete Overview](https://www.youtube.com/watch?v=pd-0G0MigUA) · Corey Schafer. Creating a database and a table and running queries from Python. Build the lab's database here.

### 5.2 Pandas (4 days)

- [ ] **WATCH ALL** · [Pandas Complete Tutorial, CampusX (Hindi/Urdu)](https://www.youtube.com/@campusx-official/playlists) · Open the channel's playlists and pick its Pandas playlist: DataFrames, filtering, missing values, groupby. Native language lowers the load. v1's direct playlist link could not be checked.
- [ ] **SELECTIVE** · [Complete Python Pandas Data Science Tutorial](https://www.youtube.com/watch?v=vmEHCJofslg) · Keith Galli. Reading CSV and Excel files, sorting, filtering, groupby. The English alternative and quick reference; v1 called it Pandas in 1 Hour.

### 5.3 APIs and scraping (3 days)

- [ ] **SELECTIVE** · [Python Requests Tutorial](https://www.youtube.com/watch?v=tb8gHvYlCFs) · Corey Schafer. Request pages, download images, POST data, read JSON. v1 also listed a BeautifulSoup video by the same author; I could not confirm its address, so search for Corey Schafer BeautifulSoup if you need scraping.

### 5.4 Hugging Face Hub (2 days)

- [ ] **READ** · [Model cards with huggingface\_hub](https://huggingface.co/docs/huggingface_hub/guides/model-cards) · Create, edit and push model cards in code, and the metadata fields that make your work discoverable.
- [ ] **SELECTIVE** · [Hugging Face LLM course](https://huggingface.co/learn/llm-course/chapter1/1) · Free. It replaces v1's NLP-course chapter on sharing models, which moved; use its table of contents to find the sections on sharing models.
- [ ] **READ** · [Spaces overview](https://huggingface.co/docs/hub/spaces-overview) · Know the limits before you plan a demo there: Static Spaces are free, while Gradio and Docker Spaces need a paid plan (a free personal account can host up to 2 Gradio Spaces on ZeroGPU).

## Phase 5B · Document parsing and chunking

In an enterprise RAG project a large share of the engineering effort goes into ingestion (I found no measured share), and Phase 6 is unusable without clean, structured chunks from real documents. About 15 hours over 1.25 weeks. Tools: Docling, Unstructured, LangChain splitters.

> **Critical.** v1 says ingestion takes 80% of engineering time. That figure is unsourced and I could not verify it, but bad chunks cap every retrieval score downstream.

**Lab.** Build an `ingestion/` module with (1) `parse_document(path, parser="unstructured")`, returning a list of elements for PDF, DOCX and PPTX; (2) `chunk_document(elements, strategy="recursive")`, returning a list of chunks, with all 4 strategies switchable by a config string; (3) `ingest_pipeline.py`: parse, chunk, embed, upsert. Log chunk count, average tokens, parse time in ms and embedding cost for every run.

**Free-stack change.** Embed with Ollama's nomic-embed-text, so the real cost is $0. Log the token count and a shadow cost computed from a price you set in config, so the number still means something. Take that price from the provider's pricing page, not from memory.

**Vector store for this lab.** The pipeline upserts into Qdrant, which Phase 6 teaches properly. For now, use the Qdrant Python client's local mode, `QdrantClient(path='./qdrant_data')`, which needs no server and keeps the vectors in a folder. The client README describes local mode as useful for development, prototyping and testing. If you already run Docker Desktop, you can start a Qdrant server instead with the Docker command from Qdrant's quickstart; Phase 7.2 teaches Docker in depth.

**Gate.** Changing one config string changes the chunk count and the log shows it; a PDF with a table keeps its table structure under Docling; and running the pipeline twice leaves the same number of vectors (upsert, not insert).

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| The 5 Levels Of Text Splitting For Retrieval (Greg Kamradt) | Whole video; code the first three levels as you watch. Cap 1 hour | 60 | 1 |
| Docling quickstart | Read, then convert one PDF that has a table | 30 | 1 |
| Unstructured: partitioning | Read `partition_pdf()` and the element types | 30 | 1 |
| LangChain text splitters | Read the recursive, semantic and parent-document pages | 30 | 1 |
| Late chunking (Jina) | Read the theory and implementation parts | 30 | 2 |
| Contextual retrieval (Anthropic) | Skim, hard stop | 15 | 2 |

**Core study: 3.25 h** (195 minutes). **Split of the 15 hours:** study 3.25, practice 4, lab 6, gate 1, review 0.75.

### 5B.1 Choosing a chunking strategy

| Strategy | Use it when | Key settings |
| --- | --- | --- |
| Recursive character | Prose, articles, web content (the default) | Separators in order: paragraph break, line break, sentence end, space. Chunk size 1024, overlap 100 tokens. |
| Semantic chunking | Long technical documents, research papers | Embed every sentence first, then split where the similarity between neighbours drops below a threshold. |
| Parent-document | Enterprise RAG default: best recall plus context | Search 128-token chunks; return the 512-token parent chunk to the LLM. |
| Late chunking | Legal and financial text with long-range dependencies | Embed the full document first, then pool the embeddings per chunk boundary. Jina's long-context models are the reference. |

LangChain's recursive splitter counts characters unless you give it a token counter, so decide which unit your chunk size means and log it.

### 5B.2 Resources

- [ ] **WATCH ALL** · [The 5 Levels Of Text Splitting For Retrieval](https://www.youtube.com/watch?v=8OJC21T2SL4) · Greg Kamradt. A visual tour from fixed-size splitting up to semantic and agentic chunking (new in v2).
- [ ] **READ** · [Docling quickstart](https://docling-project.github.io/docling/getting_started/quickstart/) · IBM's open-source parser: PDF to clean Markdown with table structure kept, CPU-viable. v1 linked the old ds4sd address, which has moved to docling-project.
- [ ] **READ** · [Unstructured: partitioning](https://docs.unstructured.io/open-source/core-functionality/partitioning) · `partition_pdf()`, element types such as Title, Table and NarrativeText, and the hi\_res strategy for scanned PDFs.
- [ ] **READ** · [LangChain text splitters](https://docs.langchain.com/oss/python/integrations/splitters/index) · Recursive, semantic and parent-document splitters, each linked. The primary implementation reference. v1's address moved.
- [ ] **READ** · [Late chunking in long-context embedding models (Jina)](https://jina.ai/news/late-chunking-in-long-context-embedding-models/) · Theory and implementation: embed the whole document, then pool per chunk boundary.
- [ ] **SKIM** · [Contextual retrieval (Anthropic)](https://anthropic.com/news/contextual-retrieval) · Prepend a short context to each chunk before embedding, then measure whether it lifts Recall@5 (new in v2).

v1's tool list also named PyMuPDF but gave no resource, and I could not check its docs, so it is left out.

## Phase 6 · Embeddings, vector stores, hybrid retrieval and caching

Naive vector search fails on exact queries: a search for GDPR Article 17 returns chunks that are semantically close but not the right ones. The fix is hybrid search: dense and sparse results merged with Reciprocal Rank Fusion, then reranked by a cross-encoder, which v1 calls the 2026 enterprise RAG standard. About 51 hours over 4 weeks. Tools: Qdrant, BM25, FlashRank, Redis, an embedding-evaluation script.

**Lab.** (1) Run `embedding_eval.py` on a 20-question gold set, benchmark 3 or more models and pick the winner for your domain. (2) Ingest a real document corpus: chunk it (Phase 5B), embed it, index it in Qdrant. (3) Run dense and BM25 search concurrently. (4) Merge the two lists with RRF. (5) Rerank the top 20 to a top 5 with FlashRank. (6) Cache answers in Redis. Report Recall@5 in the README.

**Gate.** Your README shows Recall@5 for three setups on the same gold set (dense only, hybrid, hybrid plus rerank). The hybrid setup wins on the exact-match questions, and a repeated query is answered from the cache. Recall@5 is the share of gold questions whose correct chunk appears in the top 5 results.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| Vector Databases: from Embeddings to Applications (DeepLearning.AI), 6.1 | Whole course, 55 minutes | 60 | 1 |
| RAG From Scratch (Lance Martin) | The whole playlist at 1.25x. Cap 2 hours; the one-video version is an alternative | 120 | 1 |
| Use Vector Embeddings to Create an AI Assistant (Ania Kubow) | Only the parts on what embeddings are and how vectors and databases work together; run your own examples with Ollama | 45 | 1 |
| Ollama embedding models | Read, then pull nomic-embed-text and call `/api/embed` | 30 | 1 |
| MTEB leaderboard | Skim to shortlist models; your gold set decides | 15 | 2 |
| Getting Started with Qdrant, 6.2 | Whole video, beside the docs | 45 | 2 |
| Qdrant hybrid queries | Read; the primary reference for this phase | 45 | 2 |
| Qdrant quickstart | Read collections, upsert and payload filtering | 30 | 2 |
| Retrieval Optimization (DeepLearning.AI with Qdrant) | Whole course, 1 h 33 min | 105 | 2 |
| RedisVL semantic cache | Read | 30 | 3 |
| pgvector on PGXN | Skim, hard stop | 15 | 3 |
| Reciprocal Rank Fusion in Python (video), 6.3 | Whole video, before you implement RRF | 30 | 3 |
| Hybrid Search in RAG Explained | Whole video | 30 | 3 |
| bm25s paper | Read the abstract, method and results | 45 | 3 |
| FlashRank | Read the README, then run one rerank | 30 | 3 |

**Core study: 11.25 h** (675 minutes). **Split of the 51 hours:** study 11.25, practice 15.75, lab 20, gate 2, review 2.

### 6.1 Embedding foundations and model selection

> **Do not guess the embedding model.** A wrong model can cost you a large share of Recall@5 on your domain (v1 estimated 20 to 30%, unsourced). Start with nomic-embed-text locally, run `embedding_eval.py` on your own corpus, and only then consider anything else.

| Model | Runs on | Dimensions | Cost | Use it for |
| --- | --- | --- | --- | --- |
| nomic-embed-text (Ollama) | Your laptop (CPU) | 768 | $0 | The default for all local development and for private data |
| mxbai-embed-large (Ollama) | Your laptop (CPU); v1 claimed about 2 GB of VRAM (Ollama's page lists 335M parameters) | 1024 | $0 | Best local quality; production-like local tests |
| all-minilm (Ollama) | CPU or GPU | 384 | $0 | A small, fast baseline for your benchmark |
| EmbeddingGemma, Qwen3-Embedding | Your laptop (CPU) for EmbeddingGemma (622 MB) and Qwen3-Embedding 0.6B (639 MB); the 4B (2.5 GB) and 8B (4.7 GB) sizes belong in a cloud notebook | EmbeddingGemma 768 (can be cut to 512, 256 or 128); Qwen3-Embedding 0.6B up to 1,024 (you choose from 32 to 1,024), 8B up to 4,096 | $0 | Newer open models worth adding to the benchmark. In Ollama, embeddinggemma is 622 MB with a 2K context (the 300M first version) and qwen3-embedding:0.6b is 639 MB with a 32K context; the 4B (2.5 GB) and 8B (4.7 GB) sizes also exist. Google now describes an EmbeddingGemma 2 (740M parameters, up to 8,192 tokens, Apache 2.0), and I did not check whether Ollama has it. Qwen's model card lists Apache 2.0 for the 0.6B model. Read on 27 Nov 2026 |

v1's paid rows, text-embedding-3-small (OpenAI) and embed-english-v3.0 (Cohere), are moved to Not required: both charge per token. v1 also quoted 8 to 12 ms per local embedding and 120 to 140 ms for cloud ones without a source, so let `embedding_eval.py` measure speed on your own machine.

- [ ] **WATCH ALL** · [Vector Databases: from Embeddings to Applications](https://www.deeplearning.ai/short-courses/vector-databases-embeddings-applications) · DeepLearning.AI, 55 minutes, free to audit. The best structured foundation: embeddings, indexing, retrieval.
- [ ] **WATCH ALL** · [RAG From Scratch](https://www.youtube.com/playlist?list=PLfaIDFEXuae2LXbO1_PKyVJiQ23ZztA0x) · Lance Martin, LangChain. A short-video series from indexing to retrieval to generation (new in v2). A one-video version is [Learn RAG From Scratch](https://www.youtube.com/watch?v=sVcwVQRHIc8).
- [ ] **SELECTIVE** · [Use Vector Embeddings to Create an AI Assistant](https://www.youtube.com/watch?v=yfHHvmaMkcA) · Ania Kubow, freeCodeCamp, about 1 h. Take the sections on what embeddings are and how vectors and databases work together. Its code uses the OpenAI API, so run your own examples with Ollama. The ID comes from freeCodeCamp's announcement page, not from a search listing.
- [ ] **READ** · [Ollama embedding models](https://registry.ollama.ai/blog/embedding-models) · Pull and serve nomic-embed-text, mxbai-embed-large and all-minilm. The API is `/api/embed`, or `ollama.embed()` in Python.
- [ ] **SKIM** · [MTEB leaderboard](https://huggingface.co/spaces/mteb/leaderboard) \[v1, unchecked\] · Embedding benchmark rankings; filter by retrieval task and language. Use it for a shortlist: your own gold set decides.

v1's Fireship link (Vectors and Embeddings in 10 Minutes) opens a different video, OpenAI Embeddings and Vector Databases Crash Course, which needs a paid API. It is replaced by the three videos above.

### 6.2 Vector stores

- [ ] **WATCH ALL** · [Getting Started with Qdrant](https://www.youtube.com/watch?v=LRcZ9pbGnno) · A practical walkthrough; watch it beside the docs. v1 called it Qdrant in 30 Minutes.
- [ ] **READ** · [Qdrant hybrid queries](https://qdrant.tech/documentation/search/hybrid-queries/) · Built-in dense plus sparse search with fusion. The primary reference for this phase.
- [ ] **READ** · [Qdrant quickstart](https://qdrant.tech/documentation/quickstart/) \[v1, unchecked\] · Local and cloud setup, collections, upsert, payload filtering.
- [ ] **WATCH ALL** · [Retrieval Optimization: From Tokenization to Vector Quantization](https://learn.deeplearning.ai/courses/retrieval-optimization-from-tokenization-to-vector-quantization) · DeepLearning.AI with Qdrant, 1 h 33 min, free to audit (new in v2).
- [ ] **READ** · [RedisVL semantic cache](https://redis.io/docs/latest/develop/ai/redisvl/user_guide/llmcache) · The semantic caching layer: vector similarity with a time to live. It replaces v1's Redis VSS page, which has moved.
- [ ] **SKIM** · [pgvector on PGXN](https://pgxn.org/dist/vector) · Vectors inside Postgres: the alternative store, and the one behind a memory video in Phase 9.

> **Cache rule.** A semantic cache can return a wrong answer for a question that only looks similar. Start with a strict similarity threshold, log every hit, and review 20 hits by hand before you trust it.

### 6.3 Hybrid RAG: BM25, dense, RRF and reranking

Reciprocal Rank Fusion scores each document by its position in every ranked list:

```latex
\mathrm{RRF}(d) = \sum_{r \in R} \frac{1}{k + \mathrm{rank}_r(d)}
```

Here R is the set of ranked lists (dense and BM25), rank of d in list r is its position, and k is a constant, commonly 60.

- [ ] **WATCH ALL** · [Reciprocal Rank Fusion in Python: Combine BM25 and Embedding Search](https://www.youtube.com/watch?v=tHTQw-zHxks) · Title-checked; channel not confirmed. Watch it before you implement; RRF is about 10 lines of Python. It replaces v1's RRF link, whose ID I could not match.
- [ ] **SELECTIVE** · [Hybrid Search in RAG Explained](https://www.youtube.com/watch?v=D8LmsEOJvPI) · Title-checked; channel not confirmed. A second visual take on dense plus sparse.
- [ ] **READ** · [bm25s: fast BM25 in Python](https://arxiv.org/html/2407.03618v1) · The paper behind the fast BM25 library for your sparse side (new in v2). v1's [rank\_bm25](https://github.com/dorianbrown/rank_bm25) \[v1, unchecked\] also works.
- [ ] **READ** · [FlashRank](https://github.com/PrithivirajDamodaran/FlashRank) · Local cross-encoder reranking, top 20 to top 5. Runs on CPU with no API key.

v1's LangChain EnsembleRetriever page has moved, and you do not need it: Qdrant fuses dense and sparse results with RRF natively.

## Phase 7 · Production API, Docker, eval CI and security

This phase separates a demo builder from a production engineer: a streaming API in a container, eval tests that block bad merges, and defences against prompt injection and runaway cost. About 89 hours over 7 weeks; v1 packed it into 5, which needed about 18 hours a week. Tools: FastAPI, Docker, DeepEval, GitHub Actions, Guardrails AI, tiktoken, slowapi.

> **Eval-first law.** No prompt change ships without a passing automated test suite. CI must block the merge if faithfulness falls below 0.85, answer relevancy below 0.80, or hallucination rises above 0.15.

**Lab.** A containerised FastAPI app with (1) a `/chat/stream` endpoint that streams over Server-Sent Events, (2) GitHub Actions CI that runs DeepEval on every push and blocks the merge on threshold violations, (3) security middleware: prompt-injection detection and per-IP rate limiting at 20 requests a minute, (4) token-budget enforcement before every LLM call, and (5) Guardrails AI validation on all outputs. Every CI gate must be green.

**Gate.** Show each defence working in the README: (a) lower faithfulness on purpose and show the merge blocked, then fix it and show green; (b) the 21st request in a minute from one IP gets a 429 with a Retry-After header; (c) an oversize input is rejected by the token budget before any model call; (d) invalid JSON from the model is caught by Guardrails.

| Eval metric | Threshold | Blocks the merge? | Tool |
| --- | --- | --- | --- |
| Faithfulness | at least 0.85 | Yes, CI fails | DeepEval FaithfulnessMetric |
| Answer relevancy | at least 0.80 | Yes, CI fails | DeepEval AnswerRelevancyMetric |
| Hallucination | at most 0.15 | Yes, CI fails | DeepEval HallucinationMetric |
| Contextual recall | at least 0.75 | Warning only | DeepEval ContextualRecallMetric |

These are v1's starting values, not industry constants. The judge model changes the scores, and a small free or local judge is noisier than a large one. Calibrate against about 30 hand-labelled cases (Phase 7B) before you trust a threshold.

> **The CI judge.** GitHub's hosted runners cannot reach the Ollama on your laptop. In CI, call a Gemini free-tier Flash-Lite model with synthetic or public test data only, keeping the key in a repository secret, or run a tiny model on the runner's CPU, which is slower. Keep local-judge runs for your own machine and private data. A free-tier Flash-Lite model is reported at 500 requests a day, so keep the CI test set small and run the full set on your machine.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| FastAPI: Server-Sent Events, 7.1 | Read first | 30 | 1 |
| Build a Streaming LLM API with FastAPI (video) | Whole video, building along | 45 | 1 |
| Python FastAPI Tutorial, Part 1 (Corey Schafer) | Part 1 only, building along | 45 | 1 |
| Python API Development, Comprehensive Course (freeCodeCamp) | Path operations, Pydantic schemas and dependencies only. Cap 3 hours of the course's 19 | 180 | 2 |
| FastAPI tutorial | The pages on async, request bodies, dependencies and background tasks. Cap 1 hour | 60 | 2 |
| Docker Tutorial for Beginners (TechWorld with Nana), 7.2 | The Docker Compose section and whatever the lab needs; skip the Docker Hub push section. Cap 2 hours | 120 | 3 |
| Containerize a FastAPI app with Docker in 4 minutes | Whole video, building along | 15 | 3 |
| Docker Personal | Read the licence terms | 15 | 3 |
| DeepEval: getting started, 7.3 | Read the three metrics and the CI guide | 45 | 4 |
| Evaluate LLMs in Python with DeepEval (video) | Whole video, building along | 45 | 4 |
| Build a RAG Evaluation System with DeepEval | The parts that differ from your pipeline. Cap 1 hour | 60 | 4 |
| GitHub Actions tutorial (TechWorld with Nana) | The rest of the video you started in Phase 1: workflow YAML, triggers and secrets | 30 | 4 |
| Pytest Tutorial (Arjan Codes) | Whole video before you write tests; add `pytest-asyncio` | 45 | 4 |
| OWASP Top 10 for LLM Applications, 2026, 7.4 | The ten risks on the list page, then the detail pages for LLM01, LLM03 and LLM06. Cap 45 minutes | 45 | 5 |
| OWASP LLM Top 10 2026: 7,714 incidents analyzed (Invicti) | Read the summary of what changed | 30 | 5 |
| Attacking LLM: Prompt Injection (video) | Whole video | 45 | 5 |
| Gandalf (Lakera) | Play until you can name the trick behind each level. Cap 45 minutes | 45 | 5 |
| The lethal trifecta for AI agents (Simon Willison) | Read | 15 | 5 |
| Guardrails AI | Read the README and the validators list, then wrap one LLM call | 45 | 6 |
| slowapi | Read the README, then add the 20-a-minute limit | 30 | 6 |
| tiktoken, 7.5 | Read the README, then count tokens before one call | 30 | 6 |
| LLMLingua | Skim, then defer it | 15 | 6 |

**Core study: 17.25 h** (1035 minutes). **Split of the 89 hours:** study 17.25, practice 35.25, lab 30, gate 3, review 3.5.

### 7.1 FastAPI async streaming (1.5 weeks)

FastAPI 0.135 and later streams Server-Sent Events natively. The endpoint has this shape, adapted from the tutorial below; `generate` is the async token generator you write in the lab, Question is a Pydantic model with one field (text, a string), and the tutorial page has the current signature:

```python
from fastapi import FastAPI
from fastapi.sse import EventSourceResponse, ServerSentEvent

app = FastAPI()

@app.post("/chat/stream", response_class=EventSourceResponse)
async def chat_stream(question: Question):
    async for token in generate(question.text):
        yield ServerSentEvent(data=token, event="token")
    yield ServerSentEvent(raw_data="[DONE]", event="done")
```

- [ ] **READ** · [FastAPI: Server-Sent Events](https://fastapi.tiangolo.com/tutorial/server-sent-events/) · The built-in support. Read it first: v1 predates it, and older tutorials hand-roll the stream.
- [ ] **WATCH ALL** · [Build a Streaming LLM API with FastAPI in Python (Real Time Responses)](https://www.youtube.com/watch?v=twXxb00w1_4) · Title-checked; channel not confirmed. Streams model tokens to a client. It replaces v1's SSE explainer, whose ID I could not match.
- [ ] **SELECTIVE** · [Python FastAPI Tutorial, Part 1: Getting Started](https://www.youtube.com/watch?v=7AMjmCTumuo) · Corey Schafer. A clean start: routes and a first REST API (new in v2).
- [ ] **SELECTIVE** · [Python API Development, Comprehensive Course for Beginners](https://www.youtube.com/watch?v=0sOvCWFmrtA) · freeCodeCamp, Sanjeev Thiyagarajan, about 19 h. Take only path operations, Pydantic schemas and dependencies; skip the rest. It shows a real project structure.
- [ ] **READ** · [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) \[v1, unchecked\] · Async routes, dependency injection, background tasks.

### 7.2 Docker and containers (1 week)

- [ ] **SELECTIVE** · [Docker Tutorial for Beginners](https://www.youtube.com/watch?v=3c-iBn73dDE) · TechWorld with Nana, 3 h. Watch the Docker Compose section and whatever the lab needs; skip the Docker Hub push section.
- [ ] **WATCH ALL** · [Containerize a Python FastAPI app with Docker in 4 minutes](https://www.youtube.com/watch?v=2a5414BsYqw) · Title-checked; channel not confirmed. It replaces v1's FastAPI and Docker video, whose ID I could not match. For multi-stage builds, which v1 asked for, search the Docker docs for multi-stage builds.
- [ ] **READ** · [Docker Personal](https://www.docker.com/products/personal/) · The licence terms: free for individuals, students and small firms (see the Free toolbox).

### 7.3 Eval-first CI/CD (1 week)

- [ ] **READ** · [DeepEval: getting started](https://deepeval.com/docs/getting-started) · FaithfulnessMetric, AnswerRelevancyMetric, HallucinationMetric and the CI guide. DeepEval's docs now live on deepeval.com.
- [ ] **WATCH ALL** · [Evaluate LLMs in Python with DeepEval](https://www.youtube.com/watch?v=HAoKJT3af7Y) · Title-checked; channel not confirmed. Metrics, test cases and a first eval run. It replaces v1's DeepEval video, whose ID I could not match.
- [ ] **SELECTIVE** · [Build a RAG Evaluation System with DeepEval (Full Project, step-by-step)](https://www.youtube.com/watch?v=UhILMAhpxFQ) · Title-checked; channel not confirmed. A complete project to compare with your own pipeline.
- [ ] **SELECTIVE** · [GitHub Actions Tutorial: Basic Concepts and CI/CD Pipeline with Docker](https://www.youtube.com/watch?v=R8_veQiYBjI) · TechWorld with Nana. Workflow YAML, triggers and secrets: the full watch of the video you started in Phase 1.
- [ ] **WATCH ALL** · [Pytest Tutorial](https://www.youtube.com/watch?v=cHYq1MRoyI0) · Arjan Codes, per v1. Watch it before you write tests, and add `pytest-asyncio` for the FastAPI endpoints.

### 7.4 Security and guardrails

> **Critical.** Production LLM apps are attacked through prompt injection from day one, so this module is part of the capstone, not an extra.

| OWASP 2026 risk | What it means for your capstone |
| --- | --- |
| LLM01 Prompt Injection | Untrusted text (user input, retrieved documents) tries to override your instructions. Keep instructions apart from data and give tools least privilege. |
| LLM02 Sensitive Information Disclosure | The system exposes confidential or personal data, in its answers or in side channels such as tool-call arguments, logs and embeddings. Keep secrets out of prompts and validate outputs. |
| LLM03 Excessive Agency | An agent can do more than it should. Give it the fewest tools and the narrowest permissions, and require human approval for irreversible actions (Phase 9). |
| LLM04 Supply Chain | Compromised models, packages or datasets. Pin dependencies with `uv.lock` and take models from sources you recognise. |
| LLM05 Data and Model Poisoning | Bad documents poison retrieval or training. Control what enters ingestion. |
| LLM06 Unbounded Consumption | Runaway cost or denial of service. Rate limits and token budgets, built in this phase. |
| LLM07 Misinformation | Wrong, incomplete or unsupported answers that look credible enough to be acted on. Faithfulness evals and citations. |
| LLM08 Hidden Context Exposure | OWASP's page describes hidden control context, such as a system prompt, being exposed, inferred or reconstructed. Invicti says this renames and expands 2025's System Prompt Leakage; OWASP's page does not say so. Assume your system prompt can be read. |
| LLM09 Vector and Embedding Weaknesses | Leaky or manipulated vector stores. Filter by tenant and access rights inside the retrieval query. |
| LLM10 Improper Output Handling | Unvalidated model output reaches a browser, shell or database. Validate with Pydantic and Guardrails; never execute raw model output. |

OWASP's list page for the 2026 edition (read on 24 Nov 2026; its page metadata shows 3 Nov 2026) prints the same ten names and IDs as this table and links a detail page for each risk. OWASP's resource page for the edition (dated 3 Aug 2026) does not print the names, and the list page's own Download buttons point to the 2025 edition's page. Three secondary summaries (Invicti, Superblocks and HackerDNA, read 10 Nov 2026) print the same names. v1's 2025 list is superseded. The meanings below are my own short summaries; I checked them against OWASP's detail pages for all ten risks on 26 Nov 2026.

- [ ] **READ** · [OWASP: 2026 Top 10 Critical Security Risks for LLM Applications](https://genai.owasp.org/top-10-for-llm-applications-2026/) · OWASP's own page for the 2026 list: the ten risks, each linking to a detail page. Read the detail pages for [LLM01](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), [LLM03](https://genai.owasp.org/llm2026/llm032026-excessive-agency/) and [LLM06](https://genai.owasp.org/llm2026/llm062026-unbounded-consumption/) and skim the rest. The page's Download buttons point to the 2025 edition; the 2026 download sits on the edition's resource page (linked in Sources).
- [ ] **READ** · [OWASP LLM Top 10 2026: 7,714 incidents analyzed (Invicti)](https://www.invicti.com/blog/web-security/owasp-llm-top-10-2026-whats-new) · A secondary summary (dated 5 Aug 2026) that names all ten risks and what changed from 2025, including its claim that System Prompt Leakage was renamed Hidden Context Exposure, which OWASP's own page does not state.
- [ ] **WATCH ALL** · [Attacking LLM: Prompt Injection](https://www.youtube.com/watch?v=Sv5OLj2nVAQ) · Demonstrations of prompt-injection attacks. v1 called this video LLM Security: Prompt Injection Attacks Explained; the confirmed title is Attacking LLM - Prompt Injection.
- [ ] **PRACTICE** · [Gandalf, Lakera's prompt-injection game](https://www.lakera.ai/news/gandalf-new-ui-and-enhanced-ai-security-education) · Try to make a model give up a password and feel the attacks first-hand (new in v2). The link is Lakera's news page about it; search for Gandalf to play.
- [ ] **READ** · [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) · Simon Willison: private data, untrusted content and a way to send data out are what make an agent exploitable together (new in v2).
- [ ] **READ** · [Guardrails AI](https://github.com/guardrails-ai/guardrails) · Guards and validators (valid JSON, secret detection, toxic language). Wrap every LLM call. v1's docs link could not be reached, but the repository can.
- [ ] **READ** · [slowapi](https://github.com/laurentS/slowapi) · Rate limiting for FastAPI: per IP 20 requests a minute, per user 100 an hour, returning 429 with a Retry-After header.

### 7.5 Context window management (light, about 2 hours with the lab step)

Add token counting and a hard chunk limit now. Save LLMLingua for when real throughput data shows that cost is the bottleneck.

- [ ] **READ** · [tiktoken](https://github.com/openai/tiktoken) · Count tokens before every LLM call and enforce a hard input limit; that blocks cost attacks. tiktoken matches OpenAI tokenizers exactly and only estimates other model families, so use the provider's own counter when it has one.
- [ ] **SKIM** · [LLMLingua](https://github.com/microsoft/LLMLingua) · Prompt compression. v1 quotes 3 to 5 times compression with under 5% accuracy loss; I did not verify that. Defer it until scale.

v1's token-cost video and its Anthropic token-counting API page are dropped: the video's ID could not be matched, and the counting API belongs to the paid Claude API. Karpathy's tokenizer lecture in Phase 8 is the best explanation of why tokens cost what they cost.

## Phase 7B (new) · Eval engineering and red-teaming

Phase 7 gave you CI gates; this phase makes sure the numbers behind them mean something. You read real failures, label them by hand, build a judge for the biggest failure mode, check it against your labels, and attack your own app. About 20 hours over 2 weeks. Tools: DeepEval, promptfoo, a CSV file for labels.

**Lab.** On your Phase 6 RAG app: (1) log 100 traces (question, retrieved chunks, answer) from synthetic or public data. (2) Read 30 of them and label each pass or fail, with a one-line note on what went wrong. (3) Group the notes into failure categories and count them. (4) Build an LLM judge for the biggest category, run it on the same 30 and compare it with your labels. (5) Add the judge to CI as a non-blocking metric first. (6) Run a promptfoo red-team suite against `/chat/stream` and fix the top finding.

**Gate.** The README reports (a) how many of your fails the judge catches and how many of your passes it keeps, on the 30 labels; (b) the failure categories with counts; (c) one category you fixed, with a before and after number. A judge that misses many of your fails is not ready to gate a merge: fix its prompt first.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| Why AI evals are the hottest new skill (Lenny's Podcast) | Whole video at 1.25x. Cap 90 minutes | 90 | 1 |
| LLM Evals: Common Mistakes (Hamel Husain) | Whole video | 45 | 1 |
| Your AI Product Needs Evals (Simon Willison) | Read | 15 | 1 |
| Evals, error analysis and better prompts (Lenny's Newsletter) | Read | 30 | 1 |
| Evaluating AI Agents (DeepLearning.AI with Arize) | Whole course, 2 h 16 min; take it once, here | 135 | 1-2 |
| promptfoo introduction | Read, then run one test | 30 | 2 |
| promptfoo: LLM red teaming | Read, then run the suite against `/chat/stream` | 45 | 2 |
| Ragas docs | Skim the metric names and compare them with DeepEval's. Hard stop | 15 | 2 |
| Chip Huyen's blog | Skim the evaluation posts, hard stop | 15 | 2 |

**Core study: 7 h** (420 minutes). **Split of the 20 hours:** study 7, practice 3, lab 7, gate 2, review 1.

### 7B.1 Resources

- [ ] **WATCH ALL** · [Why AI evals are the hottest new skill for product builders](https://www.youtube.com/watch?v=BsWxPI9UM4c) · Lenny's Podcast. Why teams that review real failures ship better AI products. Title-checked.
- [ ] **WATCH ALL** · [LLM Evals: Common Mistakes](https://www.youtube.com/watch?v=GL0XhAj5LPE) · Hamel Husain. What goes wrong when teams build evals, and how to avoid it.
- [ ] **READ** · [Your AI Product Needs Evals, via Simon Willison](https://simonwillison.net/2024/Mar/31/your-ai-product-needs-evals) · The case for evals built on your own failures.
- [ ] **READ** · [Evals, error analysis and better prompts (Lenny's Newsletter)](https://www.lennysnewsletter.com/p/evals-error-analysis-and-better-prompts) · A written walkthrough of error analysis.
- [ ] **WATCH ALL** · [Evaluating AI Agents](https://learn.deeplearning.ai/courses/evaluating-ai-agents) · DeepLearning.AI with Arize, 2 h 16 min, free to audit. Take it once, here.
- [ ] **READ** · [promptfoo introduction](https://promptfoo.dev/docs/intro/) · A free command-line tool for prompt tests.
- [ ] **READ** · [promptfoo: LLM red teaming](https://promptfoo.dev/docs/guides/llm-redteaming) · Automated attacks against your own app.
- [ ] **SKIM** · [Ragas docs](https://docs.ragas.io/en/latest/genindex.html) · A second eval library for RAG; compare its metric names with DeepEval's. The link is the docs' index page.
- [ ] **SKIM** · [Chip Huyen's blog](https://huyenchip.com) · Long-form posts on building generative AI systems; browse for the evaluation posts.

## Phase 8 · Model internals, local serving and fine-tuning

This phase gives you the internals knowledge that separates an engineer who understands models from one who only calls APIs. Byte-pair tokenization explains why context limits exist, why prefix caching saves money, and why some prompts cost more than others. About 45 hours over 4 weeks (v1 allowed 3). Tools: Karpathy's series, Ollama, vLLM, Unsloth with QLoRA, matplotlib.

> **Critical.** Code every line of the three Karpathy videos (micrograd, GPT and the Tokenizer) in a Colab notebook; do not just watch. The tokenizer section alone explains context limits, token pricing and prefix caching, all of which you need for cost control in Phase 10.

**Lab.** Build a benchmark table of 4 models with these columns: tokens per second, peak VRAM in GB, cost per 1K tokens, accuracy rating. Chart it with matplotlib. It proves you understand the cost-quality frontier that every company optimises.

Pick sizes that fit the memory of the GPU your notebook gives you (nvidia-smi prints it), not your laptop. v1 suggested Phi-4, Llama-3.2-3B and Qwen-3 plus one cloud API, but Phi-4 is a 14B model, too big for your laptop and a heavy choice for a free notebook GPU (Unsloth's own minimum for training a 14B model is 8.5 GB). Use a 3B model, a 7B or 8B model in 4-bit, a small Qwen3 and one free-tier cloud model such as a Gemini Flash-Lite. The cost column will read $0 for local and free-tier rows, so add a paid-tier price column from the provider's pricing page, or the chart has no cost axis.

**Gate.** (a) The benchmark table and chart are in the README. (b) A QLoRA run finished once on a 3B or 7B model, with its loss curve saved. (c) Using the tokenizer you built, you can say why text in a less common language such as Urdu usually costs more tokens than the same sentence in English.

**Light-work route.** Run every training job in a free Colab or Kaggle notebook, not on your laptop: the QLoRA fine-tune (Unsloth publishes free notebooks; the catches and starting settings are in Your laptop and light-work mode) and every Karpathy code-along (micrograd, the GPT video, the Tokenizer video and any makemore or nanoGPT video). For a code-along, open a new notebook, type along in it, and use a GPU runtime when the video trains the GPT model. Save the notebooks, the loss curve and the adapter, and download them before the session ends. Run the 4-model benchmark in one free Colab or Kaggle GPU notebook as well, so that every row is measured on the same GPU, and write the GPU name that nvidia-smi prints under the table: load one model at a time, free its memory before the next, and write each result to a results file as you go, because a notebook can disconnect. I did not test Ollama or vLLM inside a notebook; if either fails there, measure with the Hugging Face Transformers library instead. Add a fifth row for the small model you actually serve on your V14 CPU, mark its VRAM cell n/a, and note that it ran on a different machine.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| micrograd (Karpathy), 8.1 | Whole video, coding along in a Colab notebook; the budget is 1.5 to 2 times the video's length | 240 | 1 |
| Let's build GPT (Karpathy) | Whole video, coding every line in a Colab notebook (the video is about 2 hours) | 240 | 2 |
| Let's build the GPT Tokenizer (Karpathy) | Whole video, coding every line in a Colab notebook (about 2 hours); the gate's Urdu question needs it | 240 | 3 |
| Neural Networks: Zero to Hero index | Open the index and note the makemore and nanoGPT videos | 15 | 3 |
| makemore or nanoGPT video from the index | Optional, after the three videos. Cap 2 hours | (120) | 3-4 |
| Deep Dive into LLMs like ChatGPT | Optional, after the three videos; long, so split it over two sessions. Cap 3 hours | (180) | 3-4 |
| Stanford CME295 | Optional: skim the syllabus, hard stop | (15) | 4 |
| Run LLMs Locally: Ollama Beginner Tutorial, 8.2 | Whole video, building along | 45 | 4 |
| Ollama model library | Skim; check each model's download size against your RAM | 15 | 4 |
| Ollama thinking | Read, then try one thinking model | 30 | 4 |
| Serve LLMs Locally in Python: vLLM | Whole video; run its commands in a Colab or Kaggle GPU notebook, not on your laptop | 45 | 4 |
| vLLM quickstart | Skim, only if the video leaves a gap | 15 | 4 |
| Unsloth requirements | Read the VRAM table, then check the GPU memory your notebook gives you before you pick a model size | 15 | 4 |
| unslothai/unsloth | Skim the README | 15 | 4 |

**Core study: 15.25 h** (915 minutes). **Split of the 45 hours:** study 15.25, practice 14.75, lab 11 (benchmark 6, QLoRA run 5), gate 2, review 2.

### 8.1 The Karpathy series: code every line (3 weeks)

- [ ] **WATCH ALL** · [The spelled-out intro to neural networks and backpropagation: building micrograd](https://www.youtube.com/watch?v=VMj-3S1tku0) · Andrej Karpathy. The first video of the series: backpropagation from scratch. Watch it before GPT (new in v2).
- [ ] **WATCH ALL** · [Let's build GPT: from scratch, in code, spelled out](https://www.youtube.com/watch?v=kCc8FmEb1nY) · Andrej Karpathy, about 2 h. Self-attention, the transformer, the forward pass. Code every line.
- [ ] **WATCH ALL** · [Let's build the GPT Tokenizer](https://www.youtube.com/watch?v=zduSFxRajkE) · Andrej Karpathy, about 2 h. The BPE algorithm and merge rules; it explains token pricing and context limits.
- [ ] **SELECTIVE** · [Neural Networks: Zero to Hero](https://github.com/karpathy/nn-zero-to-hero) · Andrej Karpathy. The series index with every video link; makemore and nanoGPT matter most after the videos above. v1's playlist link could not be checked, so use this index.
- [ ] **SELECTIVE** · [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) · Andrej Karpathy. How pretraining, fine-tuning and reinforcement learning fit together (new in v2). Long; watch it at 1.25x.
- [ ] **SKIM** · [Stanford CME295: Transformers and LLMs](https://cme295.stanford.edu/syllabus/) · A university lecture course on the same ground, if you want it in lecture form (new in v2). Check the page for the video links.

### 8.2 Local model serving and fine-tuning (1 week)

- [ ] **WATCH ALL** · [Run LLMs Locally: Ollama Beginner Tutorial (Python)](https://www.youtube.com/watch?v=KGY0_0j8MZQ) · Title-checked; channel not confirmed. Pull models, run the local server, call it from Python. It replaces v1's Ollama video, whose ID I could not match.
- [ ] **SKIM** · [Ollama model library](https://ollama.com/library) \[v1, unchecked\] · Browse models and their sizes; compare each download size with your RAM (Your laptop and light-work mode lists the sizes I read).
- [ ] **READ** · [Ollama thinking](https://docs.ollama.com/capabilities/thinking) · How to switch reasoning on and off for thinking models such as Qwen3. You use it again in Phase 9.
- [ ] **SELECTIVE** · [Serve LLMs Locally in Python: vLLM with an OpenAI-Compatible API](https://www.youtube.com/watch?v=1GlQJnwzDJw) · Title-checked; channel not confirmed. vLLM targets Linux, its quickstart lists GPU platforms and gives no CPU-only steps, and your V14 has no NVIDIA GPU, so run its commands in a free Colab or Kaggle GPU notebook, or just watch the video; I did not test vLLM in a notebook. It replaces v1's vLLM video, whose ID I could not match.
- [ ] **SKIM** · [vLLM quickstart](https://docs.vllm.ai/en/latest/getting_started/quickstart/) · Reference for configuration when the video is not enough.
- [ ] **READ** · [Unsloth requirements](https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements.md) · Minimum VRAM for 4-bit QLoRA: 3B 3.5 GB, 7B 5 GB, 8B 6 GB, 9B 6.5 GB, 11B 7.5 GB, 14B 8.5 GB. The page calls these absolute minimums, so leave headroom. You will run it in a Colab or Kaggle notebook, so the page's platform notes do not apply to you; use the table to pick a size that fits the notebook's GPU. Run one QLoRA fine-tune for intuition, not for a product.
- [ ] **SKIM** · [unslothai/unsloth](https://github.com/unslothai/unsloth) \[v1, unchecked\] · v1's repository link; the requirements page above is the one I confirmed.

## Phase 9 · LangGraph agents, memory and observability

LangGraph gives you cyclic state machines in which agents loop, branch and escalate, far beyond linear chains. Memory is the 2026 addition that matters most: agents without proper memory fail in their first real multi-turn conversation. About 68 hours over 6 weeks (v1 allowed 4). The four subsections add up to 5 weeks; the sixth week is for the lab and the gate. Tools: LangGraph, Gemini free tier or local Qwen3, Langfuse, Qdrant, Redis.

**Lab.** A LangGraph state machine that (1) fetches prompts from Langfuse at run time, (2) routes simple tasks to a free-tier Flash-Lite model, (3) routes complex reasoning to a Gemini Flash model with thinking switched on, or to a small local Qwen3 thinking model, (4) implements all 3 memory types, and (5) traces every node in Langfuse with span-level detail. Demonstrate that a preference from session 1 applies automatically in session 5. Use invented preferences only, never real personal data, because the Gemini free tier may use your prompts to improve Google products. The free Flash models are reported at about 20 requests a day (see the Free LLM access ladder), so test the reasoning path on 5 to 10 hard questions and use the small local Qwen3 for the rest.

**What changed from v1.** v1 routed simple tasks to Gemini 2.5 Flash and hard ones to Claude with `budget_tokens=8000`. Gemini 2.5 Flash is superseded (Google's release notes of 18 Sep 2026 limit the 2.5 models to users who have actively used them and tell new projects to use 3.5 Flash-Lite or 3.8 Flash; on 1 Nov 2026 the free tier lists Gemini 3.8 Flash, 3.6 Flash, 3.5 Flash-Lite and 3.1 Flash-Lite), and the Claude API is paid. Keep model names in one config file, because they change. Anthropic's docs now deprecate `budget_tokens`, and Claude 4.7 and later reject it with an error; if you ever use Claude, use adaptive thinking with an effort setting instead.

**Gate.** (a) Start a fresh process for session 5 with the short-term state and checkpointer wiped. A preference stored in session 1 still shapes the answer, and the Langfuse trace shows the long-term memory lookup as its own span. (b) The router sends a simple question to the cheap model and a hard one to the reasoning model, and the trace shows both.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| Complete LangGraph Course for Beginners (video), 9.1 | Whole video, building along. Cap 2.5 hours | 150 | 1 |
| AI Agents in LangGraph (DeepLearning.AI) | Whole course, 1 h 32 min | 105 | 1 |
| LangGraph reference | State, nodes, edges and persistence pages. Cap 45 minutes | 45 | 2 |
| LangGraph: add human-in-the-loop | Read, then build the approval node for the Slack escalation | 30 | 2 |
| LangChain Academy: Introduction to LangGraph | Optional: the free course (the page says about 6 hours of video in 55 lessons). Take Modules 1 and 2 only. Cap 2 hours | (120) | 2 |
| Gemini thinking, 9.2 | Read | 30 | 3 |
| Ollama thinking | Re-read the options only; you read it in Phase 8 | 15 | 3 |
| Claude extended thinking and adaptive thinking | Skim to see how `budget_tokens` was replaced | 15 | 3 |
| 10 min Walkthrough of Langfuse, 9.3 | Whole video | 15 | 4 |
| RAG Observability and Evaluations with Langfuse | Whole video. Cap 45 minutes | 45 | 4 |
| Langfuse self-hosting | Read the overview; in light-work mode you use Cloud Hobby | 30 | 4 |
| Langfuse docs | Read the tracing and prompt management pages | 45 | 4 |
| OpenTelemetry GenAI semantic conventions | Skim, hard stop | 15 | 4 |
| LangGraph Tutorial: Conversation State with Checkpoints and Memory, 9.4 | Whole video | 45 | 5 |
| LangGraph: Persistence (video) | Whole video at 1.25x. Cap 30 minutes | 30 | 5 |
| LangGraph - Long-Term Memory Agent | Whole video | 45 | 5 |
| Long-term memory with PostgreSQL and pgvector in LangGraph | Optional, if you choose pgvector over Qdrant. Cap 45 minutes | (45) | 5 |

**Core study: 11 h** (660 minutes). **Split of the 68 hours:** study 11, practice 21, lab 30, gate 3, review 3.

### 9.1 LangGraph state machines (2.5 weeks)

- [ ] **WATCH ALL** · [Complete LangGraph Course for Beginners](https://www.youtube.com/watch?v=pdeJgUolRk0) · Title-checked; channel not confirmed. Typed state, nodes, conditional edges. It replaces v1's LangGraph video, whose ID I could not match.
- [ ] **WATCH ALL** · [AI Agents in LangGraph](https://www.deeplearning.ai/courses/ai-agents-in-langgraph) · DeepLearning.AI, 1 h 32 min, free to audit (new in v2).
- [ ] **READ** · [LangGraph reference](https://reference.langchain.com/python/langgraph/) · State, nodes, edges and persistence. v1's LangGraph docs address has moved to docs.langchain.com.
- [ ] **READ** · [LangGraph: add human-in-the-loop](https://docs.langchain.com/oss/python/langgraph/add-human-in-the-loop) · Interrupt nodes and approval flows: the pattern behind the Slack escalation when confidence falls below 70%.
- [ ] **SELECTIVE** · [LangChain Academy: Introduction to LangGraph](https://academy.langchain.com/courses/intro-to-langgraph) · Optional. The course page says it is free and has 6 hours of video content in 55 lessons across six modules. Take Module 1 (Introduction) and Module 2 (State and Memory) only if the courses above leave a gap, and stop at 2 hours. v1 listed this course; the catalogue page shows no prices.

### 9.2 Reasoning models (0.5 week)

- [ ] **READ** · [Gemini thinking](https://ai.google.dev/gemini-api/docs/thinking) · How thinking works in the Gemini API and how to control it: the free-tier route for the router's hard path.
- [ ] **READ** · [Ollama thinking](https://docs.ollama.com/capabilities/thinking) · The same idea locally, with a thinking model such as Qwen3.
- [ ] **SKIM** · [Claude extended thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) and [adaptive thinking](https://platform.claude.com/docs/en/build-with-claude/adaptive-thinking) · Free to read, though the API is paid. Read them to see how `budget_tokens` was replaced.

v1's extended-thinking video could not be matched, and I found no verified replacement video, so the docs above are the source for this subsection.

### 9.3 Prompt registry and observability (1 week)

- [ ] **WATCH ALL** · [10 min Walkthrough of Langfuse](https://www.youtube.com/watch?v=2E8iTvGo9Hs) · Title-checked; channel not confirmed. Tracing and prompt management at a glance. It replaces v1's Langfuse video, whose ID I could not match.
- [ ] **SELECTIVE** · [RAG Observability and Evaluations with Langfuse](https://www.youtube.com/watch?v=h5hqelg0_wc) · Title-checked; channel not confirmed. Traces and evals on a RAG app.
- [ ] **READ** · [Langfuse self-hosting](https://langfuse.com/docs/self-hosting) · Run it free with Docker Compose. The cloud Hobby plan gives 50k units a month, 30 days of data and 2 users.
- [ ] **READ** · [Langfuse docs](https://langfuse.com/docs) \[v1, unchecked\] · Tracing, prompt management, cost tracking and eval scores.
- [ ] **SKIM** · [OpenTelemetry GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) · Vendor-neutral names for LLM spans, so your traces mean the same thing in any tool (new in v2).

### 9.4 Memory architecture for agents (1 week)

> **Implement all three.** Short-term memory alone gives repetitive responses, long-term alone gives no cross-session learning, and episodic alone gives no preference retention.

| Memory type | Storage | Scope | Implementation |
| --- | --- | --- | --- |
| Short-term | In-memory list | Current session | Keep the last K messages. Summarise the overflow with a Flash-Lite model. This prevents unbounded context. |
| Long-term | Qdrant vector store | Persistent across sessions | At session end, extract facts, embed them and store them. At session start, retrieve with the first message as the query. |
| Episodic | Redis with a time to live | Task-scoped, 24 hours | Log every tool call and its result. Never repeat a failed strategy with identical parameters. Entries expire on their own. |

- [ ] **WATCH ALL** · [LangGraph Tutorial: Conversation State with Checkpoints and Memory](https://www.youtube.com/watch?v=crS0PNjElWo) · Title-checked; channel not confirmed. Short-term state and checkpointers.
- [ ] **SELECTIVE** · [LangGraph: Persistence](https://www.youtube.com/watch?v=YE6A5d8kNp4) · Title-checked; channel not confirmed. Persistence across runs.
- [ ] **WATCH ALL** · [LangGraph - Long-Term Memory Agent](https://www.youtube.com/watch?v=pzMiZTEqI3Q) · Title-checked; channel not confirmed. Cross-session memory: the basis of your long-term store.
- [ ] **SELECTIVE** · [How to add long-term memory using PostgreSQL + pgvector to LangGraph agent](https://www.youtube.com/watch?v=wKeFV11Uvds) · Title-checked; channel not confirmed. Optional: the same idea on pgvector instead of Qdrant.

These four replace v1's LangGraph memory video, whose ID I could not match; v1's persistence docs page has moved, and the LangGraph reference above covers checkpointers.

## Phase 9B (new) · Agent protocols and the SDK landscape

Agents now talk to tools and to each other through shared protocols, and several agent SDKs compete with LangGraph. This phase teaches the protocols (MCP and A2A) and how to read a second SDK, so you can work with whatever stack a team already has. About 12 hours over 1 week. Tools: MCP, A2A, Agent Skills, OpenAI Agents SDK, PydanticAI.

**Lab.** (1) Expose your Phase 6 retriever as an MCP server, reusing your Phase 3 skeleton. (2) Have your Phase 9 LangGraph agent call it as an MCP client. (3) Re-implement the same 3-node workflow (retrieve, answer, check) in a second SDK, the OpenAI Agents SDK or PydanticAI, in under 150 lines, pointed at a model you can run for free (check the SDK's docs for how it connects to Ollama or Gemini). (4) Write a one-page comparison: state handling, tool calls, tracing, and which you would pick.

**Gate.** The same eval set (Phase 7B) passes on both stacks within a margin you state, and your comparison names one thing each stack makes easier.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| A2A: The Agent2Agent Protocol (DeepLearning.AI) | Whole course, 1 h 27 min | 90 | 1 |
| How We Build Effective Agents (Barry Zhang) | Whole talk | 30 | 1 |
| A2A specification | Skim the agent card and tasks sections. Cap 30 minutes | 30 | 1 |
| MCP specification: architecture | Re-read it now that you have built a server | 30 | 1 |
| Agent Skills | Read | 30 | 1 |
| OpenAI Agents SDK | Quickstart, handoffs, guardrails and tracing. Cap 45 minutes | 45 | 1 |
| PydanticAI | The introduction and agents pages. Cap 45 minutes | 45 | 1 |
| Hugging Face Agents course | Optional: Unit 0 and the framework survey. Cap 90 minutes | (90) | 1 |
| Anthropic Academy | Optional: browse the course list, then check the price. Cap 15 minutes | (15) | 1 |

**Core study: 5 h** (300 minutes). **Split of the 12 hours:** study 5, practice 1, lab 4.5, gate 1, review 0.5.

### 9B.1 Resources

- [ ] **WATCH ALL** · [A2A: The Agent2Agent Protocol](https://learn.deeplearning.ai/courses/a2a-the-agent2agent-protocol) · DeepLearning.AI, 1 h 27 min, free to audit (new in v2).
- [ ] **WATCH ALL** · [How We Build Effective Agents](https://www.youtube.com/watch?v=D7_ipDqhtwk) · Barry Zhang, Anthropic. Anthropic's talk on building agents that work (new in v2).
- [ ] **READ** · [A2A specification](https://a2a-protocol.org/v1.0.0/specification/) · The agent-to-agent protocol. Skim the sections on the agent card and on tasks.
- [ ] **READ** · [MCP specification: architecture](https://modelcontextprotocol.io/specification/latest/architecture) · Re-read it now that you have built a server. The latest revision (2026-07-28) is stateless; see the note in Phase 3.
- [ ] **READ** · [Agent Skills](https://agentskills.io/) · An open format for giving agents reusable skills (new in v2).
- [ ] **READ** · [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) · A small agent SDK with handoffs, guardrails and tracing.
- [ ] **READ** · [PydanticAI](https://ai.pydantic.dev) · A type-safe agent framework from the Pydantic team; it builds on what you learned in Phase 1.
- [ ] **SELECTIVE** · [Hugging Face Agents course](https://huggingface.co/learn/agents-course/unit0/introduction) · A free course that surveys agent frameworks (new in v2).
- [ ] **SKIM** · [Anthropic Academy](https://anthropic.skilljar.com/) \[price unconfirmed\] · Lists courses on MCP, Agent Skills and subagents. The catalogue and the MCP course page I read show no price. The Academy's home page, academy.claude.com, is headed Free courses on Claude and AI, from Anthropic, but shows no price on its three course cards, which are not these courses. Check the price on the course page before you enrol.

## Phase 10 · Capstone: enterprise answer engine

This is your primary portfolio project, and recruiters will read the code: every function typed, async, tested and documented, with eval CI green on every commit. It is a production-grade system, not a prototype. About 60 hours over 5 weeks (v1 allowed 4). Tools: FastAPI, Redis, Qdrant, LiteLLM, LangGraph, Langfuse, Render, and everything from Phases 1 to 9.

> **Critical.** Eval CI must be green on every single commit. Free hosts sleep when idle: a cold Render free service takes about a minute to wake, so record a 2-minute demo video that a reviewer can watch without waiting.

**The request path.** User JSON enters FastAPI's async loop, then the Redis semantic cache, then the LangGraph router.

- Cache hit: return the cached JSON instantly.
- Cache miss, simple task: a free-tier Flash-Lite model (v1: Gemini 2.5 Flash).
- Cache miss, complex task: a reasoning model (Gemini Flash with thinking, or local Qwen3), then a confidence check. Below 70% confidence, a Slack webhook asks a human (v1: Claude with extended thinking).
- `/dashboard/costs`: the LiteLLM spend endpoints give a per-model cost breakdown.

*[Chart in the roadmap document: capstone request path · cache, router, two models, human check.]*

A cache hit returns at once. A miss goes to the router, then to a cheap model or a reasoning model, and a low-confidence reasoning answer goes to a human on Slack.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| LiteLLM Proxy Tutorial: Track Costs, Budgets, and Multi-Provider Usage, 10.3 | Whole video, building along | 45 | 1 |
| LiteLLM: Free Open Source Gateway (video) | The shorter overview: watch it first if the longer video moves too fast | 15 | 1 |
| LiteLLM cost tracking | Read; mark the Enterprise-only parts | 30 | 1 |
| LiteLLM docs | Read proxy setup and model routing | 30 | 1 |
| Slack: incoming webhooks | Read, then send a test message | 30 | 4 |
| Render: free instances | Read the limits before you deploy | 15 | 5 |
| Qdrant plans | Read the free tier limits | 15 | 5 |

**Core study: 3 h** (180 minutes). **Split of the 60 hours:** study 3, build 50.5, final checklist, demo video and measured numbers 4, review 2.5.

### 10.1 Build plan

| Week | Build | Done when |
| --- | --- | --- |
| 1 | FastAPI, Redis cache and Pydantic validation, with LiteLLM in front of the models | `/chat/stream` answers, and a repeated question comes from the cache |
| 2 | Hybrid retrieval: wire the Phase 6 engine into FastAPI (Qdrant dense, BM25, RRF, FlashRank) with the Redis semantic cache on top. Every query checks the cache first | Cache hit rate above 30% on a replay set of your questions |
| 3 | LangGraph, Langfuse and the model router: integrate the Phase 9 agent, fetch prompts from the Langfuse registry, and route each query. v1's rule sends queries under 500 tokens with low entropy to the cheap model and the rest to the reasoning model; replace it with a rule measured in your Phase 7B error analysis | The trace shows each routing decision |
| 4 | Human-in-the-loop, cost dashboard and final CI: the Slack webhook, `/dashboard/costs`, security middleware and eval gates | A low-confidence answer posts to Slack, and the dashboard shows per-model cost |
| 5 (new) | Deploy and package: Render, Qdrant Cloud, Redis and Langfuse; README with architecture diagram; 2-minute demo video; measured numbers | A live URL, and a README with Recall@5, P50 latency, cache hit rate and cost per query |

### 10.2 The free stack for the capstone

| Component | Free route | The catch |
| --- | --- | --- |
| API | Render free web service | 750 instance hours a month; sleeps after 15 idle minutes; about a minute to wake; free services also count against the workspace's monthly outbound-bandwidth allowance (Render's pages give no figure for the free plan), and if you use it all without a payment method on file, Render suspends your free services for the rest of the month |
| Vectors | Qdrant Cloud free tier, or Qdrant in Docker | 1 GB RAM, 4 GB disk, no high availability, best-effort support. Qdrant's cluster documentation says a free cluster is suspended after 1 week and deleted after 4 weeks of inactivity, so reactivate it before you share the demo and keep the demo video as the fallback |
| Semantic cache | Redis in Docker locally; Redis Cloud free plan for the demo | The free plan is 30 MB, 30 connections, 100 ops a second. The page I read does not say whether it includes vector search; if it does not, run the demo's semantic cache as a second Qdrant collection |
| Tracing | Langfuse self-hosted with Docker Compose, or the Cloud Hobby plan | Self-hosting needs a machine that stays on; Hobby is 50k units a month and 30 days of data |
| Models | Ollama locally; Gemini free tier for the demo | Google may use free-tier content, so the demo uses synthetic or public documents only. The Flash models are reported at about 20 requests a day, so keep them for your measured runs and let the demo fall back to Flash-Lite |
| Cost dashboard | LiteLLM proxy with a database: `/spend/logs`, `/spend/keys`, `/spend/users`, `/user/daily/activity` | The spend report (`/global/spend/report`) and tag-based tracking are Enterprise-only. The database can be a Postgres container in Docker Compose. Render's free Postgres expires 30 days after creation, so keep screenshots of the dashboard in the README |
| Shadow cost | A price table in config, applied to your measured token counts | Free tiers show $0 spend, so the shadow cost shows what the same traffic would cost on a paid plan. Copy the prices from each provider's pricing page on the day |

### 10.3 Resources

- [ ] **WATCH ALL** · [LiteLLM Proxy Tutorial: Track Costs, Budgets, and Multi-Provider LLM Usage](https://www.youtube.com/watch?v=9t-W51EHgzY) · Title-checked; channel not confirmed. Proxy setup, routing and cost tracking. It replaces v1's LiteLLM video, whose ID I could not match.
- [ ] **SELECTIVE** · [LiteLLM: Free Open Source Gateway to Manage All Your LLM Providers](https://www.youtube.com/watch?v=mwP4sdp7gW0) · Title-checked; channel not confirmed. A shorter overview.
- [ ] **READ** · [LiteLLM cost tracking](https://docs.litellm.ai/docs/proxy/cost_tracking.md) · Spend tracking needs a database; the Enterprise-only parts are marked in the table above.
- [ ] **READ** · [LiteLLM docs](https://docs.litellm.ai/) \[v1, unchecked\] · Proxy setup and model routing (cheap versus reasoning).
- [ ] **READ** · [Render: free instances](https://render.com/docs/free) · The free web service limits. v1 deployed on Railway, which gives only $1 of credit a month on its free plan.
- [ ] **READ** · [Qdrant plans](https://qdrant.tech/pricing/comparison/) · The free cloud tier limits.
- [ ] **READ** · [Slack: incoming webhooks](https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks/) · The webhook for the human-in-the-loop node. It fires when the agent's confidence falls below 70%.

v1's Railway page and its Railway deploy video are dropped. I found no verified video for deploying FastAPI to Render; the Phase 7 Docker video and Render's own docs cover the steps.

### 10.4 Final capstone checklist

Tick every item before you call Phase 10 complete.

- [ ] FastAPI `/chat/stream` SSE endpoint
- [ ] Redis semantic cache
- [ ] Hybrid RAG (BM25, dense, RRF, FlashRank)
- [ ] LangGraph state machine
- [ ] Langfuse prompt registry
- [ ] Cheap-model and reasoning-model routing (v1: Gemini Flash and Claude)
- [ ] Slack webhook human-in-the-loop
- [ ] `/dashboard/costs` endpoint, with shadow cost
- [ ] Security middleware
- [ ] Eval CI green on every push
- [ ] Deployed with a live URL (v1: Railway; v2: Render free)
- [ ] README with architecture diagram
- [ ] 2-minute demo video linked from the README (new in v2)
- [ ] Measured numbers in the README: Recall@5, P50 latency, cache hit rate, cost per query (new in v2; Phases 11 and 12 need them)

## Phase 11 · System-design interview prep

Fluent spoken answers win interviews; written notes alone do not. Run this alongside Phase 10: 30 minutes a day in the morning slot that Phase 2 has freed, speaking each answer aloud and timing it to 4 to 5 minutes. About 10 hours over 2 weeks, in parallel. The morning slots give 7 of them (2 weeks of 30 minutes a day); take the other 3 from your Monday, Wednesday and Friday study sessions.

**Gate.** Record all five answers. Each runs 4 to 5 minutes, uses no notes, and includes at least one number you measured yourself (Recall@5, P50 latency, cache hit rate, cost per query or faithfulness). Recall@5 (Phase 6) and faithfulness (Phase 7) already exist in weeks 38 and 39; the other numbers arrive with the capstone, so swap them in when you have them.

> **The numbers below are v1's estimates and have no source.** Replace them with your own capstone measurements before you say them in an interview.

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| Exponent on YouTube | 2 or 3 system-design videos, to learn the structure of a good answer. Cap 2 hours | 120 | 1 |
| Chip Huyen's blog | Read the posts on generative AI platforms for vocabulary. Cap 30 minutes | 30 | 1 |
| Documentation of every tool on your resume | Gemini API, Ollama, Qdrant, LiteLLM and Langfuse: 30 minutes each on their architecture and concept pages | 150 | 1-2 |

**Core study: 5 h** (300 minutes). **Split of the 10 hours:** study 5, speaking practice 3 (each answer aloud three times, with your measured numbers swapped in), gate 1.5, review 0.5.

### 11.1 The 5 system-design questions: prepare all five

| Q | Question | Scripted answer (practise aloud, 4 to 5 minutes) |
| --- | --- | --- |
| 1 | Design a RAG system for 10 million documents. | Ingestion pipeline, then a chunking strategy per document type, then embedding evaluation (show your Recall@5), then Qdrant with HNSW and sharding, then hybrid BM25 plus dense with RRF, then FlashRank reranking, then a Redis semantic cache, then FastAPI streaming. State the targets: Recall@5 above 85%, P50 under 500 ms, and your cost per query. |
| 2 | How would you cut LLM API costs by 50%? | A 5-layer stack: (1) semantic caching, a 30 to 40% hit rate; (2) model routing, a cheap model for simple tasks and a reasoning model for complex ones; (3) LLMLingua on retrieved chunks, 3 to 5 times compression; (4) batch inference for async jobs, which some providers discount by about 50%; (5) prefix caching, with static context first, saving 40 to 60%. Combined realistic reduction: 55 to 70%. |
| 3 | How do you evaluate an LLM app in production? | Three layers: (1) offline evals, where DeepEval gates block every deploy that fails; (2) online sampling of 2 to 5% of production calls, scored by an async eval worker with the scores sent to Langfuse; (3) human feedback, a weekly review of 50 flagged responses. Drift detection: alert when the 7-day rolling faithfulness drops more than 0.05 below baseline. |
| 4 | Walk through debugging a hallucinating RAG system. | Framework: (1) run Recall@5 on the gold set; below 80% means fix retrieval, not generation. (2) Check chunk quality: is the answer actually inside the top 5 chunks? (3) Run the faithfulness scorer: is the model going beyond the context? (4) Add negative prompt constraints. (5) Try a stronger model for hard reasoning tasks. |
| 5 | How do you make an LLM agent production-reliable? | Seven layers: human-in-the-loop for low-confidence or irreversible actions; idempotent tool design (upsert, not insert); exponential backoff retry (1 s, 2 s, 4 s, maximum 3); episodic memory so a failed strategy is not repeated; full Langfuse span tracing; sandboxed code execution; graceful degradation instead of a confident hallucination. |

### 11.2 Resources

- [ ] **SELECTIVE** · [Exponent on YouTube](https://www.youtube.com/@ExponentTV) \[v1, unchecked\] · General system design. Watch any 2 or 3 videos to learn the structure of a good answer.
- [ ] **READ** · [Chip Huyen's blog](https://huyenchip.com) · Write-ups on designing generative AI platforms; read them for architecture vocabulary (new in v2).
- [ ] **READ** · The documentation of every tool you list on your resume: the Gemini API, Ollama, Qdrant, LiteLLM and Langfuse. Technical-depth questions come straight from those tools. v1 pointed at the Anthropic docs because its stack was Claude; the free stack changes the list.

## Phase 12 · Portfolio website

This is packaging, not learning: build it after all three projects exist and ship it before your first application, because no portfolio means lost interview conversions. About 8 hours, one weekend. Tools: Astro, Cloudflare Workers or Vercel Hobby, one technical post.

> **Positioning statement (refine it).** I build production RAG systems, streaming AI APIs, and cost-optimised multi-agent pipelines. The 3 projects to show are the Hybrid RAG Engine (Phase 6), the FastAPI Eval CI App (Phase 7) and the Enterprise Answer Engine (Phase 10).

**Gate: checklist before you send the first application.**

- [ ] Live URL deployed (Cloudflare Workers or Vercel Hobby, both free)
- [ ] Hero section with the positioning statement plus GitHub, LinkedIn and email
- [ ] Exactly 3 projects, each with real metrics (Recall@5 %, P50 ms, cache hit %, cost per query)
- [ ] Skills matrix: languages, frameworks, vector stores, eval tools, models, deployment
- [ ] 1 technical blog post (800+ words, a code snippet, before and after metrics)
- [ ] URL added to your resume, LinkedIn, GitHub profile and email signature

### Study plan

Minutes are budgets (see How much to read and watch). Bracketed rows are optional and are not counted.

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| Astro JS in 30 Challenge: Build a Portfolio Website in 30 minutes | Whole video, building along | 45 | 1 |
| Complete Portfolio Website with Astro and Tailwind CSS | The series introduction (Part 2) only. Cap 1 hour | 60 | 1 |
| Astro tutorial | The steps you need for a portfolio. Cap 1 hour | 60 | 1 |
| Astro on Cloudflare Workers | Read | 15 | 1 |
| Vercel Hobby plan | Skim, hard stop | 15 | 1 |

**Core study: 3.25 h** (195 minutes). **Split of the 8 hours:** study 3.25, site build 2.5, blog post 1.5, gate 0.75.

### 12.1 Resources

- [ ] **WATCH ALL** · [Astro JS in 30 Challenge: Build a Portfolio Website in 30 minutes](https://www.youtube.com/watch?v=ePbamLbqTZo) · Title-checked; channel not confirmed. The fastest route to a first working site. It replaces v1's Astro video, whose ID I could not match.
- [ ] **SELECTIVE** · [Build a Complete Portfolio Website with Astro and Tailwind CSS](https://www.youtube.com/watch?v=rcVLhGdn_Po) · Title-checked; channel not confirmed. The series introduction, Part 2: a fuller build.
- [ ] **READ** · [Astro tutorial](https://docs.astro.build/en/tutorial/0-introduction/) · The official step-by-step build.
- [ ] **READ** · [Astro on Cloudflare Workers](https://developers.cloudflare.com/workers/framework-guides/web-apps/astro) · Cloudflare's Pages overview says "Start new projects with Workers", so deploy the portfolio there. This guide (updated 5 Nov 2026) says a static Astro site needs no adapter: `npm create cloudflare@latest -- my-astro-app --framework=astro` starts one and `npm run deploy` publishes it. Cloudflare's other pages (12 and 25 Nov 2026) say static asset requests are free and unlimited, the free plan allows 20,000 files of up to 25 MiB per Worker version, deploying on every push means connecting your repository to Workers Builds, and Workers does not support a domain whose nameservers are not managed by Cloudflare, so check where your domain's nameservers point before you choose. I did not check HTTPS. The other pages are listed under Sources.
- [ ] **SKIM** · [Vercel Hobby plan](https://vercel.com/docs/plans/hobby) · Free. Vercel's terms (section 4) limit the Hobby plan to personal or non-commercial use, and the plan page itself lists only the usage limits. A personal portfolio fits; check the terms if the site starts selling anything.

## Phase 13 (new) · Launch, job search, open source and the FAU MSc application

The roadmap ends with a job and a master's application, so this phase turns the finished portfolio into applications. About 15 hours over 1.3 weeks.

**The 15 hours.**

- [ ] 3 h: resume, LinkedIn and GitHub profile README. Every project line carries a measured number from your README.
- [ ] 3 h: launch post. Publish the technical post from Phase 12 and link the live demo and the 2-minute video.
- [ ] 4 h: one open-source contribution. Pick a small tool from your stack (for example FlashRank, slowapi, bm25s, Instructor or Guardrails AI) and look for issues labelled good first issue, or for a documentation fix, which counts. I did not check which of these repositories have such issues open today.
- [ ] 3 h: send 10 targeted applications for AI engineer, LLM engineer or applied AI engineer roles, each with a 3-line note that names the one project matching the posting.
- [ ] 2 h: the FAU gap check below.

**Gate.** 10 applications sent, one pull request opened, and the FAU table below filled in.

### Study plan

Phase 13 has no new study. Its 15 hours are the five items in the list above (3 + 3 + 4 + 3 + 2). The reading below sits inside the 2-hour FAU gap check, not on top of it. Minutes are budgets (see How much to read and watch).

| Resource | Take | Min | Wk |
| --- | --- | --- | --- |
| FAU: application requirements (MSc AI) | Requirements, English, GRE, the admissions test, the window and applying early | 20 | 2 |
| FAU: tuition fees for students from non-EU states | The MSc AI amount, who is exempt, and how and when it is paid | 10 | 2 |
| FAU: exemption from or waiver of tuition fees | The hardship waiver: documents, window and who to ask | 10 | 2 |
| FAU: language proficiency | Read the B2 rule, then the score table in FAU's orientation guide that it links to | 15 | 2 |
| FAU study and examination regulations (PDF) | Only the ECTS table, and look for a newer version | 35 | 2 |
| The FAU table in 13.1 | Fill in your status for every row | 30 | 2 |
| DAAD programme page | Cross-check only; its search-result title reads 2024/2025 | (15) | 2 |

**Total: 2 h** (120 minutes), the same 2 hours as the FAU gap check in the list above.

### 13.1 FAU Erlangen-Nürnberg MSc in AI: gap check

The facts below come from DAAD's programme page, FAU's language page and FAU's study regulations, read on 1 Nov 2026. The English, GRE, test, window, fee and tuition rows were checked again on 10 Nov 2026 against FAU's MSc AI application page (see Sources), which is more current than the DAAD listing. The English row was read again on 18 Nov 2026 against the language page, FAU's orientation guide and the application page. The GRE and costs rows and the tuition waiver row were read against ETS's Subject Tests pages and FAU's tuition and exemption pages on 22 Nov 2026. Rules change, so confirm each one on FAU's own pages before you rely on it.

| Requirement | What FAU asks for | Your status (fill in) |
| --- | --- | --- |
| Degree | A bachelor's in computer science; related fields may qualify. An excellent result is expected, and no GPA threshold is stated |  |
| Programming and algorithmics | At least 20 ECTS |  |
| Theoretical computer science and logic | At least 15 ECTS |  |
| Databases and conceptual modelling | At least 5 ECTS |  |
| Mathematics for computer science | At least 20 ECTS |  |
| Software engineering | At least 10 ECTS |  |
| Thesis or equivalent | 12 ECTS |  |
| English | FAU's application page asks for a TOEFL score of at least 80/120 or an equivalent, or a university confirmation that your whole bachelor's degree was taught in English; Duolingo and other language-app certificates do not count. FAU's language page asks for B2 proof and sends you to FAU's orientation guide for the scores: TOEFL iBT 80, IELTS 5.5, Cambridge FCE (B2 First) or BEC Vantage, or telc English B2; TOEFL and IELTS scores are valid for two years (all read on 18 Nov 2026). Since 21 Jan 2026 ETS reports TOEFL iBT on a 1 to 6 scale and shows a comparable 0 to 120 score during a two-year transition, and none of the FAU pages I read says how FAU treats the new scale, so ask FAU which TOEFL score it accepts before you book a TOEFL, or choose one of the other tests in the guide |  |
| Admissions test | An online screening test for all applicants, internal and external: open-book, 60 minutes |  |
| GRE | Non-EU applicants must submit a GRE result: the General Test plus the GRE Subject Test Mathematics, with a percentile average above 60, sent to FAU as designated score recipient (code 1344) and with the 7-digit GRE registration number entered in the application. GATE is the alternative (Computer Science or Data Science and AI papers; Mathematics or Statistics papers are also accepted). FAU ties the rule to nationality: it applies to applicants whose nationality is not that of a Lisbon Convention signatory state, so check yours. Check on ETS's site before you book a window, because ETS says availability may vary by test format and location. Its pages (read on 22 Nov 2026) list the Mathematics Subject Test as offered: computer-delivered at test centres worldwide, with home testing on select dates, in windows each September, October and April. The windows listed now are 14 to 27 Sep 2026, 19 Oct to 1 Nov 2026 and 19 Apr to 2 May 2027; later windows are not listed yet. Keep GATE as the fallback. EU applicants may submit a score, but it is not mandatory |  |
| Application window | Usually the winter semester only: apply 15 February to 31 May, and only once that period has opened |  |
| Costs | A 100 euro processing fee per application for non-EU applicants from winter 2026/27. Tuition for non-EU students who enrol at FAU for the first time from summer semester 2027: 4,000 euros per semester in the MSc AI, halved for part-time study (FAU's MSc AI application page and FAU's tuition page, read on 22 Nov 2026). It is paid through ePayBayern, at enrolment and at the latest ten working days after the payment notice. A semester contribution, currently 82 euros per semester, is payable regardless of tuition (FAU's tuition page). The next row covers waivers |  |
| Tuition waiver | FAU's exemption page (read on 22 Nov 2026) lists a hardship scholarship, open to prospective Bachelor's and Master's students who cannot afford the fees, that waives the tuition for the standard period of study. You apply in the campo portal with a CV, a one-page explanation, and your own and your parents' finances for the last 18 months. The window I found on the page is 2 Nov 2026 to 15 Jan 2027, for a summer 2027 start; it shows none for a winter start, so ask tuition-fees@fau.de when the window for winter 2028/29 opens. Treat an award as uncertain and plan the costs without it. Holders of a DAAD scholarship or another German federal or EU scholarship are exempt (the tuition page adds: subject to Senate approval), and the page lists other exemptions too: established ties to Germany, a severe disability, a leave of absence and some asylum cases. A second waiver, for gifted and talented students, is for those already in their second semester, and its details were still to follow |  |
| Language of study | All compulsory courses and the thesis are in English |  |

Your degree runs 2025 to 2028, and the window recurs each year for the following winter semester. FAU's application page covers applying before your certificate is ready: you need a confirmation from your university that you will receive it soon, a non-EU degree holder must show the full certificate on the day of enrolment, and you cannot enrol first and hand the certificate in later. So the window that fits a 2028 degree is 15 February to 31 May 2028, in your last semester, if your university can issue that confirmation. That reading is my inference, so ask FAU to confirm it.

- [ ] **READ** · [FAU: application requirements for the MSc in AI](https://www.ai.study.fau.eu/prospective-students/application-master/) · The primary source for this gap check: English proof, GRE, test, fees and tuition, and applying before your certificate is ready. Read it first.
- [ ] **READ** · [FAU: tuition fees for students from non-EU states](https://www.fau.eu/studying/international-students/application-and-enrollment-for-international-applicants/tuition-fees-for-students-from-non-eu-states/) · The primary source for the Costs row: the MSc AI amount, who is exempt, and how and when it is paid. The page shows no date, so note the day you read it.
- [ ] **READ** · [FAU: exemption from or waiver of tuition fees](https://www.fau.eu/studying/international-students/application-and-enrollment-for-international-applicants/tuition-fees-for-students-from-non-eu-states/exemption-from-or-waiver-of-tuition-fees/) · The primary source for the Tuition waiver row: the hardship waiver, its documents and its application window, and the exemptions. The window it gives is for a summer 2027 start, so write down who to ask about winter 2028/29.
- [ ] **READ** · [DAAD programme page for the MSc in Artificial Intelligence](https://www2.daad.de/deutschland/studienangebote/international-programmes/en/detail/7657) · A cross-check only: its search-result title reads 2024/2025, so where it differs from FAU's own application page, trust FAU.
- [ ] **READ** · [FAU: language proficiency](https://www.ai.study.fau.eu/prospective-students/living-studying-in-germany/language-proficiency) · Confirms the B2 requirement and links to FAU's orientation guide, which lists the scores.
- [ ] **READ** · [FAU study and examination regulations (PDF, dated 28 March 2024)](https://doc.zuv.fau.de//L1/PO/Tech/Artificial_Intelligence_Master/englisch/MSc_Artificial_Intelligence_FPOMScAI_20240328_en.pdf) · The ECTS table behind the gap check. Look for a newer version before you rely on it.

## Weekly routine and calendar

The same week repeats for the whole plan. The routine below supplies 13.5 to 17 hours a week; the plan needs 13 on average (11.4 to 14.8 by quarter), so most weeks have slack (Q1, at 14.8, needs more than the routine's 13.5-hour minimum) and only exam weeks use the 20% buffer.

| Day | Time | Activity |
| --- | --- | --- |
| Every morning | 30 min | Phase 2 slot. Mon, Wed and Fri: one new NeetCode problem (15-minute timer, then the solution video if you are stuck). The next morning starts with 10 minutes re-implementing it from memory and logging one line in phase2\_log.md; use the rest of that slot to re-solve an earlier problem. Never skip it. Once the problems are logged (the 28 core ones by week 10, all 37 by week 13) every morning re-solves a logged problem; in weeks 38 and 39 it is Phase 11 speaking practice instead. |
| Mon / Wed / Fri | 1.5 to 2 h | Course study for the active phase. Watch at 1x to 1.25x. Notes go in code files, not text: every concept gets a .py file. |
| Tue / Thu | 1.5 to 2 h | Project coding: RAG prototype, MCP server, FastAPI endpoints, eval pipeline. Code, commit, push. A green square every single day. |
| Saturday | 2 to 3 h | Portfolio project: capstone work, deployment, architecture notes, README updates. The longest session of the week. |
| Sunday | 30 to 45 min | Spaced repetition: re-solve 3 to 5 problems from earlier weeks, which is worth more than solving new ones. Update progress\_log.md with what worked, what you struggled with and next week's plan. |
| Exam weeks | Minimum | 1 problem (30 min) plus 1 uv or CLI command practised. No new course material. Keep the daily commit above everything else and let the calendar slide. |

### Calendar: four quarters

Quarters are blocks of plan weeks, not calendar months. The dates are an example for a start on Monday 9 Nov 2026 at Phase 1, stretched by the 20% buffer; if you start on a different Monday, add the same number of days to every date (for a start on Monday 30 Nov 2026, add 21 days: the plan then ends on 5 Dec 2027).

| Quarter | Plan weeks | Phases | Hours | Hours a week | Example dates (with buffer) |
| --- | --- | --- | --- | --- | --- |
| Q1 Foundations | 1 to 13 | 1, 3, 3C, 3D, 4, 5, 5B; Phase 2 in the mornings | 153 + 40 | 14.8 | 9 Nov 2026 to 26 Feb 2027 |
| Q2 Retrieval and production | 14 to 26 | 6, 7, 7B | 160 | 12.3 | 26 Feb to 15 Jun 2027 |
| Q3 Models and agents | 27 to 37 | 8, 9, 9B | 125 | 11.4 | 15 Jun to 16 Sep 2027 |
| Q4 Capstone and launch | 38 to 44 | 10, 12, 13; Phase 11 alongside | 83 + 10 | 13.3 | 16 Sep to 14 Nov 2027 |
| **Total** | **44** | **18 phases** | **571** | **13.0** | **9 Nov 2026 to 14 Nov 2027** |

Starting at Phase 3C on the same date (both gates passed) leaves 496 hours: 37.75 plan weeks, ending about 31 Jul 2027 without the buffer and about 22 Sep 2027 with it.

**Quarter review (30 minutes, last Sunday of each quarter).**

- [ ] Every gate in the quarter passed, with its evidence committed to the repo.
- [ ] Hours logged against the plan. More than 20% behind: move the date; do not skip a gate.
- [ ] Free-tier limits, prices and model names re-checked on the vendor pages listed under Sources.

## Absolute exclusions: do not touch

Every hour spent on these is an hour not spent on RAG, agents, evals and streaming, and it pushes your job date back directly. If a job description you want names one, learn it then, for that job, not before.

| Topic or tool | Why it is excluded |
| --- | --- |
| Classical ML: XGBoost, scikit-learn, Kaggle competitions (Kaggle Notebooks stay as a free GPU) | Zero relevance to LLM APIs, RAG and agents. An entirely disjoint skill set. |
| Andrew Ng ML Specialization (Coursera) | Built for ML researchers: decision trees, SVMs, gradient-descent proofs. None of it appears in LLM application work. |
| DVC, Prefect, Parquet | Data engineering for training pipelines. You ingest documents in the KB to MB range, not terabyte feature stores. |
| Feast, feature stores | Classical ML tooling with no use case in LLM application engineering. |
| Kubernetes | Managed hosts such as Render hide it completely. Learn it only if a job description requires it. |
| Backtracking, dynamic programming, graph algorithms | Not in LLM application interviews or codebases. Your 37-problem target stands. |
| Linked lists, bit manipulation, advanced sorting from scratch | Added in v2 for the same reason: Phase 2 covers the 7 categories that actually appear. |
| Diffusion models (Stable Diffusion) | A separate skill tree. Add it only if a job description requires image generation. |
| Voice AI: real-time STT and TTS | A niche with its own stack. Target it only for voice-specific roles. |
| Apache Spark and PySpark | Distributed computing for terabytes. You process documents, not data lakes. |
| MLflow | Built for classical ML training runs. Langfuse is purpose-built for LLM observability. |
| Weights and Biases sweeps | A training-experiment tracker with no use case here. Langfuse covers observability. |
| TensorFlow and Keras | Use NumPy plus Karpathy for neural-network intuition. TensorFlow adds about 2 weeks of overhead for no gain. |
| AWS ML Specialty and GCP ML certifications | 3 to 6 month preparation tracks for SageMaker and Vertex AI. The wrong signal at a large time cost. |
| LangChain LCEL as a destination | Linear chains break in production. LangGraph is the destination; LCEL is a stepping stone only. |
| Celery | Overengineered for LLM apps. Use asyncio.create\_task() or ARQ, a lightweight async Redis queue. |
| WebSockets as the primary transport | SSE (Phase 7) fits one-direction token streaming. WebSockets add bidirectional complexity. |
| Scrapy | Use requests (Phase 5) plus BeautifulSoup, which Phase 5.3 mentions but does not schedule, or crawl4ai. Scrapy adds heavy configuration for no benefit. |
| AutoML: AutoKeras, H2O, Ludwig | Automates classical model selection. No overlap with LLM application engineering. |

The time estimates in this table (about 2 weeks for TensorFlow, 3 to 6 months for the cloud certifications) are carried over from v1 and are not sourced. The reasons do not depend on them.

### Defer until a job asks

Not wrong, just not now. Rule of thumb: if three job postings you would really apply to name one of these, give it one focused weekend on its official quickstart, applied to the closest portfolio project. Until then it waits.

- Kubernetes, for platform or MLOps roles.
- Voice agents (real-time speech in and out), for voice-specific roles.
- Image generation and diffusion, for multimodal roles.
- PySpark, for large-scale data-pipeline roles.
- TensorFlow or Keras, only if a team's existing code needs it.
- GraphRAG and knowledge-graph tooling, once plain hybrid RAG is shipped and measured (Phase 6 gate) and a role asks for it.
- Cloud ML platforms such as SageMaker and Vertex AI, when an employer's stack requires them.

## Pre-mortem

**Likeliest failure.** An exam-week stall that lands on the heaviest stretch, Phases 6 and 7 (140 hours across plan weeks 14 to 24). Videos then replace building: the checklist looks green and the repo stays empty, which is tutorial hell. **Hidden dependency.** The whole plan runs on free tiers and on YouTube. Gemini model names and limits have already moved (Gemini CLI free access ended on 18 Jun 2026), Render free services sleep after 15 idle minutes, Qdrant Cloud free clusters are suspended after a week of inactivity and deleted after four, Colab and Kaggle GPU access is not guaranteed (the QLoRA run depends on one of them), Hugging Face Gradio and Docker Spaces need a paid plan, and YouTube or a docs site may be slow or blocked where you study (see If a site is blocked where you are). A lab that leans on one of them breaks without warning. The plan also assumes a laptop that stays cool: if the fans run flat out for long, stop the lab and move to a smaller model or a free cloud notebook, as set out in Your laptop and light-work mode. **Early-warning metrics.** (1) Fewer than 8 study hours a week for two weeks running. (2) More than 2 days in a row with no commit. (3) Any phase taking more than 1.5 times its planned weeks. If one trips: stop adding material, finish the current gate on the minimum routine, and move the date; do not skip the gate.

## Link audit

v1 gave 141 links. This section records how links were checked, what the audit found in v1, and what could not be checked, so you know how far to trust any single link. It is the evidence behind the check tags.

### How the checking was done

- **Tools.** Web search and page fetch only. The shell had no network, the fetch tool opens only addresses that appeared in a search result, and YouTube pages cannot be fetched at all.
- **Videos.** A video link carries no tag when its 11-character ID came back in a live search result under the exact title shown. Search results do not show channel names, so a channel comes from the title or the well-known series. Playlist and channel pages could not be opened. The ten playlist and channel-playlist links carry no tag, but that does not mean they were checked: all ten are listed under What could not be checked. The two channel links (NeetCode and Exponent) are tagged.
- **Pages.** A docs, pricing or course page carries no tag when I opened it, or when a live search returned its exact address under a matching title. Prices and limits are as read on 1 Nov 2026, except the rows listed under Sources re-checked on 10 Nov 2026, which also lists the later re-reads.
- **No result means unconfirmed, not dead.** Such a link is tagged `[v1, unchecked]` and kept only where v2 has no better replacement. It is never silently dropped and never silently trusted.
- **Not checked at all.** Anything behind a login, whether a video is still the best one, and whether a free tier has changed since 1 Nov 2026. Skim the first minute of a video before you commit hours to it.

### What the audit found in v1

| Finding | Detail | What v2 does |
| --- | --- | --- |
| Resource count overstated | The v1 header claimed 220+ resources. The file holds 141 links: 50 YouTube (38 single videos, 12 playlists or channels), 37 LeetCode and 54 other. | v2 counts its own links in the tally below and tags every one it could not check. |
| Videos that did not match | Of the 38 single-video links, 21 resolved to the title v1 gave and 17 did not. One of the 17 (ySus5ZS0b94) opens a different video, an OpenAI embeddings crash course that needs a paid API. For the other 16, no live search returned that ID under v1's title: unconfirmed or wrong. | None of the 17 appears in v2. Where a title-checked replacement existed it takes the slot; where none did, the phase says so (extended thinking, token cost and Railway deployment are examples). |
| Playlist addresses | The Corey Schafer OOP playlist address is mistyped (v1 ends SeNtc; the playlist found in search ends SeYtc), and the Corey Schafer Matplotlib playlist address is also wrong. The CampusX playlists and Karpathy's Zero to Hero playlist could not be checked. | Corrected addresses where I found them. v1's CampusX playlist links are replaced by the channel's playlists page, which could not be opened either. Anything else is tagged `[v1, unchecked]`. |
| Moved documentation | Seventeen links point at content that has moved: docs.anthropic.com (5), python.langchain.com and langchain-ai.github.io (5), the two Docling addresses, docs.confident-ai.com, Instructor on github.com/jxnl, the MCP introduction and quickstart pages, and Hugging Face NLP course chapter 4. Some old addresses still redirect, but a redirect can disappear without notice. | v2 links the current home: platform.claude.com, docs.langchain.com, docling-project, deepeval.com, python.useinstructor.com, the MCP site's current pages and the Hugging Face LLM course. |
| LeetCode problems | In the first audit only 9 of the 37 problem slugs came back in live search results. The other 28 were unconfirmed, which is not the same as wrong. | v1's addresses are kept. On 25 Nov 2026 all 37 came back in live searches under matching titles, so the list no longer carries the tag `[v1, unchecked]`. Open each one and check the title before you solve it. |

### Wrong or stale claims in v1

| v1 said | What the pages say now | Where v2 fixes it |
| --- | --- | --- |
| Railway is a free deployment platform | The free plan is 1 dollar of credit a month; the trial is a one-time 5 dollar grant | Render free web service in Phase 10; Railway sits in Not required |
| NeetCode's Algorithms and Data Structures for Beginners course is free | The course page is only partly free | Phase 2 uses the channel's free solution videos |
| Group Anagrams is O(nk) | With a sorted-string key it is O(n·k log k) | Phase 2 problem list |
| Task Scheduler is O(n log n) | With only 26 task types it tightens to O(n) | Phase 2 problem list |
| OWASP LLM Top 10, 2025 | The current edition is 2026 | Phase 7.4 table, with its source caveat |
| Extended thinking with `budget_tokens=8000` | Anthropic's docs deprecate `budget_tokens` | Phase 9 introduction |
| Gemini 2.5 Flash as the cheap model | Superseded; the free tier now lists Gemini 3.8 Flash, 3.6 Flash, 3.5 Flash-Lite and 3.1 Flash-Lite | Free LLM access ladder and the Phase 9 introduction |
| Gemini CLI as a free coding agent | Free access for personal accounts ended on 18 Jun 2026 | Not required table; Phase 3D does not rely on it |
| Hugging Face Docker Spaces as free hosting | Gradio and Docker Spaces need a paid plan; Static Spaces are free | Not required table and Phase 5.4 |
| Anthropic's token-counting API as a free tool | It belongs to the paid Claude API | Dropped; Phase 7.5 points to Karpathy's tokenizer lecture |

### What v2 contains

Counted by script on the finished doc, from the title down to this section: 301 links to 265 distinct addresses. Sources and this section re-list some of the same pages and are not counted again.

| Kind of link | Links | Check status |
| --- | --- | --- |
| Single YouTube videos | 64 | Every ID came back in a live search under the title shown. There are 63 distinct IDs; one video is used twice. |
| YouTube playlists and channel playlist pages | 10 | No tag, but none could be opened: 5 playlists and 5 channel playlist pages (CampusX four times, StatQuest once). v1's direct CampusX playlist links could not be checked, so the channel page is linked instead. |
| YouTube channels | 2 | NeetCode and Exponent, both tagged `[v1, unchecked]`. |
| YouTube search links for Phase 2 | 37 | Search addresses, not pinned videos. |
| LeetCode problems | 37 | All 37 came back in live searches on 25 Nov 2026. 26 pages also opened in my reader; the other 11 returned an error to it. |
| Other pages: docs, articles, courses, tools | 151 | 13 tagged `[v1, unchecked]` and 2 tagged `[price unconfirmed]`. The other 136 were opened, or came back in a live search under a matching title. |
| **Total** | **301** |  |

A tag is a label, not a verdict: a tagged link is probably fine, and an untagged one is only as current as 1 Nov 2026.

### What could not be checked

- Every YouTube playlist and channel page, and every channel name: the tools cannot open YouTube.
- 11 of the 37 LeetCode pages, which returned an error to my reader: Product of Array Except Self, Longest Consecutive Sequence, Container With Most Water, Trapping Rain Water, Best Time to Buy and Sell Stock, Permutation in String, Minimum Window Substring, Evaluate Reverse Polish Notation, Search in Rotated Sorted Array, Maximum Depth of Binary Tree and Kth Largest Element in an Array. Each address came back in a live search, but I could not look for a Premium marker on these pages.
- Phase 2's per-problem video links are YouTube search addresses, not fixed video IDs, because I could not confirm a solution-video ID for each problem. Open the result whose title matches the problem and skim its first minute.
- Anything behind a login, including whether your university's documents or email address are accepted for the GitHub Student Developer Pack (GitHub's docs list the requirements, but acceptance is known only after you apply).
- Whether a free tier, a price or a model name has changed after 1 Nov 2026. The quarter review in the weekly routine reminds you to re-check.
- Every minute figure in the Study plans is a budget I set, not a measurement. My tools cannot open YouTube, so no video length was checked; course lengths come from the course pages.
- Your exact V14 model, CPU, RAM and SSD (the doc plans for 8 GB and for 16 GB of RAM). Read the spec sheet of the exact model.
- Whether Docker Desktop's WSL2 backend obeys the .wslconfig limits: Docker's best-practices page tells you to set them there but does not promise it, and forum users report memory going past the limit.
- FAU's tuition page and its exemption page show no date, and the exemption page gives an application window only for summer semester 2027, so the rules and the window for a winter 2028/29 start are not known yet. DAAD and other scholarship options were not checked.
- OWASP's 2026 PDF was not opened. I read the detail pages for all ten risks on 26 Nov 2026; the one-line meanings and the advice in the Phase 7 table are my own summaries, checked against their definitions and the mitigation headings I could read, not OWASP's wording.
- ETS lists the GRE Mathematics Subject Test (the test FAU's page asks for) as offered, but ETS's pages show no date and list windows only up to April 2027, so check the ETS site again before you book a test for your 2028 application.
- Whether the sites you need open from where you study (YouTube, GitHub, Docker Hub, Hugging Face, PyPI, the Gemini API, Colab and Kaggle). The doc cannot know, so week 1 includes a reachability check (see If a site is blocked where you are).
- The Anthropic Academy price for the MCP, Agent Skills and subagent courses: the catalogue and the MCP course page (read on 23 Nov 2026) show none. The Academy's home page (26 Nov 2026) is headed Free courses on Claude and AI, from Anthropic, but its three course cards are other courses and show no price, and third-party guides say free. DeepLearning.AI's pages disagree with each other on course lengths and say course access is free for a limited time during its platform beta, so check the plan when you start each course.
- Whether Colab and Kaggle open from where you study and give you a GPU: week 1 includes the check. Kaggle's own documentation pages returned no text to my reader, so its figures come from one Kaggle staff post and a secondary source, and the phone-verification rule comes from two course pages.
- Whether Alibaba Cloud's real-name verification, to which its trial page ties the one-claim rule, accepts a foreign passport. I read only that trial page.

## Sources

The pages the volatile facts in this doc rest on, grouped by how fast they go stale. Prices, limits and model names were read on 1 Nov 2026; read the page again on the day you start the phase that depends on it. Nothing was confirmed with a vendor, and where a page did not say (Groq free-plan limits, whether Redis Cloud free includes vector search) the doc says so.

### Prices, limits and access (change without notice)

| Fact in this doc | Page |
| --- | --- |
| Gemini API free-tier models; no current Pro model | [Gemini pricing](https://ai.google.dev/pricing) |
| Gemini CLI free access ended on 18 Jun 2026 | [Gemini CLI notice](https://geminicli.com/docs/resources/quota-and-pricing/) |
| OpenRouter free-model limits | [OpenRouter limits](https://openrouter.ai/docs/api-reference/limits) |
| Groq rate limits | [Groq limits](https://console.groq.com/docs/rate-limits.md) |
| GitHub Copilot Free and Student plans | [Copilot plans](https://docs.github.com/en/copilot/get-started/plans) |
| Render free web service and Postgres | [Render free](https://render.com/docs/free) |
| Railway credit and trial | [Railway plans](https://docs.railway.com/pricing/plans) |
| Qdrant Cloud free tier | [Qdrant plans](https://qdrant.tech/pricing/comparison/) |
| Redis Cloud free plan | [Redis Cloud plans](https://redis.io/docs/latest/operate/rc/subscriptions/view-essentials-subscription/essentials-plan-details/) |
| Langfuse Hobby plan | [Langfuse pricing](https://langfuse.com/pricing.md) |
| LiteLLM spend tracking; Enterprise-only report and tags | [LiteLLM cost tracking](https://docs.litellm.ai/docs/proxy/cost_tracking.md) |
| Hugging Face Spaces: Static free, Gradio and Docker paid | [Spaces overview](https://huggingface.co/docs/hub/spaces-overview) |
| Docker Personal terms | [Docker Personal](https://www.docker.com/products/personal/) |
| Cloudflare Workers free plan | [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/index.md) |
| Vercel Hobby limits; the personal or non-commercial rule is in Vercel's terms, section 4 | [Vercel Hobby](https://vercel.com/docs/plans/hobby) |

### Technical facts

| Fact in this doc | Page |
| --- | --- |
| Unsloth minimum VRAM for 4-bit QLoRA | [Unsloth requirements](https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements.md) |
| FastAPI built-in Server-Sent Events (0.135 and later) | [FastAPI SSE](https://fastapi.tiangolo.com/tutorial/server-sent-events/) |
| MCP specification 2026-07-28 is stateless | [MCP architecture](https://modelcontextprotocol.io/specification/latest/architecture) |
| `budget_tokens` deprecated; adaptive thinking | [Extended thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking), [adaptive thinking](https://platform.claude.com/docs/en/build-with-claude/adaptive-thinking) |
| OWASP LLM Top 10, 2026 edition (ten names confirmed on OWASP's list page on 24 Nov 2026) | [OWASP page](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/), [Invicti summary](https://www.invicti.com/blog/web-security/owasp-llm-top-10-2026-whats-new) |

### Light-work and cloud GPU facts

| Fact in this doc | Page |
| --- | --- |
| Kaggle floating GPU quota: may exceed 30 hours depending on demand | [Kaggle post on the floating GPU quota](https://www.kaggle.com/product-feedback/173129) |
| `.wslconfig` settings and defaults | [Microsoft: WSL config](https://learn.microsoft.com/en-us/windows/wsl/wsl-config) |
| Ollama keep-alive and loaded-model defaults | [Ollama FAQ](https://github.com/ollama/ollama/blob/main/docs/faq.mdx) |
| Unsloth free notebooks and quick-run settings | [Unsloth fine-tuning guide](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide) |
| Colab free GPU limits | [Colab FAQ](https://research.google.com/colaboratory/intl/en-GB/faq.html) |
| Kaggle free GPU hours (a secondary source, dated 21 Sep 2026) | [gpuperhour.com](https://gpuperhour.com/blog/free-cloud-gpus-and-credits) |
| Components a self-hosted Langfuse runs | [Langfuse self-hosting](https://langfuse.com/docs/self-hosting) |

### FAU MSc in AI (rules change; confirm on FAU's own pages)

| Fact in this doc | Page |
| --- | --- |
| Programme overview and the semester contribution (FAU's tuition page confirms 82 euros: see the 22 Nov re-read below); deadlines, fees and tuition come from FAU's application page (see Sources re-checked on 10 Nov 2026) | [DAAD programme page](https://www2.daad.de/deutschland/studienangebote/international-programmes/en/detail/7657) |
| English requirement (the page gives no scores; FAU's orientation guide lists them: see the 18 Nov re-read below) | [FAU language proficiency](https://www.ai.study.fau.eu/prospective-students/living-studying-in-germany/language-proficiency) |
| ECTS requirements | [FAU study regulations, PDF dated 28 March 2024](https://doc.zuv.fau.de//L1/PO/Tech/Artificial_Intelligence_Master/englisch/MSc_Artificial_Intelligence_FPOMScAI_20240328_en.pdf) |

### Sources re-checked on 10 Nov 2026

These pages were opened again in the final review. The Result column says what that check changed.

| Claim checked | Result | Page |
| --- | --- | --- |
| Docker Hub pull limit for a signed-in free account | Corrected: 200 pulls per 6 hours, not per day; 100 per 6 hours when anonymous | [Docker Hub pull limits](https://docs.docker.com/docker-hub/usage/pulls/) |
| Hugging Face Spaces: Gradio and Docker need a paid plan | Confirmed. Added the one exception: up to 2 Gradio Spaces on ZeroGPU for a free personal account | [Spaces overview](https://huggingface.co/docs/hub/spaces-overview) |
| Groq free-plan limits | Confirmed on 10 Nov: the page lists only the Developer plan base limits (the 25 Nov re-read found a Free Plan Limits header on the web version) | [Groq limits](https://console.groq.com/docs/rate-limits.md) |
| OWASP 2026 risk names | The ten names match two more secondary summaries; OWASP's resource page still does not print them (its list page does; see the 24 Nov re-read) | [Superblocks](https://www.superblocks.com/blog/owasp-llm-top-10), [HackerDNA](https://hackerdna.com/blog/owasp-llm-top-10) |
| FAU MSc AI: English proof, GRE, test, window, fees, applying early | Corrected: tuition of 4,000 euros a semester for non-EU students from summer 2027; the GRE rule is by nationality and includes the Mathematics Subject Test; a university confirmation can stand in for a missing certificate at application | [FAU MSc AI application page](https://www.ai.study.fau.eu/prospective-students/application-master/) |

Also re-read on 10 Nov 2026: [OpenRouter limits](https://openrouter.ai/docs/limits) (confirmed: 20 requests a minute; 50 a day, or 1,000 a day from 10 credits bought) and [Copilot plans](https://docs.github.com/en/copilot/concepts/billing/individual-plans) (confirmed: Free is up to 2,000 completions a month; students get chat and agent use through auto model selection). Gemini: Google's pricing page came back as an older snapshot on this check, so the model list and limits rest on two secondary articles dated October 2026 ([scriptbyai](https://www.scriptbyai.com/gemini-api-free-tier-limits/), [morphllm](https://www.morphllm.com/gemini-api-pricing)) and a user report on [Google's developer forum](https://discuss.ai.google.dev/t/gemini-3-8-flash-free-tier-20-rpd-is-too-limited-for-practical-evaluation/180609). Both articles name the same four newest free models as the 1 Nov reading of the pricing page, but they differ on Gemini 2.5 Pro (one calls it free, the other says only developers who already used it can call it). Confirm in AI Studio before you build on any of it.

Also re-read on 10 Nov 2026 and confirmed: [Render free](https://render.com/docs/free) (750 instance hours a month, 15-minute spin-down, about 1 minute to wake, free Postgres expires after 30 days), [Redis Cloud plans](https://redis.io/docs/latest/operate/rc/subscriptions/view-essentials-subscription/essentials-plan-details/) (30 MB, 30 connections, 100 ops a second, 5 GB a month; the page does not mention vector search), [Langfuse pricing](https://langfuse.com/pricing.md) (Hobby: 50k units a month, 30 days of data, 2 users) and [Cloudflare Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/) (100,000 requests a day; static asset requests are free and unlimited). Corrected from [Qdrant's cluster documentation](https://qdrant.tech/documentation/cloud/create-cluster/index.md): a free cluster has 1 GB RAM, 0.5 vCPU and 4 GB disk, no high availability or backups, and is suspended after 1 week and deleted after 4 weeks of inactivity.

Also re-read on 15 Nov 2026 and confirmed: [Unsloth requirements](https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements.md) (4-bit minimum VRAM from 3B at 3.5 GB to 14B at 8.5 GB; Windows 10 and 11 supported; Unsloth Studio works without WSL), [FastAPI Server-Sent Events](https://fastapi.tiangolo.com/tutorial/server-sent-events/) (added in 0.135.0; works with any HTTP method, so POST is fine), [LiteLLM cost tracking](https://docs.litellm.ai/docs/proxy/cost_tracking.md) (a database is required; request-level tags and spend reports are marked Enterprise), [Railway plans](https://docs.railway.com/pricing/plans) (Free: 1 dollar of credit a month; trial: a one-time 5 dollar grant; Hobby: 5 dollars a month), the [MCP 2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md) (stateless protocol; Roots, Sampling and Logging deprecated), [Anthropic extended thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) (`budget_tokens` deprecated; Claude 4.7 and later return a 400 error) and [Vercel's terms](https://vercel.com/terms) (section 4 limits the Hobby plan to personal or non-commercial use; the Hobby plan page lists only usage limits). Re-read on 17 Nov 2026: [Render free](https://render.com/docs/free) (free web services count against a monthly outbound-bandwidth allowance; neither this page nor Render's outbound-bandwidth page (read on 18 Nov, see below) gives a figure for the free plan, and with no payment method on file Render suspends all free services for the rest of the month once it is used up; free Postgres expires 30 days after creation, with a 14-day grace period) and the [qdrant-client README](https://github.com/qdrant/qdrant-client) (local mode runs without a server, `QdrantClient(path='path/to/db')`, and is described as useful for development, prototyping and testing). [Ollama on Windows](https://docs.ollama.com/windows) was opened on 23 Nov 2026 (see the 23 Nov re-read below). Not re-read: OWASP's own page.

Re-read on 18 Nov 2026: FAU's [application page](https://www.ai.study.fau.eu/prospective-students/application-master/) (TOEFL at least 80/120; Duolingo certificates rejected; a university confirmation that the whole degree was taught in English is enough; the GRE rule applies to non-EU applicants and is tied to nationality under the Lisbon Convention), the [language page](https://www.ai.study.fau.eu/prospective-students/living-studying-in-germany/language-proficiency) (asks for B2 and gives no scores; it points to the orientation guide), FAU's [orientation guide](https://www.fau.eu/study/degree-programmes/international-degree-programmes/orientation-guide/) (B2 equivalents: TOEFL iBT 80, IELTS 5.5, Cambridge FCE or BEC Vantage, telc English B2; TOEFL and IELTS scores valid for two years; no note on 2026 tests), [ETS score reporting](https://www.ets.org/toefl/test-takers/ibt/scores/understand-scores.html) (1 to 6 scale since 21 Jan 2026, with a comparable 0 to 120 score for a two-year transition) and Render's [outbound bandwidth page](https://render.com/docs/outbound-bandwidth) (lists only paid plans).

Re-read on 19 Nov 2026: Google's [Colab FAQ](https://research.google.com/colaboratory/faq.html) (free-tier GPUs are heavily restricted and not guaranteed; notebooks run at most 12 hours and time out when idle; virtual machines are temporary; the page names no GPU), Kaggle's [post on a floating GPU quota](https://www.kaggle.com/product-feedback/173129) (depending on demand it may give more than 30 hours; the text I could read cuts off there), the [Unsloth fine-tuning guide](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide) (free Colab and Kaggle notebooks; the quick-run settings and the 1 to 3 epochs advice) and [gpuperhour.com](https://gpuperhour.com/blog/free-cloud-gpus-and-credits) (Kaggle: T4 and P100-class GPUs, 12-hour sessions, a weekly quota shown in account settings and commonly reported near 30 hours, a figure that is not from Kaggle). Kaggle's own documentation pages and forum threads returned no body text to my reader, so Kaggle figures other than the post above come from gpuperhour.com.

Re-read on 21 Nov 2026: Google's [Colab FAQ](https://research.google.com/colaboratory/faq.html) again (the same points as on 19 Nov; it also says Colab notebooks are stored in Google Drive or can be loaded from GitHub), [fast.ai's Kaggle page](https://course.fast.ai/Resources/kaggle.html) (it says your account must be phone verified to use a GPU on Kaggle) and [Neuromatch's Kaggle tutorial](https://precourse.neuromatch.io/tutorials/TechnicalHelp/Tutorial_kaggle.html) (it says first-time users must verify their phone number to get a GPU); both are course pages, not Kaggle's, and the text I read shows no date. [Imperial College's guidance for those working from China](https://www.imperial.ac.uk/admin-services/ict/self-service/connect-communicate/remote-access/censorship/guidance-for-those-working-from-china/) lists Google services such as Gmail, Maps and Docs, and YouTube, as blocked; the text I read shows no date and says nothing about Colab or Kaggle. Alibaba Cloud's [PAI free trial guide](https://help.aliyun.com/zh/pai/product-overview/free-trial-guide), a Chinese-language page last modified on 19 Oct 2026, and [its getting-started copy](https://help.aliyun.com/zh/pai/getting-started/free-trial-guide) gave the same figures: the trial is for new users who have never created a DSW, DLC or EAS instance, with one claim per real-name-verified user; it grants 750 compute-hours over 3 months (250 a month); an A10 instance (24 GB) uses 6.991 per hour, which is about 107 hours of A10 time, and a V100 instance uses 14.553 per hour; an instance still running when the trial ends switches to pay-as-you-go billing.

Re-read on 22 Nov 2026: FAU's [tuition page for non-EU students](https://www.fau.eu/studying/international-students/application-and-enrollment-for-international-applicants/tuition-fees-for-students-from-non-eu-states/) (4,000 euros a semester for the MSc Artificial Intelligence, halved for part-time study, for non-EU students who enrol for the first time from summer semester 2027; exemptions listed, including holders of DAAD and other German federal or EU scholarships, subject to Senate approval; paid through ePayBayern, due at enrolment and at the latest ten working days after the payment notice; a semester contribution of 82 euros is payable regardless; the page shows no date), FAU's [exemption and waiver page](https://www.fau.eu/studying/international-students/application-and-enrollment-for-international-applicants/tuition-fees-for-students-from-non-eu-states/exemption-from-or-waiver-of-tuition-fees/) (a hardship waiver applied for in the campo portal, with a window of 2 Nov 2026 to 15 Jan 2027 for summer semester 2027 and none shown for a winter start; a gifted-and-talented waiver with details to follow; further exemptions; contact tuition-fees@fau.de; the page shows no date), FAU's [news item on the new fees](https://www.fau.eu/2026/07/news/study/einfuehrung-von-studiengebuehren-fuer-zukuenftige-internationale-studierende-aus-nicht-eu-staaten/) (published 7 Jul 2026 and updated 14 Jul 2026; confirms the summer semester 2027 start for newly enrolled students from non-EU and non-EEA states and gives no amount), ETS's [Subject Tests page](https://www.ets.org/gre/score-users/about/subject-tests) (Mathematics, Physics and Psychology offered; computer-delivered; windows each September, October and April, listed as 14 to 27 Sep 2026, 19 Oct to 1 Nov 2026 and 19 Apr to 2 May 2027; no date on the page) and its [test-taker schedule page](https://www.ets.org/content/ets-org/ca/en/gre/test-takers/subject-tests/schedule.html) (opened under ETS's Canada path: test centres worldwide, and at home on select dates; availability may vary by test format and location; no date apart from the 2026 copyright line).

Re-read on 23 Nov 2026: DeepLearning.AI's course pages, each showing its own total and update date: [MCP](https://deeplearning.ai/short-courses/mcp-build-rich-context-ai-apps-with-anthropic) (1 h 58 min, updated 13 Aug 2026), [ChatGPT Prompt Engineering for Developers](https://www.deeplearning.ai/courses/chatgpt-prompt-eng) (1 h 40 min, 12 Oct 2026), [Vector Databases](https://www.deeplearning.ai/short-courses/vector-databases-embeddings-applications) (1 h 5 min, 12 Oct 2026), [Retrieval Optimization](https://deeplearning.ai/short-courses/retrieval-optimization-from-tokenization-to-vector-quantization) (1 h 43 min, 17 Jul 2026), [Evaluating AI Agents](https://deeplearning.ai/short-courses/evaluating-ai-agents) (2 h 41 min, 4 Nov 2026), [AI Agents in LangGraph](https://deeplearning.ai/short-courses/ai-agents-in-langgraph) (1 h 47 min, 4 Nov 2026) and [A2A](https://www.deeplearning.ai/short-courses/a2a-the-agent2agent-protocol) (1 h 27 min, 22 Apr 2026). Their lesson lists add up to 93, 86, 54, 92, 128, 89 and 69 minutes of video, plus a graded quiz of 10 minutes and, in most, a short reading. Six of the seven pages say course access is free for a limited time during the DeepLearning.AI learning platform beta; the A2A page does not, and says quizzes and projects come with Pro. The [MCP course on the learning platform](https://learn.deeplearning.ai/courses/mcp-build-rich-context-ai-apps-with-anthropic) lists an audit option and does not say what audit includes; its pricing panel offers a 7-day Pro trial ("Starting at $1 USD/mo after a free trial") and names graded notebooks and quizzes as Pro features; it shows no total length, and its lesson times add up to 113 minutes. DeepLearning.AI's [homepage](https://www.deeplearning.ai/alpha/short-courses/mcp-build-rich-context-ai-apps-with-anthropic) (that address returned the homepage) lists Watch every course video under its Free plan and hands-on coding labs, practice quizzes and certificates under Pro. LangChain Academy's [Introduction to LangGraph](https://academy.langchain.com/courses/intro-to-langgraph) says Free, 6 hours of video content and 55 lessons, in a Welcome section and Modules 1 to 6 (no date on the page); its [catalogue](https://academy.langchain.com/collections) shows no prices. Anthropic's [Academy catalogue](https://anthropic.skilljar.com/) and [MCP course page](https://anthropic.skilljar.com/introduction-to-model-context-protocol) show no price. Qdrant's [cluster documentation](https://qdrant.tech/documentation/cloud/create-cluster) (free tier of 1 GB RAM, 0.5 vCPU and 4 GB disk, about 1 million vectors of 768 dimensions; suspended after 1 week and deleted after 4 weeks of inactivity; no date on the page). The Gemini API [rate-limits page](https://ai.google.dev/gemini-api/docs/rate-limits.md.txt) gives no per-model numbers and points to AI Studio (no date on the page); Google's pricing page was refused to my reader by robots.txt, so the free-tier model list still rests on the 10 Nov sources. Ollama's [Windows page](https://docs.ollama.com/windows) (Windows 10 22H2 or newer; NVIDIA driver 551.61 or newer; no Administrator rights; API at localhost:11434; models in the .ollama folder of your home directory; no date on the page).

Re-read on 24 Nov 2026: Google's [Gemini pricing page](https://ai.google.dev/gemini-api/docs/pricing) opened at its plain address (robots.txt refused the ?authuser=1 address), but the copy my reader got says Last updated 2026-06-02, so it predates the newest models. Among others it lists 3.5 Flash, 3.1 Flash-Lite and 2.5 Pro as free of charge and 3.1 Pro Preview as not available on the free tier, says Google AI Studio usage is free of charge in all available regions, and says rate limits are subject to change. Google's [release notes](https://ai.google.dev/gemini-api/docs/changelog?hl=en) (newest entry 30 Oct 2026) date the launches: 3.1 Flash-Lite generally available on 7 May 2026, 3.6 Flash and 3.5 Flash-Lite on 21 Jul, 3.8 Flash on 2 Sep and Gemini 4 Argon on 13 Oct. Their entry of 18 Sep 2026, Gemini 2.5 models access update, says Google is limiting access to the 2.5 models to users who have actively used them in the past, that the models are not deprecated, and that new projects should use 3.5 Flash-Lite or 3.8 Flash. [What's new in Gemini 3.8 Flash](https://ai.google.dev/gemini-api/docs/whats-new-gemini-3.8) (last updated 13 Oct 2026; paid price $0.75 and $3.75 per million input and output tokens through 31 Dec 2026, then $1.50 and $7.50), [What's new in Gemini 3.6 Flash and 3.5 Flash-Lite](https://ai.google.dev/gemini-api/docs/whats-new-gemini-3.6) (13 Oct 2026), the [3.8 Flash model page](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) (30 Oct 2026) and the [latest-model page](https://ai.google.dev/gemini-api/docs/latest-model?hl=en) (27 Oct 2026) do not say which models are free, except that the last says Gemini 4 Argon is not available on the Free tier. So no Google page I could read states the current free-tier list: it rests on the 1 Nov reading, the 10 Nov secondary articles and user posts such as the [forum post of 3 Sep 2026](https://discuss.ai.google.dev/t/gemini-3-8-flash-free-tier-20-rpd-is-too-limited-for-practical-evaluation/180609), which reports 20 requests a day for 3.8 Flash on the free tier and 500 for Flash-Lite (its only reply, of 16 Oct, comes from another user).

Also read on 24 Nov 2026: OWASP's [list page for the 2026 edition](https://genai.owasp.org/top-10-for-llm-applications-2026/) (page metadata 3 Nov 2026) prints the ten names and IDs, which match the Phase 7 table, and links a detail page for each risk; its Download buttons point to the [2025 edition's page](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/), while the [2026 resource page](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) (3 Aug 2026) carries a download I did not open and prints no names. The [LLM08 page](https://genai.owasp.org/llm2026/llm082026-hidden-context-exposure/) (modified 27 Oct 2026) describes hidden control context being exposed, inferred or reconstructed, uses the phrase system prompt leakage once (in Common Example 3, on reverse engineering refusal rules) and does not say it replaces or renames any earlier entry; [Invicti's article](https://www.invicti.com/blog/web-security/owasp-llm-top-10-2026-whats-new) (5 Aug 2026, now titled OWASP LLM Top 10 2026: 7,714 incidents analyzed) says LLM07:2025 System Prompt Leakage became LLM08:2026 Hidden Context Exposure. GitHub's [apply-as-a-student docs](https://docs.github.com/en/education/explore-the-benefits-of-teaching-and-learning-with-github-education/use-github-for-your-schoolwork/apply-for-a-student-developer-pack) (no date; copyright 2026) list the requirements: age 13 or older, enrolment in a degree- or diploma-granting programme, a personal GitHub account and proof of current student status (a photo of a school ID showing current enrolment, a class schedule, a transcript or an enrolment verification letter). The [Pack join page](https://education.github.com/pack/join) says the Pack is for students aged 13 or older and that status must be verified. Neither page has country notes.

Re-read on 25 Nov 2026: Docker's [pull-limits page](https://docs.docker.com/docker-hub/usage/pulls/) (published and updated 17 Nov 2026) lists 200 pulls per 6 hours for a Personal account and 100 per 6 hours when unauthenticated, counted per IPv4 address or IPv6 /64 subnet, all subject to fair use. The [Docker Personal page](https://www.docker.com/products/personal/) (metadata 18 Nov 2026) says up to 200 image pulls per day, which disagrees with the docs page, so this doc follows the docs page; its footnote gives the thresholds of fewer than 250 employees and less than 10 million dollars of revenue. Vercel's [terms](https://vercel.com/legal/terms) (last updated 19 Oct 2026) say in section 4 that you shall only use the Services under a Hobby plan for your personal or non-commercial use. OpenRouter's [limits page](https://openrouter.ai/docs/api_reference/limits) gives 20 requests a minute for free variants, and 50 a day, or 1,000 a day once you have bought at least 10 credits (the page prints a placeholder where the threshold should be; the [FAQ](https://openrouter.ai/docs/faq) says 10 credits). Groq's [rate-limits page](https://console.groq.com/docs/rate-limits) (no date) has a table whose header reads Free Plan Limits and Developer Plan Limits, while its note and the [markdown version of the page](https://console.groq.com/docs/rate-limits.md) call the limits the Developer plan's base limits; for gpt-oss-120b both show 30 requests a minute, 1,000 a day, 8,000 tokens a minute and 200,000 tokens a day, and both say your exact limits are on the limits page in your account settings. GitHub's [Copilot plans page](https://docs.github.com/en/copilot/get-started/plans) says Copilot Free is limited to 2,000 completions a month, that Free and Student reach models through auto model selection only, that Student is for verified students and excludes third-party agents, and that Free and Student carry an allowance of GitHub AI Credits with no amount given; its [individual billing page](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing) says Copilot Student includes unlimited code completions. For Gemini CLI, Google's [Developers Blog post](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/) (19 May 2026) says that on 18 June 2026 Gemini CLI stops serving Google AI Pro and Ultra and free use through Gemini Code Assist for individuals, and that paid API keys keep working. The repository's [18 June notice](https://github.com/google-gemini/gemini-cli/discussions/28017) says it stopped serving Google AI Pro, Google AI Ultra and free-tier individual accounts that day. Neither says whether Antigravity CLI has a free tier or addresses free API keys. The [Gemini CLI notice page](https://geminicli.com/docs/resources/quota-and-pricing/) (last updated 18 Jun 2026) carries the same banner, but its body still lists the old free limits (1,000 requests a day with a Google login, 250 with an API key), so it contradicts itself.

Also checked on 25 and 26 Nov 2026: LeetCode. Each of the 37 problem titles was searched on leetcode.com, and the address in this doc came back under that title every time. 26 of the 37 pages opened in my reader and showed the matching problem, with no Premium marker or sign-in prompt in the text the reader returned. The other 11 returned an error to the reader; they are named under What could not be checked.

Also read on 26 Nov 2026: OWASP's detail pages for [LLM01](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), [LLM02](https://genai.owasp.org/llm2026/llm022026-sensitive-information-disclosure/), [LLM03](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), [LLM04](https://genai.owasp.org/llm2026/llm042026-supply-chain/), [LLM05](https://genai.owasp.org/llm2026/llm052026-data-and-model-poisoning/), [LLM06](https://genai.owasp.org/llm2026/llm062026-unbounded-consumption/), [LLM07](https://genai.owasp.org/llm2026/llm072026-misinformation/), [LLM09](https://genai.owasp.org/llm2026/llm092026-vector-and-embedding-weaknesses/) and [LLM10](https://genai.owasp.org/llm2026/llm102026-improper-output-handling/), each showing a modified date of 27 Oct 2026. Each opens with a definition and a prevention and mitigation list. LLM02's page says the answer text is only one of several channels for disclosure; the others include tool-call arguments, reasoning traces, logs, embeddings and inference metadata. LLM03's list starts with minimizing tools, functionality and permissions and requiring user approval, and LLM06's includes rate limiting with input size validation and hard spending caps. LLM07 defines misinformation as incorrect, incomplete, unsupported or misleading output that appears credible enough to influence a human decision, an automated workflow or an agent action. LLM04, LLM05 and LLM10 print their strategies as numbered items without headings, so I could not list those headings. The LLM08 page was read again (still modified 27 Oct 2026). The list page printed the same ten names and IDs again on 26 Nov.

Also read on 26 Nov 2026: the [Anthropic Academy home page](https://academy.claude.com/?lang=us), headed Free courses on Claude and AI, from Anthropic (its page description says Free AI education from Anthropic). Its Develop AI Fluency section shows three course cards with no price: AI Fluency: Framework and foundations (14 lessons, 4 hours), AI capabilities and limitations (13 lessons, 3.5 hours) and Building effective human-agent teams (5 lessons, 45 minutes, marked beta). Apart from that heading the page says nothing about price, certificates or sign-in, and none of the three courses is the MCP, Agent Skills or subagent course. Google's [Gemini pricing page](https://ai.google.dev/gemini-api/docs/pricing) again returned the copy marked Last updated 2026-06-02, and the [Gemini 3.8 Flash page](https://ai.google.dev/gemini-api/docs/whats-new-gemini-3.8) (last updated 13 Oct 2026) again gave its introductory price and said nothing about a free tier. Redis's [free database page](https://redis.io/docs/latest/operate/rc/databases/create-database/create-free-database/) (modified 1 Oct 2026) says you get 30 MB and can have one free database per account; it does not mention vector search, the Query Engine or modules.

Also read on 27 Nov 2026: Cloudflare's [Pages overview](https://developers.cloudflare.com/pages/index.md) (modified 25 Aug 2026), which says Workers supports most Pages use cases and offers a broader feature set, and says to start new projects with Workers; the [Pages limits page](https://developers.cloudflare.com/pages/platform/limits) (updated 19 Nov 2026), which lists 500 builds a month, 20,000 files per site, 25 MiB per file, 100 custom domains per project and 100 projects on the free plan; the [Astro guide for Workers](https://developers.cloudflare.com/workers/framework-guides/web-apps/astro) (5 Nov 2026), which says a static Astro site needs no adapter; the [guide to migrating from Pages](https://developers.cloudflare.com/workers/static-assets/migrate-from-pages/) (12 Nov 2026), which says static asset requests are free on both platforms, points to Workers Builds for deploying from a repository and says Workers does not support a domain whose nameservers are not managed by Cloudflare; the [static assets billing page](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations) (12 Nov 2026), which says requests to static assets are free and unlimited; and the [Workers limits page](https://developers.cloudflare.com/workers/platform/limits) (25 Nov 2026), which lists 20,000 files per Worker version and 25 MiB per file on the free plan and a daily limit of 100,000 requests. None of these pages was read for HTTPS.

Also read on 27 Nov 2026: Docker's [WSL 2 best practices](https://docs.docker.com/desktop/features/wsl/best-practices/) (updated 26 Mar 2026), which says to limit memory, CPU and swap through the WSL configuration and does not say in so many words that Docker Desktop obeys it, and a [Docker forum thread](https://forums.docker.com/t/docker-desktop-eats-ram-past-wsl-limit-set-in-wslconfig-file/128150) (posts from 2022 to Jan 2026) in which users report memory above their .wslconfig limit and one suggested fix, Unix line endings in the file, that the thread does not confirm for everyone. For the embedding row: Ollama's [embeddinggemma](https://ollama.com/library/embeddinggemma) page (300M parameters, 2K context, 622 MB) and [qwen3-embedding](https://ollama.com/library/qwen3-embedding) page (0.6B 639 MB, 4B 2.5 GB, 8B 4.7 GB; up to 4096 dimensions for the 8B), the first-version [EmbeddingGemma model card](https://ai.google.dev/gemma/docs/embeddinggemma/model_card?hl=en) (300M parameters; 768 dimensions with 512, 256 and 128 options; 2K context; no license named), Google's [EmbeddingGemma overview](https://ai.google.dev/gemma/docs/embeddinggemma?hl=en) (updated 6 Oct 2026), which describes EmbeddingGemma 2 (740M parameters, 768 dimensions, up to 8,192 tokens, Apache 2.0) and calls version 1 a 308M model, the [Qwen3-Embedding-0.6B model card](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) (Apache 2.0, 32k context, up to 1,024 dimensions) and Ollama's [mxbai-embed-large page](https://registry.ollama.ai/library/mxbai-embed-large) (335M parameters; no size, dimension or memory figures). For the coding tools: Cursor's [pricing help page](https://cursor.com/help/account-and-billing/pricing), which says its free plan has core features with limited usage, and Windsurf's [quota page](https://docs.devin.ai/desktop/accounts/quota.md), which says the free plan has a daily and weekly allowance; neither gives numbers. The [MCP Python SDK documentation](https://py.sdk.modelcontextprotocol.io/) says it documents v2, the current stable release line, gives `uv add "mcp[cli]"` and `pip install "mcp[cli]"`, and imports MCPServer from mcp.server in its quickstart; it names no version number or specification revision.

Also read on 28 Nov 2026, for the hardware rewrite: Lenovo's spec sheets for the [V14 G4 (Intel, IRU)](https://psref.lenovo.com/syspool/Sys/PDF/Lenovo/Lenovo_V14_G4_IRU/Lenovo_V14_G4_IRU_Spec.html) (last modified 20 Mar 2023: Core i3-1315U, i5-1335U and i7-1355U; Intel UHD or Iris Xe integrated graphics with shared memory, Iris Xe needing dual-channel memory; 8 GB soldered plus an 8 GB module, or 16 GB soldered with an empty slot; M.2 SSD up to 512 GB) and the [V14 G4 (AMD, AMN)](https://psrefstuff.lenovo.com/syspool/Sys/PDF/Lenovo/Lenovo_V14_G4_AMN/Lenovo_V14_G4_AMN_Spec.html) (last modified 9 Feb 2023: Athlon Silver 7120U, Athlon Gold 7220U, Ryzen 3 7320U and Ryzen 5 7520U; Radeon 610M integrated graphics; 8 GB or 16 GB LPDDR5 soldered and not upgradable; M.2 SSD up to 512 GB). Ollama's library pages for [qwen3:1.7b](https://ollama.com/library/qwen3:1.7b) (1.4 GB), [qwen3:4b](https://ollama.com/library/qwen3:4b) (2.5 GB) and [llama3.2:3b](https://ollama.com/library/llama3.2:3b) (2.0 GB), which give download sizes and no RAM guidance, and Ollama's [Linux page](https://docs.ollama.com/linux) (no date shown; it gives the install command, `ollama serve` and the systemd steps, and does not mention WSL). The [vLLM quickstart](https://docs.vllm.ai/en/latest/getting_started/quickstart/) (footer date 19 Nov 2026): Linux, Python 3.11 to 3.14, no minimum GPU or memory figure and no CPU-only steps. Microsoft's [WSL file-system page](https://learn.microsoft.com/en-us/windows/wsl/filesystems), which says that for the fastest performance in a Linux command line you should store your files in the WSL file system.

> **Stop planning. Start executing.** Take the Phase 1 and Phase 3 gates. Phase 1 → `uv init` → AsyncIO lab → git commit → git push; if both gates pass, open Phase 3C instead. A focused plan executed completely beats an infinite plan started repeatedly.

Muhammad Abdurrehman Azam · 2025–2028 · LLM Application Engineer
