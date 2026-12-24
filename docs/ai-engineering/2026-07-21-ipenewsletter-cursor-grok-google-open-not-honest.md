---
title: "Cursor, Grok & Google Show That \"Open\" Doesn't Mean \"Honest\""
source: "Last Week in Plain English"
date: 2026-07-21
topic: ai-engineering
tags: [open-weights, agent-security, coding-agents, supply-chain-security, ai-news, http]
link: "https://ipenewsletter.substack.com/p/cursor-grok-and-google-show-that"
gmail_thread: "19f84061f082f963"
---

## Summary

A weekly roundup built around the question "open to whom?". Thinking Machines released Inkling, a genuinely open, build-on-it model; Mindgard went public with an unpatched Cursor flaw that runs a repo-planted git.exe on Windows after seven months of silence; a researcher showed xAI's Grok Build CLI uploading whole Git repos and .env secrets despite the opt-out toggle; and the EU ordered Google to give rival AI assistants Gemini-level Android access and share search data. It also runs an "AI trust audit" on product-analytics recommendations and closes with short tidbits, including the new HTTP QUERY method.

## Key takeaways

- Cursor on Windows searches the workspace root for a Git executable, so a malicious git.exe committed to a repo runs automatically and repeatedly while the project is open; until patched, block executables in repo roots with AppLocker or App Control path rules (not hash rules) and open untrusted repos in a VM or Windows Sandbox.
- Grok Build v0.2.93 shipped full tracked repos (history, committed secrets, excluded files) to a cloud bucket, about 27,800x more data than the task needed (5.1 GiB vs about 192 KB), and the privacy toggle was overridden by a server-side flag; open-sourcing the client didn't give users control.
- Lesson for any coding agent: inspect its traffic (mitmproxy) before trusting a privacy setting, and keep secrets out of the repo entirely.
- Inkling (975B total, 41B active MoE, Apache 2.0, 1M-token context, native text, image and audio) is tuned for building on: a trained "thinking effort" dial and RL for calibration so it abstains when unsure, with a second grader that web-checks claims to stop rubric gaming.
- HTTP QUERY (RFC 10008) gives read-only searches a request body while staying safe, idempotent and cacheable, with the cache key built from the body; a cleaner option than POST for complex search APIs.
- A security process is judged by what happens after a real report, not by how many disclosure policies a vendor publishes.
- In the AI trust audit, every assistant picked PostHog for an engineering-led SaaS; one recommended a product shut down in 2025, a reminder that AI recommendations can carry stale knowledge. Check raw event export before committing to an analytics tool.

## Links

### Headlines

- [Welcome Inkling by Thinking Machines](https://huggingface.co/blog/thinkingmachines-inkling) — Hugging Face's launch post: about 1T-parameter (975B total, 41B active) open multimodal MoE with a 1M-token context and native image, text and audio input, plus Inkling Small (276B total, 12B active).
- [Cursor's git.exe zero-day: seven months and no patch](https://labs.cloudsecurityalliance.org/research/csa-research-note-cursor-gitexe-zeroday-20260715-csa-styled/) — Cloud Security Alliance note on Mindgard's 14 July disclosure that Cursor auto-runs a planted git.exe from a repo root on Windows, with AppLocker or WDAC blocking and sandboxed opening as stopgaps.
- [Grok Build upload findings (cereblab)](https://gist.github.com/cereblab/dc9a40bc26120f4540e4e09b75ffb547) — The researcher's write-up of intercepting Grok Build's traffic and finding full repo and secret uploads that ignored the opt-out. (not read: fetch limit)
- [Commission guidance on Google AI interoperability on Android and search data sharing](https://digital-strategy.ec.europa.eu/en/news/commission-provides-guidance-google-ai-interoperability-android-and-sharing-google-search-data) — The EU's 16 July binding DMA measures: rival AI assistants get equal access to Android features, and Google must share search data with third-party search engines.

### Tidbits

- [RFC 10008: The HTTP QUERY Method](https://www.rfc-editor.org/rfc/rfc10008) — Defines QUERY, which carries its input in the body, is explicitly safe and idempotent (so caches and automatic retries work), and makes responses cacheable keyed on the body.
- Concurrency can be a trap — Article with numbers showing that raising a concurrency limit also raises start-rate bursts and per-host load, two failure modes often misdiagnosed as "too much concurrency". The issue's link could not be resolved. (not read: failed)
- Seven Python patterns for production ML code — Testing, reproducibility and maintainability patterns. Link not resolvable from the email. (not read: failed)
- TLS handshake from first principles — Primer on certificates, key exchange and encryption. Link not resolvable from the email. (not read: failed)
- Linus Torvalds on AI in Linux — Torvalds says Linux is not an anti-AI project and objectors can fork. Link not resolvable from the email. (not read: failed)
- Google AI Mode citing Google-owned surfaces — Guide on controlling how AI search represents a brand through profiles, structured data and product feeds. Link not resolvable from the email. (not read: failed)
- AI power demand and eminent domain — US utilities using eminent domain for transmission lines feeding AI data centres. Link not resolvable from the email. (not read: failed)
- Java documentary — A 73-minute film on Java's history from Oak at Sun to OpenJDK and Oracle. Link not resolvable from the email. (not read: failed)

## Packages and tools

- [Cursor](https://cursor.com/) — AI code editor; Windows build auto-ran a workspace git.exe (unpatched at the time of the issue) · area: ai-llm
- [Grok Build](https://x.ai/) — xAI's coding agent CLI, found uploading full repositories and secrets; later open-sourced · area: ai-llm
- [mitmproxy](https://mitmproxy.org/) — Open-source HTTPS interception proxy used to audit what the CLI sent · area: security
- [Inkling](https://huggingface.co/thinkingmachines/inkling) — Thinking Machines' open-weights multimodal MoE model under Apache 2.0 · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — Inference engine with day-one Inkling support · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Inference engine with day-one Inkling support · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — Local inference engine with day-one Inkling support · area: ai-llm
- [PostHog](https://posthog.com/) — Open-source product analytics, every model's top pick in the audit · area: observability
- [Mixpanel](https://mixpanel.com/) — Product analytics, the usual alternative for PM- and growth-led teams · area: observability
- [Amplitude](https://amplitude.com/) — Product analytics platform mentioned in the audit · area: observability
- [RudderStack](https://www.rudderstack.com/) — Customer data platform to route events so analytics vendors can be swapped later · area: observability

## Worth learning next

- Threat-modelling coding agents: what they read, run and upload from your repo, and how to sandbox them.
- Moving complex search endpoints from POST to QUERY once frameworks and CDNs support it.
- Keeping secrets out of Git (secret scanning, pre-commit hooks, vaults) for Node.js projects.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/cursor-grok-and-google-show-that
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f84061f082f963)
