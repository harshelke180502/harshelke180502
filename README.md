<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1a1b27,100:7aa2f7&height=170&section=header&text=Harsh%20Shelke&fontColor=c0caf5&fontSize=46&fontAlignY=34&desc=ML%20Research%20Engineer%20%40%20Gmango%20AI%20Health&descSize=18&descAlignY=56" width="100%" alt="Harsh Shelke banner" />

<div align="center">
  <img src="assets/profile.png" width="140" alt="Harsh Shelke" />

<a href="https://github.com/harshelke180502">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=19&pause=1200&color=7AA2F7&center=true&vCenter=true&width=640&lines=Owner+%26+lead%2C+Gmango+AI+eval+system;Realtime+speech-to-speech+AI+in+production;LLM+evaluation%3A+gold+cases%2C+LLM-as-judge%2C+memory+lift;Latency+research%3A+p50+%2F+p95+%2F+p99%2C+not+averages;58+merged+PRs+across+5+Gmango+repos" alt="Typing summary" />
</a>

📍 Bellevue, WA

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/harsh-shelke)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:hpshelke2002@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/harshelke180502)
[![Hashnode](https://img.shields.io/badge/Blog-2962FF?style=for-the-badge&logo=hashnode&logoColor=white)](https://aiko-realtime-eval.hashnode.dev)
<img src="https://komarev.com/ghpvc/?username=harshelke180502&color=7aa2f7&style=for-the-badge&label=PROFILE+VIEWS" alt="Profile views" />

</div>

---

## Overview

**Who I am.** ML research engineer at [Gmango AI Health](https://github.com/gmango-ai), building Aiko, an AI doctor that runs voice consultations. I own and lead Gmango's AI eval system, and I work on low-latency speech-to-speech systems (WebRTC, OpenAI Realtime, semantic VAD) and on making LLM behavior measurable: eval harnesses, LLM-as-judge scoring, and stage-level latency telemetry.

**How I work.** Measure first, then fix. Percentiles instead of averages, fixed recordings instead of fresh conversations, and a regression test for every production failure.

| Vector | What I work with | Why it matters |
| :--- | :--- | :--- |
| **Realtime AI** | WebRTC · aiortc · OpenAI Realtime · STT/TTS · Semantic VAD · Opus | Voice that answers fast and does not stutter |
| **AI Evaluation** | Gold cases · LLM-as-judge · Deterministic scorers · Replay tests | AI behavior that is measurable and reproducible |
| **Observability** | Langfuse · PostHog · OpenTelemetry · p50/p95/p99 | Knowing where the latency and failures actually are |
| **LLM Research** | PyTorch · Transformers · LoRA / PEFT · RAG | Evaluating and improving model behavior |

---

## Impact @ Gmango AI Health

**ML Research Engineer · Jul 2026 – Present** · AI backend (Python/FastAPI), eval platform (Spring Boot/React), core API (Java), mobile app (Flutter)

<div align="center">
  <img src="assets/gmango-impact.svg" alt="Gmango AI Health merged pull requests by repository" width="820" />
</div>

The card above refreshes daily from my merged pull requests. The repos are private, so the work is summarized below by theme.

### 🎙️ Realtime speech-to-speech relay

- **Built the server-side realtime voice relay** that puts Aiko's consultations on OpenAI Realtime over WebRTC, shipped alongside the existing consult path so nothing was removed. The clinical prompt stays on the server instead of the phone.
- **Moved triage, the body map, and the visit report inside the relay**, so they run per turn during the call and the report arrives before the visit closes.
- **Added visit resume** with conversation history, medicines, and photos, plus reconnect handling, across the AI backend, Java API, and Flutter app.
- **Routed the mobile app's realtime consults through the relay** (+3.7k / −1.8k lines) and fixed four call-connect failures: out-of-minutes shown as a dropped call, a 5-retry loop on first connect, a broken report after a failed offer, and a retry budget leaking between visits.

### ⏱️ Latency research and telemetry

- **Instrumented every pipeline stage with stopwatches** (speech end → LLM → TTS → first audio → transport) and built a collector that reports **p50/p95/p99/max** as Langfuse spans per turn.
- **Answered "is patient wait ~1 s or ~2.9 s?" with data.** Backend first audio was p50 ~1.27 s / p95 ~3.08 s, and patient-felt latency p50 ~2.47 s. Found and fixed a timing bug that had made the old stage breakdown misleading.
- **Built a fixed-recording replay harness** (LangWatch Scenario) so latency changes compare run to run, and benchmarked our stage timings against Twilio's latency guide and six other industry sources.
- **Shipped client network telemetry** to PostHog for WebRTC and WebSocket calls: RTT p50/p95, jitter, packet loss, network switches, and latency bands (realtime ideal ≤ 800 ms).
- **Benchmarked STT / LLM / TTS stacks** per turn and per session (Deepgram, GPT-4o-mini, Claude Haiku, ElevenLabs, OpenAI TTS) and showed the TTS vendor choice dominated session cost.

### 🔊 Voice quality and reliability

- **Root-caused Aiko's "choppy voice" on iOS.** It wasn't the network (0.0% packet loss, RTT 27–75 ms). The two causes were a silence watchdog timing from the previous turn and the app rewriting the live audio session twice per turn. Fixed both and added per-window jitter-buffer telemetry.
- **Built adaptive-bitrate TTS end to end**: when the phone reports a bad connection, the next reply is spoken at a smaller size. Verified live on degraded cellular and added 21 tests.
- **Added semantic-VAD speech-to-text** and Realtime-as-TTS for the modular pipeline.
- **Fixed Indonesian Aiko sounding American** by making the TTS language-aware end to end.

### 🧪 Gmango eval system: owner and lead

I own and lead Gmango's AI evaluation system, from research and design through the platform, the staging environment, and the verification tooling. That's 17 merged PRs in the Playground repo, plus the medKG, Java API, and mobile changes the evals depend on.

**Aiko Playground: the eval platform**

- **Built Aiko Playground from the first commit** (Spring Boot 3.5, Postgres/Flyway, React 19, Google sign-in). A developer runs a realtime visit against a gold-case patient, either typed by hand or played by an LLM patient script. An LLM judge then scores the visit against weighted `must_ask` / `critical` / `close` rubrics, and every check links to the Aiko line it quotes.
- **Published the method** as a two-part [Hashnode series](https://aiko-realtime-eval.hashnode.dev), covering the cases, the rubrics, all 14 first scores, and the judge's own suspected mistakes.
- **Multi-model judging.** The developer picks which model judges a visit, so judges can be compared and calibrated.
- **Moved the WebRTC peer from a headless server into the browser.** This enabled live Aiko audio, mic input, and streaming transcripts, and replaced a fixed 6 s quiet-window wait per turn with event-driven turn completion.
- **Cut the pre-push test gate from 1018 s to 93 s (~11× faster)** with one shared embedded Postgres and parallel lanes, without dropping coverage (167 tests). Added local git hooks and CI guardrails.

**Injected-memory evals**

- **Designed the memory eval**: a 5-step clean-slate pipeline (wipe → inject a memory block → live consult with a memory inspector → snapshot and score → wipe), with a deterministic scorer, an optional LLM judge, and **Memory Lift = Score(On) − Score(Off)**.
- **Built memory injection end to end** across Playground, the Java API, and medKG. Each gold case seeds its own profile, artifacts, and prior-visit card into an isolated eval subject, so returning-patient and cold cases start from exactly the context the case defines (+11.2k lines in Playground alone).
- **Fine-grained memory switches** (skip the prior visit, skip profile memory, skip the care plan) let a cold case keep identity and mid-call extraction while dropping the returning-patient greeting.
- **Gated wipe, seed, and list APIs** for memory artifacts. They are staging-only and off by default in production, so evals can prove the store was empty before and after a run.
- **Live memory trace on the call** shows per turn what the extractor proposed, accepted, rejected, and wrote, and the memory inspector displays it.
- **Isolated evals from real patient memory** so eval runs never read or write a phone user's history, and refused eval subjects on the normal consult and memory APIs.

**Staging Playground**

- **Built the staging memory page and consultation history** (+9.9k lines): review and edit a profile, run the memory review, then the live consult, with transcripts and traces saved before you leave.
- **Ran the staging flow like the phone does**: memory review first, then the live consult, with consult rows storing the eval extras.
- **Recovered from mid-visit WebRTC drops** on staging: the browser peer reconnects and the relay resumes the same visit.

**Verification skills (pstack-style)**

- **Wrote the `verify-playground` agent skill** (16 of its 18 commits). It launches Playground, drives it over HTTP with real-LLM scoring, and checks it against a 10-feature map, so an agent proves a change on a running server instead of asking for review.
- **Published it as a shared team skill** and extended `verify-medkg`: a macOS harness fix, coverage for eval wipe and seed, the owner-artifacts recipe, and feature-map citation refreshes.

### 🧠 Patient memory in realtime consults

- **Brought structured profile memory into realtime visits** with mid-call extraction, guarded writes, identity checks that revoke memory on a mismatch, and live session refresh. Realtime and modular consults now share one memory layer.
- **Built the live memory trace** that lets evaluators see, per turn, which facts were extracted, accepted, rejected, or written.

### 🛠️ Engineering practice

- Every bug fixed becomes a rule: a regression test, guardrail, or spec line so it cannot grow back.
- I keep system specs in sync with code and document every non-trivial decision in the pull request.

---

## Blogs

A series on the Aiko eval system, published on [Hashnode](https://aiko-realtime-eval.hashnode.dev):

| Post | What it covers |
| :--- | :--- |
| [**How I Built an LLM-as-a-Judge Eval System for a Medical Voice Agent**](https://aiko-realtime-eval.hashnode.dev/llm-judge-eval-system-medical-voice-agent) | Part 1, a 17-minute read. Ten synthetic cold-consult cases with guideline-backed rubrics, an AI patient, and a judge that quotes the line behind every verdict. Covers the first 14 scores and where the judge itself went wrong |
| [**Aiko Eval System Appendix: The Ten Cases and Every Graded Visit**](https://aiko-realtime-eval.hashnode.dev/aiko-eval-system-appendix-ten-cases) | The reference shelf: every patient, every checklist, and all 14 graded visits. Aiko earned **86%** of critical weight, **52%** of must-ask, and **56%** of close |

## Research & Writing

| Topic | What it covers |
| :--- | :--- |
| **Realtime voice agent eval and diagnostic accuracy** | Three grading layers (deterministic trace checks, LLM rubric judges, clinician review), per-agent metrics for Aiko, tools, triage, body map, memory and the report, and a four-gate tool-call rubric (eligibility → routing → exact arguments → external state). Includes Cohen's κ judge calibration and a crawl → walk → run rollout, building on the TRG survey of real-time voice agent evaluation (arXiv:2609.30798), OpenAI's realtime eval guide, and Hamming's healthcare KPIs |
| **Realtime multi-agent eval: system design** | Routing metrics (tool-selection F1, Exact-Call Pass@1, false-trigger rate) and response metrics (clinical rubric, critical pass rate, triage recall, report faithfulness, Memory Lift) for a speech-to-speech AI doctor |
| **Memory eval: system design and scoring** | Clean-slate pipeline, deterministic vs. LLM-as-judge scoring split, guard and identity-revocation checks || **Voice AI metrics taxonomy** | Client, modular (WebSocket), and realtime (WebRTC) telemetry: what to measure, where, and why |
| **Latency vs. industry benchmarks** | Our stage timings against Twilio's latency guide and six 2026 industry sources, plus an STT model comparison |
| [**Allocation Harms in LLMs**](https://github.com/harshelke180502/Allocation-Harms-in-LLMs) | LoRA on Llama-2 and Phi-3. **+0.12** demographic parity and **25%** better cross-group fairness (RABBI) across **7** groups |
| [**YouTube Misinformation Analysis**](https://github.com/harshelke180502/Misinformation-Analysis) | Multilingual RU/UA/EN topic modeling over **5.9M+** comments, tracking **10** evolving narratives |
---

## Education

| Degree | School | Timeline |
| :--- | :--- | :--- |
| **M.S. Computer Science** | University of Illinois at Chicago (UIC) | Aug 2024 – May 2026 |
| **B.Tech Computer Science & Engineering** | MIT World Peace University, Pune, India | Aug 2020 – Jun 2024 |

---

## Featured Projects

| Project | Stack | Impact |
| :--- | :--- | :--- |
| [**Travel-Safe**](https://github.com/harshelke180502/Travel-Safe) | Python · MCP · Anthropic Claude · FastAPI · React · Pydantic | Chicago travel-safety agent with **5** safety and transit tools; risk scoring over **3** live sources (crime, CTA, incidents) |
| [**M&A Intelligence Platform**](https://github.com/harshelke180502/ma-intelligence-platform) | Python · GPT-4o-mini · FastAPI · React · PostgreSQL | **7-stage** deal-sourcing pipeline; fine-tuned GPT-4o-mini on **100** labeled profiles to score **4,400+** acquisition targets |
| [**Relevant Priors API**](https://github.com/harshelke180502/relevant-priors-ap) | Python · scikit-learn · FastAPI | Predicts which prior radiology studies matter for the current exam with an engineered-feature sklearn ensemble, no LLM calls |
| [**Agency Match AI**](https://github.com/harshelke180502/Agency_Match-AI) | Claude Sonnet · FastAPI · Next.js · SQLite | Scores **31** curated agencies 0–100 against a plain-English brief, with sub-scores and an explainable boost breakdown |
| [**Prompt2Pixel**](https://github.com/harshelke180502/Prompt2Pixel) | Python · FastAPI · SDXL · Ollama | Multi-size image generation with local **gemma3:1b** prompt enhancement before SDXL |
| [**SAR Visualization**](https://github.com/harshelke180502/SAR-VISUALIZATION) | React · D3.js · Python · RDKit | Linked-view SAR explorer for **95** antimalarial compounds with a Tanimoto heatmap from Morgan fingerprints |

---

## Technical Stack

<div align="center">
  <img src="https://skillicons.dev/icons?i=python,pytorch,tensorflow,fastapi,java,spring,react,ts,flutter,dart,postgres,dynamodb,aws,docker,githubactions,git&theme=dark&perline=8" alt="Tech stack icons" />
</div>

<br/>

| Layer | Tools |
| :--- | :--- |
| **Languages** | Python · Java · TypeScript / JavaScript · Dart · SQL · C/C++ |
| **ML & LLMs** | PyTorch · TensorFlow · Transformers · LoRA / PEFT · Fine-tuning · Sentence Transformers · XGBoost · LangChain · OpenAI / Anthropic APIs |
| **Realtime AI** | WebRTC · aiortc · OpenAI Realtime · Deepgram · ElevenLabs · Semantic VAD · Opus / PCM16 audio |
| **Systems** | FastAPI · Spring Boot · React · Flutter · PostgreSQL · DynamoDB · AWS ECS · Docker · GitHub Actions |
| **Evaluation & Observability** | LLM-as-judge · Gold-case rubrics · LangWatch replay · Langfuse · PostHog · p50/p95/p99 · TTFT / TTFA · Fairness metrics |

---

## GitHub Telemetry

<sub>Stats, languages, the Gmango card, and the snake are generated by a daily GitHub Action and stored in this repo, so they keep rendering if a public card host goes down.</sub>

<div align="center">
  <img src="assets/github-stats.svg" alt="GitHub stats" width="460" />
  <img src="assets/github-top-langs.svg" alt="Top languages" width="340" />
</div>

<div align="center">
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=harshelke180502&theme=tokyonight" alt="Profile details" width="100%" />
</div>

<div align="center">
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=harshelke180502&theme=tokyonight" alt="Repos per language" width="32%" />
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=harshelke180502&theme=tokyonight" alt="Most commit language" width="32%" />
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=harshelke180502&theme=tokyonight&utcOffset=-8" alt="Productive time" width="32%" />
</div>

<div align="center">
  <img src="https://streak-stats.demolab.com/?user=harshelke180502&theme=tokyonight&hide_border=true" alt="GitHub streak" />
</div>

<div align="center">
  <img src="https://ghchart.rshah.org/7aa2f7/harshelke180502" alt="GitHub contribution graph" />
</div>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/github-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/github-snake.svg" />
    <img alt="Contribution snake" src="assets/github-snake.svg" />
  </picture>
</div>

---

<div align="center">

`hpshelke2002@gmail.com` · [linkedin.com/in/harsh-shelke](https://linkedin.com/in/harsh-shelke) · [github.com/harshelke180502](https://github.com/harshelke180502) · [aiko-realtime-eval.hashnode.dev](https://aiko-realtime-eval.hashnode.dev)

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7aa2f7,100:1a1b27&height=90&section=footer" width="100%" alt="" />

</div>
