---
title: "How to Give Your Coding Agent a Reliable Feedback Loop"
source: "Hungry Minds"
date: 2026-12-21
topic: llm-usage
tags: [coding-agents, testing, property-based-testing, code-review, digest]
link: "https://hungrymindsdev.substack.com/p/how-to-give-your-coding-agent-a-reliable"
gmail_thread: "1a29971a6d234c6b"
---

## Summary

This week's Hungry Minds leads with Addy Osmani's advice on giving coding agents checks they can run on their own, so they catch their own mistakes before review. The rest of the digest covers AI patches overloading open-source reviewers, Databricks upgrading thousands of MySQL databases with a Temporal control plane, which languages agents may favour, a 1Password breach that began with a fake recruiter, and agent memory built on raw event logs.

## Key takeaways

- Give the agent concrete inputs and expected outputs and write the test before the code: for "10% off orders strictly above $100", a $100 order stays $100 and a $101 order becomes $90.90. Watch it fail on the old code first, otherwise the agent can write a test that confirms its own wrong reading.
- Good agent checks run in one command, return a clear pass/fail with useful failure detail, are deterministic and fast enough to run repeatedly; type checks, lint and build are only the start.
- Test what you'd get paged for: integration tests catch API-to-database mismatches that mocks hide, end-to-end tests cover real journeys, and keeping them implementation-independent lets the agent refactor safely. Property-based tests (totals never negative, same input same output) find boundaries humans and agents miss.
- For bugs, ask for a reproduction test first; use integer cents in money tests to avoid rounding noise; apply the boundary-test habit to pricing, quotas, authorisation rules and date cutoffs.
- Cheap AI patches shift cost onto reviewers: an LLVM lld maintainer saw PRs rise from 99 to 147 between releases, many with fixes contributors couldn't explain or tests that pass regardless of the change.
- The 1Password breach reportedly started with a developer running a malicious take-home exercise from a fake recruiter, then a stolen GitHub token; unauthorised code ran for 24 minutes before rollback.

## Links

### Coding tip

- [Testing for coding agents](https://addyo.substack.com/p/testing-for-coding-agents) — Addy Osmani on fast, deterministic, single-command feedback loops for agents: tests before implementation, reproduction tests for bugs, integration, end-to-end and property-based tests. (not read: from issue text)

### Software engineering articles

- [Cheap patches, expensive review](https://maskray.me/blog/cheap-patches-expensive-review) — An LLVM linker maintainer on how AI-generated patches grew the lld/ELF PR count and shifted work onto reviewers. (not read: from issue text)
- [AI Undermines Decades of Research on Effective Problem Solving](https://fast.ai/posts/2026-12-09-problem-finding) — fast.ai on research showing time spent exploring a problem before solving it produces more original work, a stage AI workflows that jump to a well-specified task can skip. (not read: from issue text)
- [How we upgraded thousands of databases to MySQL 8.4 at Databricks](https://databricks.com/blog/how-we-upgraded-thousands-databases-mysql-84-databricks) — A Temporal-based lifecycle control plane with durable checkpoints, health gates and per-cloud operations made upgrades resumable across three clouds; coding agents helped two engineers fix compatibility issues in dependent services. (not read: from issue text)
- [A Language For Nobody](https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody) — Armin Ronacher on why agents might prefer languages with stronger verification such as Rust, and how slow compiles and big build caches bottleneck many concurrent agents. (not read: from issue text)
- [GPT-6.3 Astra is a beast at video creation and 3D modeling](https://simonwillison.net/2026/Dec/13/astra-is-a-beast) — Simon Willison's experiments with the model building animations, a custom C++ animation engine, game graphics and Blender scenes. (not read: from issue text)
- [How Netflix turns low-fidelity media into production-grade HDR](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da) — Netflix's GlowNet folds artifact removal, bit-depth expansion, colour and dynamic-range conversion and upscaling into one model with ACES output for colourists. (not read: from issue text)

### Quick reads

- [How Much Web Crawling Goes to Waste?](https://blog.cloudflare.com/crawler-waste-freshness) — Cloudflare on how much crawler traffic is redundant. (not read: from issue text)
- [What startTransition can and can't do for INP](https://calendar.perfplanet.com/2026/what-starttransition-can-and-cant-do-for-inp) — When React transitions actually improve Interaction to Next Paint. (not read: from issue text)
- [Glue Dries Clear](https://alifeengineered.substack.com/p/glue-dries-clear) — Making invisible "glue" engineering work visible. (not read: from issue text)
- [Evolving a Coding Font for Astigmatism](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) — Adapting a coding font to one developer's vision. (not read: from issue text)
- [An 8× Faster Hebrew Date Algorithm](https://benjoffe.com/fast-hebrew-date) — Speeding up a difficult calendar conversion algorithm. (not read: from issue text)
- [Scaling API security findings with streaming and bounded memory](https://datadoghq.com/blog/engineering/scaling-api-security-findings-with-streaming-and-bounded-memory) — Datadog on a streaming pipeline with predictable memory for API security findings. (not read: from issue text)
- [The case of the bug that caused network cards to catch fire, literally](https://devblogs.microsoft.com/oldnewthing/20261215-00) — Raymond Chen on a bug whose reproduction step was very expensive. (not read: from issue text)
- [Stable ABI for Free-Threaded Builds](https://blog.python.org/2026/12/abi3t) — Binary compatibility for extensions on free-threaded Python. (not read: from issue text)

### Tech and AI trends

- [OpenAI introduces GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra) — New flagship that reasons over audio and video; reported 67.3% on Terminal-Bench 4.1 at $4.40 per task and 25% faster API serving. (not read: from issue text)
- [1Password breach postmortem coverage](https://theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662) — The Register on the postmortem: fake recruiter, malicious coding exercise, pivot to a corporate Linux device, stolen GitHub token, 24 minutes of unauthorised code. (not read: from issue text)
- [OpenAI introduces Skydive](https://openai.com/index/meet-skydive) — Voice and text control of desktop apps from the ChatGPT desktop app, now on Windows. (not read: from issue text)
- [Mistral previews Nano and Flash](https://mistral.ai/news/mistral-5) — Open-weight models built with NVIDIA: Nano 95B total / 7B active (fits one Hopper GPU), Flash 422B / 24B active, both previews. (not read: from issue text)
- [The bitter lesson for agent memory](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) — Agentic SQL and search over an immutable raw event log matched or beat specialised agent memory systems on the benchmarks studied, because nothing is lost to early compression. (not read: from issue text)

## Packages and tools

- [Temporal](https://temporal.io/) — Durable workflow engine Databricks used as the control plane for resumable database upgrades. · area: devops-infra

## Worth learning next

- Add boundary-value and property-based tests (fast-check) to a Node.js pricing or quota module, then let an agent refactor it against them.
- Durable workflows with Temporal for long-running operational jobs such as fleet-wide database upgrades.
- Supply-chain hygiene for take-home exercises and unknown repos: run them in throwaway containers, never on a machine with work tokens.

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/how-to-give-your-coding-agent-a-reliable
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29971a6d234c6b)
