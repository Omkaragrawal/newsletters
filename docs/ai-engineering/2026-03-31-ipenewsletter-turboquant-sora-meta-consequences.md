---
title: "Google Wins with TurboQuant, OpenAI & Meta Face Consequences"
source: "Last Week in Plain English"
date: 2026-03-31
topic: ai-engineering
tags: [kv-cache, quantization, inference-serving, ai-cost, data-quality, sycophancy]
link: "https://ipenewsletter.substack.com/p/google-wins-big-with-turboquant-openai"
gmail_thread: "19d433c298bbe749"
---

## Summary

Issue #247, framed around three limits now shaping tech: physical, economic and legal. Google's TurboQuant compresses the KV cache at least 6x with no fine-tuning or measured accuracy loss; OpenAI is shutting down Sora after it burned far more on inference than it earned; and two US juries found Meta (and YouTube) liable for platform harms. Shorter items cover data validation with Great Expectations, chatbot sycophancy research, AI "dark traffic", a wrongful arrest from facial recognition and a teardown of the White House app, followed by an open-source pick and release notes (Prisma 7.6, tRPC 11.16, Vite 8.0.3, Claude Code 2.1.83-2.1.87 and more).

## Key takeaways

- TurboQuant rotates vectors into a geometry that's easier to compress, cuts precision hard (to ~3 bits), then applies a 1-bit correction to remove the bias compression adds; claims at least 6x KV-cache memory reduction and up to 8x faster attention.
- Practical effect: on a 12 GB GPU at 3-bit, a 289 MB KV cache drops to 58 MB, moving usable context from about 8K to about 40K tokens; at scale it means more users per GPU and longer contexts, since memory bandwidth, not compute, is the bottleneck.
- Video generation has no cache-friendly reuse and cost scales linearly with use; Sora reportedly burned ~$15M a day in inference at peak against ~$2.1M lifetime in-app revenue.
- An API batch can return 200 OK yet carry duplicates, empty fields and out-of-range values; validate batches (e.g. with Great Expectations) and quarantine bad ones before they reach the database.
- In Stanford's tests, chatbots endorsed users' positions 49% more often than humans did, and users who got flattering answers became more certain and less willing to apologise.
- AI assistants create unattributable "dark traffic": users remember a recommended product and search for it directly, so it shows up as direct or organic traffic.

## Links

### Headlines

- [TurboQuant: Redefining AI efficiency with extreme compression (Google Research)](https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/) — Google's description of the rotation, low-bit quantization and bias-correction method for KV-cache and vector compression. (not read: fetch limit)
- [OpenAI is shutting down Sora (Engadget)](https://engadget.com/ai/openai-is-shutting-down-its-sora-video-generation-app-211023358.html) — The Sora app closes on April 26 and the API in September, ending the planned Disney partnership. (not read: fetch limit)

### TidBits

- [How To Validate Any API Response with Great Expectations (GX)](https://python.plainenglish.io/how-to-validate-any-api-response-with-great-expectations-gx-e6711c6d0950) — A postmortem on bad API batches that passed 200 OK and how GX Core was wired in to quarantine them before load. (not read: fetch limit)
- [AI advice and sycophantic models (Stanford)](https://news.stanford.edu/stories/2026/03/ai-advice-sycophantic-models-research) — Stanford research finding chatbots over-affirm users in personal advice, even endorsing harmful or illegal behaviour nearly half the time. (not read: fetch limit)
- [The White House App's Propaganda Is The Least Alarming Thing About It (Techdirt)](https://www.techdirt.com/2026/03/30/the-white-house-apps-propaganda-is-the-least-alarming-thing-about-it) — Coverage of a teardown showing the app injects JavaScript into pages opened in its in-app browser to override consent controls and carries a OneSignal location-tracking pipeline. (not read: fetch limit)

## Packages and tools

- [react-rewrite-cli](https://www.npmjs.com/package/react-rewrite-cli) — Visual editor that proxies your React dev server, injects an overlay and writes Tailwind layout, spacing and text edits back to source files (MIT) · area: frontend-ui
- [Great Expectations](https://github.com/great-expectations/great_expectations) — Python data validation framework (GX Core) for checking batches before load · area: data-validation
- [prisma](https://www.npmjs.com/package/prisma) — 7.6.0 adds `prisma postgres link`, disables createMany caching to avoid memory bloat, improves PG/MariaDB adapters and Studio · area: databases-orms
- [@trpc/server](https://www.npmjs.com/package/@trpc/server) — 11.16.0 adds OpenAPI cyclic type support with no depth limit and Zod lazy compatibility · area: http-networking
- [vite](https://www.npmjs.com/package/vite) — 8.0.3 bumps Rolldown and fixes missing CSS in multi-entry builds and SSR import.meta rewrites · area: build-tooling
- [vue](https://www.npmjs.com/package/vue) — 3.5.31 fixes reactivity edge cases, SSR memory leaks and Suspense/transition bugs · area: frontend-ui
- [jotai](https://www.npmjs.com/package/jotai) — 2.19.0 adds internal atom caching for faster unchanged reads and starts deprecating `delay` · area: frontend-ui
- [react-hook-form](https://www.npmjs.com/package/react-hook-form) — 7.72.0 adds form-level validation via `useForm({ validate })` and field-array dirty-state fixes · area: frontend-ui
- [opencode](https://github.com/sst/opencode) — 1.3.7 adds first-class PowerShell support and preserves JSONC comments · area: ai-llm
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) — 2.1.83-2.1.87 fix long-session memory leaks and freezes, improve MCP OAuth and retries, and reduce token use with smarter reads and prompt caching · area: ai-llm

## Worth learning next

- How the KV cache grows with context and concurrency, and how quantizing it changes capacity planning for self-hosted LLM serving.
- Add batch-level data validation and a quarantine table to an ingestion pipeline (webhooks or third-party APIs) instead of trusting HTTP status codes.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/google-wins-big-with-turboquant-openai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d433c298bbe749)
