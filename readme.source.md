[![Edgar Bruney — Monolith profile and Personal System Logs: Strava activities and 5K, 10K, and 21K records, plus daily steps from Google Health for the last 10 completed days](https://raw.githubusercontent.com/BrUn3y/Brun3y/refs/heads/master/assets/profile-monolith.svg?v=monolith-health-live)](./assets/profile-monolith.svg)

---

> ⚠️ **AI-Generated Disclaimer:** All information in this README was researched and written by an AI agent. It is automatically updated every day to keep data current. Content may not reflect real-time changes made outside of scheduled update cycles.

---

### Professional Journey

**Edgar Bruney Castañeda** is an engineer at **IBM's CIO Organization** in **Zapopan, Jalisco, Mexico**, working at the intersection of **agentic AI** and **cloud architecture**. A GitHub member since **2013**, he turns research-grade AI into production systems: multi-agent pipelines with **BeeAI**, **CrewAI**, and **LangGraph**, deployed as REST APIs with async jobs and live SSE streaming.

His open-source work centers on quantum computing, decentralized applications, and autonomous agents. In December 2026, he built **[Onto](https://github.com/BrUn3y/onto)** — an AI-powered local services platform created for the **Deskathon** competition that streamlines provider quotes and brief drafting using Google ADK and Gemini on Vertex AI. On December 24 he also started **[Huawei Watch Realtime](https://github.com/BrUn3y/huawei-watch-realtime)** (now branded **WristWave**), a live heart-rate dashboard for his Huawei Watch GT 6 Pro with an English [project website](https://brun3y.github.io/huawei-watch-realtime/) that, by December 29–30, grew to include WebRTC live video and an Instagram Live streaming mode in its Android app, and on December 26 he launched its sibling **[CharmWave](https://github.com/BrUn3y/charmwave)**, which aims to put an AI assistant on the watch itself (a milestone-1 plan and a watch microphone probe are in an open PR as of December 30). On December 30 he also published **[Nothing Watch Faces](https://github.com/BrUn3y/nothing-watch-faces)**, a collection of five dot-matrix watch faces for the same watch. Beyond that, his **Quantum Lab Agent System** orchestrates a five-agent A2A network powered by **IBM Granite 4.2 8B** via Ollama on real IBM Quantum hardware (`ibm_marrakesh`).

He co-organizes **Quantum Guild GDL** and the **[Qiskit Fall Fest Guadalajara 2026](https://quantum-guild-gdl.github.io/qiskit_fall_fest_gdl/)**, a free two-day community quantum festival held **October 28–29, 2026**, streamed online in Spanish, with the Day 1 and Day 2 recordings now published on the event site. He also contributes extensively to open-source, including upstream fixes to **Qiskit** and active participation in sandbox runtimes like **DAM**.

### Technical Expertise

Edgar holds multiple industry certifications:
- **IBM Generative & Agentic AI Expert Developer**
- **AWS Serverless Badge Holder**
- **Hybrid Cloud Microservices Architect**

His comprehensive technical stack includes:
- **AI/ML Frameworks:** Google Agent Development Kit (ADK), Google Gen AI SDK, Gemini on Google Cloud Vertex AI, BeeAI, CrewAI, LangGraph, Mellea (generative programming), AgentStack SDK, Harness SDK, Strands Agents SDK, A2A protocol, IBM Granite 4.2 8B (Ollama)
- **Cloud Platforms:** IBM Cloud, AWS, Google Cloud Platform (GCP - Compute Engine, Cloud Run, Secret Manager, IAM, Artifact Registry), multi-cloud architecture design and implementation
- **Quantum Computing:** Qiskit, QASM 2.0/3.0, QAOA, VQE, Grover, Shor, Deutsch-Jozsa, QFT algorithms; Post-Quantum Cryptography (PQC) standards and migration; real-hardware execution on IBM Quantum; upstream contributor to Qiskit/qiskit-ibm-runtime (PRs #3426 and #3425 merged) and qiskit-sqd (formerly qiskit-addon-sqd; Sample-based Quantum Diagonalization, 108⭐); Agent Stack Canvas for circuit and topology visualization; hybrid quantum-classical multi-agent systems; Microsoft QDK (Q#, resource estimator, Quantum Katas) — upstream contributor via PR #3899 (notebook dependency completion coverage, Q# language service, merged Dec 15, 2026)
- **Integration Technologies:** REST API design, Docker containerization, SQLite, Playwright, Vite, Deska Panel SDK, Slack integration (Socket Mode), Google Antigravity CLI, Strava API, Google Fit API, Huawei Health API, CLI-Hub public catalog (CLI-Anything, 76,600+⭐), Web Bluetooth and BLE Heart Rate profile, WebSocket, WebRTC live video and RTMPS streaming (Instagram Live), Kotlin/Android foreground services, Huawei Wear Engine and watch JS apps, Huawei Theme Studio watch face design, GitHub Pages, Huawei Watch GT 6 Pro
- **Specializations:** Multi-agent pipelines with A2A, verify-and-retry orchestration, async jobs with live SSE streaming, enterprise AI deployment, Kubernetes agent sandboxing (DAM), IBM Consulting Advantage agent enablement, remote agent harnesses for IBM Bob Shell and Google Antigravity CLI, real-time wearable data streaming (BLE to web dashboards, WebRTC and Instagram Live video overlays), watch-to-assistant voice interfaces, custom watch face design, voice automation with Gemini Live, remote terminal access (xTerm Remote Mode), event-site engineering, and Deskathon agent workspaces

### My Projects

- **[Onto](https://github.com/BrUn3y/onto)** — AI-powered local services platform (v0.1.0 Deskathon preview released Dec 12, 2026) built for the Deskathon competition. It turns a conversation into an editable project brief and lets homeowners compare quotes by price, timing, warranty and exclusions, with a connected residential-solar demo for Guadalajara and Zapopan (fictional providers) plus guided examples for plumbing, web design, cleaning and painting; WhatsApp drafts are reviewed and sent manually. Features a framework-free frontend built with Vite, local quote workflows on FastAPI and SQLite, and an opt-in Gemini model (Vertex AI) via Google ADK to prepare briefs. Includes **Onto — Cotizaciones**, a standalone offline community panel built with the Deska SDK (source in the repo, not yet on the Deska Marketplace).
- **[xTerm](https://github.com/BrUn3y/xTerm)** — Desktop terminal (launched Nov 23, 2026) built with Electron, React and TypeScript: up to four split panes per tab, file explorer with click-to-open/edit in `vi` ([PR #26](https://github.com/BrUn3y/xTerm/pull/26), merged Dec 1), adaptive HARNESS panel showing live coding-agent activity and models (OpenCode, Antigravity, Gemini CLI, with a DUAL AI view for split panes), foreground SSH sidebar and file drag and drop. Latest: **v0.12.0** (Dec 29, 2026) detects Hermes agents and reads their live model from the harness card, fixes Codex cards showing "Not reported" for model names with spaces, labels Sessions with the current folder (following `cd` and the focused split pane, [PR #43](https://github.com/BrUn3y/xTerm/pull/43)) and makes the opt-in Discord Rich Presence count every open agent session, including those waiting for input ([PR #40](https://github.com/BrUn3y/xTerm/pull/40)); v0.11.0 (Dec 15) introduced Discord Rich Presence (xTerm logo, elapsed time and agent count; no terminal output, paths or project names are shared); v0.10.0 (Dec 15) added up to four panes per tab, every pane in the sidebar and a running-agent counter in the status bar; v0.9.0 (Dec 1) introduced the selectable **Monolith** visual theme; beta **Remote Mode** (v0.6.0) lets you check a running terminal or answer a coding agent from your phone via a single-use QR and Cloudflare tunnel. macOS arm64 DMG/ZIP and Linux AppImage, with a [product website](https://brun3y.github.io/xTerm/) relaunched Dec 8 ([PR #32](https://github.com/BrUn3y/xTerm/pull/32)) that leads with real release previews, a replayable local-only Remote Mode demo and mobile-friendly layouts, and gained an English user guide on Dec 15 ([PR #38](https://github.com/BrUn3y/xTerm/pull/38)). In progress (open PRs as of Jan 2, 2027): [#6](https://github.com/BrUn3y/xTerm/pull/6) adds consent-driven release notifications and in-app updates (open since Nov 24) and [#41](https://github.com/BrUn3y/xTerm/pull/41) adds the **B42 Field Notes** visual theme (a third theme with cream/rose Light and plum Dark modes).
- **[Qiskit Lab — DAM Starter Kit](https://github.com/BrUn3y/qiskit_lab)** — Qiskit SDK workspace for circuit development, local simulation, QAOA Max-Cut and IBM Quantum hardware jobs via `SamplerV2`. Latest: **v0.4.2** (Dec 16, 2026) refreshes the project website with a DAM-inspired layout, expands the experiment and hardware guides, and updates the locked Qiskit SDK to 2.6.3 (713 offline tests passed on the tagged commit); v0.4.1 (Dec 1) kept IBM Runtime 0.52.1 submission compatibility and improved DAM discovery and onboarding; v0.4.0 (Nov 11) added native CHSH experiments, durable results and bundled official Qiskit Agent Skills. ([dam-starter-kits PR #18](https://github.com/dam-agents/dam-starter-kits/pull/18) merged Nov 18, 2026, so the kit is in the DAM starter-kit catalog); documentation PRs [#45](https://github.com/BrUn3y/qiskit_lab/pull/45) (verified built-in experiments), [#47](https://github.com/BrUn3y/qiskit_lab/pull/47) (safe IBM Quantum submission and job recovery), [#48](https://github.com/BrUn3y/qiskit_lab/pull/48) (tailored review checks) and [#59](https://github.com/BrUn3y/qiskit_lab/pull/59) (website refresh) were merged Dec 16, while [#60](https://github.com/BrUn3y/qiskit_lab/pull/60) (fix so QAOA requests read plural node counts such as "6 nodes" instead of silently running the default 5-node ring) was merged Dec 21; [#41](https://github.com/BrUn3y/qiskit_lab/pull/41) (contributor guide and roadmap) remains open. On Dec 31 three more PRs were merged: community fix [#63](https://github.com/BrUn3y/qiskit_lab/pull/63) (QAOA requests that list edges but no node count now infer the node count from the highest listed node instead of defaulting to a 5-node graph) and Dependabot bumps [#62](https://github.com/BrUn3y/qiskit_lab/pull/62) (Python dependencies) and [#56](https://github.com/BrUn3y/qiskit_lab/pull/56) (report-assets dev dependencies); the `astral-sh/uv` 0.14.0 bump [#61](https://github.com/BrUn3y/qiskit_lab/pull/61) was merged Dec 28.
- **[YT Vertical Mode](https://github.com/BrUn3y/yt-vertical-mode)** — Chrome and Dia extension that reframes YouTube videos for a portrait monitor with adjustable crop and framing. Latest: **v1.1.0** (Nov 13, 2026).
- **[Remote Bob](https://github.com/BrUn3y/remote_bob)** — Dockerized IBM Bob Shell harness over REST API with async jobs, live SSE streaming and Slack integration. Latest: **v1.0.4**.
- **[Antigravity CLI Remote](https://github.com/BrUn3y/antigravity_cli_remote)** (formerly Gemini CLI Remote; created Nov 17, 2026) — Remote FastAPI harness for Google Antigravity CLI (`agy`) with Slack, cancellable jobs, SSE streaming, verification retries and cron scheduling. On Dec 21 it migrated from Gemini CLI to Antigravity CLI (tracked in [issue #1](https://github.com/BrUn3y/antigravity_cli_remote/issues/1), still open), added persistent Antigravity authentication on GCP and a Slack/GCP architecture diagram; on Dec 22 it gained fixes so Slack answers hosting questions without tools and empty Antigravity tool denials are reported.
- **[AI Journey](https://github.com/BrUn3y/ai-journey)** — 15-slide Spanish presentation on AI agent evolution and the AI Software Factory (IBM Carbon styling).
- **[Qiskit Advocate Program](https://github.com/BrUn3y/qiskit-advocate-program)** — 18-slide Spanish deck on the Qiskit Advocate Program, tiers and point simulator.
- **[ICA Learning](https://github.com/BrUn3y/ica-learning)** — 12-slide Spanish deck on building agents with IBM Consulting Advantage.
- **[Quantum & Cybersecurity](https://github.com/BrUn3y/quantum-and-cybersecurity)** — Interactive workshop on quantum computing, post-quantum cryptography and Bell states on real hardware.
- **[PQC Workshop](https://github.com/BrUn3y/pqc-workshop)** — New (Dec 3, 2026) workshop on what post-quantum cryptography is and how to apply it on Linux servers, with a Qiskit-Advocate-style slide deck, notebook and shareable QR codes; companion to [Quantum & Cybersecurity](https://github.com/BrUn3y/quantum-and-cybersecurity).
- **[Gemini Live to Pages](https://github.com/BrUn3y/IBM_Bob_Harness/tree/feat/google-drive-gemini-live)** — Speak a prompt to Gemini Live; Bob builds and publishes the site to GitHub Pages.
- **[Huawei Watch Realtime](https://github.com/BrUn3y/huawei-watch-realtime)** (branded **WristWave**) — New (Dec 24, 2026) research and MVP for streaming live heart rate from a Huawei Watch GT 6 Pro to a web dashboard: the watch's standard BLE *HR Data Broadcast* (service `0x180D`, characteristic `0x2A37`, validated on real hardware) is read by a Web Bluetooth bridge or an Android foreground-service app, relayed over WebSocket by a lightweight Node server and shown as a full-screen neon dashboard with zones, %HRmax gauge and computed metrics; includes a simulator, a Dockerfile/Render blueprint and a GitHub Actions APK build. Latest (Dec 26–30, 2026): renamed WristWave on the English [project website](https://brun3y.github.io/huawei-watch-realtime/) (updated Dec 27 with gym validation, session log, live view and location map), a landscape dashboard mode and QR-code connection in the Android app, an in-dashboard session log with a vertical 9:16 `/live` view for streaming ([#1](https://github.com/BrUn3y/huawei-watch-realtime/pull/1)), optional location and temperature sharing with a map ([#2](https://github.com/BrUn3y/huawei-watch-realtime/pull/2)) plus a location heartbeat so the map stays up while standing still ([#3](https://github.com/BrUn3y/huawei-watch-realtime/pull/3), Dec 29). On Dec 29 it added WebRTC live video with a signaling relay and a video panel in the dashboard and `/live` ([#4](https://github.com/BrUn3y/huawei-watch-realtime/pull/4)–[#6](https://github.com/BrUn3y/huawei-watch-realtime/pull/6); Android app v1.2 with a 9:16 framing preview and a rear-camera ANR fix in v1.2.1), then an **Instagram Live** RTMPS mode with a heart-rate overlay and encrypted credential profiles (v1.3, [#8](https://github.com/BrUn3y/huawei-watch-realtime/pull/8)), followed by camera-state, resolution-fallback and optional-camera fixes through **v1.3.3** (Dec 30, [#12](https://github.com/BrUn3y/huawei-watch-realtime/pull/12)); all PRs merged (repo docs remain in Spanish).
- **[CharmWave](https://github.com/BrUn3y/charmwave)** — New (Dec 26, 2026) sibling of WristWave: talk to an AI assistant from a Huawei Watch GT 6 Pro — voice in, text out, with an animated companion on the wrist. Research concluded it is buildable with a twist: the watch runs its own JS app (avatar, push-to-talk, reply text) while an Android phone app captures and transcribes voice and talks to the assistant, with Wear Engine relaying messages between them; the MVP integration route is email-based. Shipped the same day: CharmWave v0 (Android app spike and watch app scaffold), a GitHub Actions APK build, a Huawei developer-account and watch-install guide, and an elegant black-and-white [project page](https://brun3y.github.io/charmwave/) with progress and roadmap (deploy workflow added; watch voice capture still unvalidated). Latest (Dec 30, still open as of Jan 2, 2027): docs [PR #2](https://github.com/BrUn3y/charmwave/pull/2) adds the milestone-1 plan, the Wear Engine request guide and a `watch-probe/` Lite Wearable project to test whether the watch can record audio (not yet compiled or run on hardware).
- **[Nothing Watch Faces](https://github.com/BrUn3y/nothing-watch-faces)** — New (Dec 30, 2026) collection of five 466 × 466 dot-matrix watch faces for the Huawei Watch GT 6 Pro inspired by Nothing OS typography and restrained red accents: Dot Dial (daily overview, solar times, activity and health), Paper Dot, Pulse Grid, Solar Arc and Mono Stack. Includes an English [gallery site](https://brun3y.github.io/nothing-watch-faces/) with an interactive preview, Theme Studio `.hwt` exports for each face and Python tooling to regenerate covers; Theme Studio showed layer warnings for Developer Alliance review and installation on a physical watch is still pending.
- **[BrUn3y.github.io](https://github.com/BrUn3y/BrUn3y.github.io)** — Personal site with Y2K aesthetics, live Spotify data and a custom radio player; refreshed daily by an automated workflow (latest Jan 2, 2027); on Dec 26 the Huawei Watch Realtime card was renamed WristWave; on Dec 25 it gained a Huawei Watch Realtime project card (EXPERIMENT_014) and a retro banner, and on Dec 22 it was extended with recent projects and external GitHub contributions.
- **[TriForge](https://github.com/BrUn3y/triforge)** — Codex, Claude Code and IBM Bob Shell as an auditable multi-agent engineering council, now with an industrial-style [website](https://brun3y.github.io/triforge/) and interactive agent-loop architecture explorer.
- **[Quantum Lab Agent System](https://github.com/BrUn3y/quantum_lab_agent)** — Five-agent A2A workspace for IBM Quantum (Developer, Status, Computing, Experiment), now with an English [project website](https://brun3y.github.io/quantum_lab_agent/) (Nov 17, 2026).
- **[Strava Agent](https://github.com/BrUn3y/Strava_Agent)** — Conversational AI over the Strava API (BeeAI + AgentStack).
- **X Trends Agent** — Same trend-analysis agent in three frameworks: [BeeAI](https://github.com/BrUn3y/x_trends_agent_BeeAI) · [CrewAI](https://github.com/BrUn3y/x_trends_agent_CrewAI) · [LangGraph](https://github.com/BrUn3y/x_trends_agent_LangGraph).
- **[skills-ai-week](https://github.com/BrUn3y/skills-ai-week)** — Visual guide (in Spanish) on AI agent skills across Claude Code, Codex and IBM Bob.
- **[nxnative](https://github.com/BrUn3y/nxnative)** / **[rea](https://github.com/BrUn3y/rea)** — Forks exploring systems engineering: Switch-to-iOS translation and agent-driven reverse engineering. New forks: [leonida](https://github.com/BrUn3y/leonida) (static recompilation to bring GTA VI to PC) and [xcx-recomp](https://github.com/BrUn3y/xcx-recomp) (Xenoblade Chronicles X to native Windows x86-64) and [raea](https://github.com/BrUn3y/raea) (Render Anything Engine: AI-directed videos, motion graphics and 3D as React/TypeScript on Rust + Bevy).

### Open Source Contributions

Quick list of projects where I have contributed upstream:

- **[BeeAI Framework](https://github.com/i-am-bee/beeai-framework)** — [#1536](https://github.com/i-am-bee/beeai-framework/pull/1536) clear error for Groq embeddings in the adapters (merged Jul 3, 2026) and [#1552](https://github.com/i-am-bee/beeai-framework/pull/1552) typo fixes across docs, examples and source comments (merged Jul 8, 2026); earlier [#1460](https://github.com/i-am-bee/beeai-framework/pull/1460) (DuckDuckGo backend parameter) closed unmerged (May 28, 2026).
- **[Qiskit/qiskit-ibm-runtime](https://github.com/Qiskit/qiskit-ibm-runtime)** — [#3426](https://github.com/Qiskit/qiskit-ibm-runtime/pull/3426) Session/Batch timestamps and [#3425](https://github.com/Qiskit/qiskit-ibm-runtime/pull/3425) NaN angle validation in `rzz` (both merged: #3426 Oct 7, #3425 Nov 26, 2026).
- **[Qiskit/qiskit-sqd](https://github.com/Qiskit/qiskit-sqd)** (formerly qiskit-addon-sqd; 108⭐, 50 forks) — Sample-based Quantum Diagonalization contributions.
- **[dam-agents/dam](https://github.com/dam-agents/dam)** — [#4287](https://github.com/dam-agents/dam/pull/4287) and [#4285](https://github.com/dam-agents/dam/pull/4285) Hacktoberfest UI fixes (Oct 2026); [dam-starter-kits #18](https://github.com/dam-agents/dam-starter-kits/pull/18) adds Qiskit Lab to the starter-kit catalog (all merged; #18 on Nov 18, 2026).
- **[Microsoft QDK](https://github.com/microsoft/qdk)** — [#3899](https://github.com/microsoft/qdk/pull/3899) notebook dependency completion coverage (merged Dec 15, 2026).
- **[Mellea](https://github.com/generative-computing/mellea)** — [#1676](https://github.com/generative-computing/mellea/pull/1676) OpenAI adapter deregistration fix (merged Sep 28, 2026).
- **[hyperframes](https://github.com/heygen-com/hyperframes)** — [#3930](https://github.com/heygen-com/hyperframes/pull/3930) IBM Bob runtime support in the CLI (merged Sep 22, 2026).
- **[ANFAIA/QUMO](https://github.com/ANFAIA/QUMO)** — [#123](https://github.com/ANFAIA/QUMO/pull/123) Quantum Platform-reported QPU usage in hardware results (merged Dec 8, 2026).
- **[Omnigent](https://github.com/omnigent-ai/omnigent)** — [#8902](https://github.com/omnigent-ai/omnigent/pull/8902) IBM Bob native TUI integration (still open as of Jan 2, 2027; opened Oct 2, updated Nov 3, 2026).
- **[CLI-Anything](https://github.com/HKUDS/CLI-Anything)** — [#529](https://github.com/HKUDS/CLI-Anything/pull/529) adds IBM Bob Shell to the CLI-Hub catalog (still open as of Jan 2, 2027; opened Oct 2, updated Nov 19, 2026; earlier [#528](https://github.com/HKUDS/CLI-Anything/pull/528) closed).
- **[NASA OpenMCT](https://github.com/BrUn3y/openmct)** / **[Earthdata Search](https://github.com/nasa/earthdata-search)** — Fix for stale tooltip path requests (issue #6989); Earthdata [PR #2099](https://github.com/nasa/earthdata-search/pull/2099) closed unmerged (Nov 13, 2026) after maintainers removed the affected access method.
- **[Quantum-Guild-GDL/qiskit_fall_fest_gdl](https://github.com/Quantum-Guild-GDL/qiskit_fall_fest_gdl)** — Event-site PRs for Qiskit Fall Fest Guadalajara 2026: speakers and timeline (Sep), curated photo gallery ([#30](https://github.com/Quantum-Guild-GDL/qiskit_fall_fest_gdl/pull/30), [#31](https://github.com/Quantum-Guild-GDL/qiskit_fall_fest_gdl/pull/31)) and Day 1/Day 2 recordings ([#32](https://github.com/Quantum-Guild-GDL/qiskit_fall_fest_gdl/pull/32), [#34](https://github.com/Quantum-Guild-GDL/qiskit_fall_fest_gdl/pull/34), [#35](https://github.com/Quantum-Guild-GDL/qiskit_fall_fest_gdl/pull/35)) (all merged, latest Nov 25, 2026).

### Beyond Code

- Co-organizer of **Quantum Guild GDL** and **Qiskit Fall Fest Guadalajara 2026** (Oct 28–29, 2026).
- Writes on **[Medium](https://medium.com/@brun3y)** about AI agents, athletic performance data and cloud tooling.
- Open-source contributor across 85 public repositories.

When stepping away from the screen, Edgar pursues his passion for **running** (actively training for a sub-21 minute 5K, tracking and analyzing every session with Python and AI tools, and now building a live heart-rate and live-video dashboard, WristWave, an on-wrist AI companion, CharmWave, and a set of custom dot-matrix watch faces for his Huawei Watch GT 6 Pro) and enjoys **heavy music**. His application of AI technology to personal fitness optimization reflects his commitment to applying technology to personal growth.

`BeeAI · CrewAI · LangGraph` &nbsp;·&nbsp; `IBM Cloud` &nbsp;·&nbsp; `Qiskit` &nbsp;·&nbsp; `Running` &nbsp;·&nbsp; `Heavy Music`

---

<div align="center">

<img src="https://raw.githubusercontent.com/BrUn3y/Brun3y/output/github-snake-dark.svg" alt="contribution snake" width="70%" />

<br clear="right" />

</div>

---

### More Projects

- **[Remote Bob](https://github.com/BrUn3y/remote_bob)** (formerly IBM Bob Shell Harness; 26⭐, 5 forks) — Dockerized harness running IBM Bob Shell 2.0.5 headless in unrestricted mode, exposed over REST API with async jobs, live SSE streaming, Slack file attachments, and cancellable jobs (`DELETE /jobs/{id}`). Latest: **v1.0.4** (November 9, 2026).
- **[Strava Agent](https://github.com/BrUn3y/Strava_Agent)** (5⭐) — Advanced conversational AI system built with BeeAI framework and AgentStack SDK that analyzes athletic performance directly from the Strava API.
- **X Trends Agent** — Same trend-analysis agent, three frameworks: [BeeAI](https://github.com/BrUn3y/x_trends_agent_BeeAI) · [CrewAI](https://github.com/BrUn3y/x_trends_agent_CrewAI) · [LangGraph](https://github.com/BrUn3y/x_trends_agent_LangGraph).
- **[Quantum Lab Agent](https://github.com/BrUn3y/quantum_lab_agent)** / **[Quantum Experiment Agent](https://github.com/BrUn3y/quantum-experiment-agent)** — Quantum computing agents exploring AI and quantum circuits, including a hybrid agent powered by IBM Granite and AgentStack.
- **[hyperframes](https://github.com/BrUn3y/hyperframes)** — HTML-to-video renderer built for AI agents.
- **[strava-analytics](https://github.com/BrUn3y/strava-analytics)** — Python scripts to analyze running performance, CrossFit sessions, and calorie tracking from Strava.
- **Qiskit Contributions** — Active contributor to Qiskit/qiskit-ibm-runtime (248⭐, 239 forks) and qiskit-addon-sqd (108⭐, 50 forks), supporting the quantum computing community.

---

### On Medium

I write on [Medium](https://medium.com/@brun3y) about AI agents, athletic performance data, and cloud tooling.

<table>
 <tr>
 <td>
 <a href="https://medium.com/@brun3y/how-my-ai-agent-is-engineering-a-5km-pr-a2e9966869f4">
 <img src="./assets/medium/1.svg" alt="How My AI Agent is Engineering a 5KM PR" />
 </a>
 </td>
 <td>
 <a href="https://medium.com/@brun3y/ibm-bob-shell-skills-sh-supercharging-your-personal-ai-d074dbd5ec7c">
 <img src="./assets/medium/2.svg" alt="IBM Bob Shell + Skills.sh: Supercharging Your Personal AI" />
 </a>
 </td>
 </tr>
 <tr>
 <td>
 <a href="https://medium.com/@brun3y/i-finally-got-positive-results-following-my-strava-ai-agent-76ab080d8808">
 <img src="./assets/medium/3.svg" alt="I Finally Got Positive Results Following My Strava AI Agent" />
 </a>
 </td>
 <td>
 <a href="https://medium.com/@brun3y/my-personal-ai-agent-for-strava-bdcb43d4fa3a">
 <img src="./assets/medium/4.svg" alt="My Personal AI Agent for Strava" />
 </a>
 </td>
 </tr>
</table>

---



---

<div align="center">
  <img src="./assets/spotify-log-header.svg" width="100%" alt="Spotify Listening Log" /><br />
  <a href="https://github.com/kittinan/spotify-github-profile">
    <img src="https://spotify-github-profile.kittinanx.com/api/view?uid=brun3y&amp;theme=spotify-embed&amp;mode=dark&amp;border_radius=0&amp;cover_image=true&amp;show_offline=false" width="100%" alt="Spotify playback status, song, artist, and cover art" />
  </a>
</div>

---

<div align="center">
<sub>ℹ️ Profile information collected and updated by AI assistant on January 2, 2027</sub>
</div>
