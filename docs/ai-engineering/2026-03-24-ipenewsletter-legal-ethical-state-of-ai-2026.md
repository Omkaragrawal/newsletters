---
title: "The Legal and Ethical State of AI in 2026"
source: "Last Week in Plain English"
date: 2026-03-24
topic: ai-engineering
tags: [open-source, python-tooling, coding-agents, typescript, bun, nextjs]
link: "https://ipenewsletter.substack.com/p/the-legal-and-ethical-state-of-ai"
gmail_thread: "19d1f2ec3bfadda5"
---

## Summary

Issue #246 frames three stories as fault lines between AI companies and the developer ecosystem: who owns the stack (Astral, maker of Ruff, uv and ty, joining OpenAI's Codex team), who can access it (Anthropic's legal request that made OpenCode pull a plugin routing Claude subscriptions through Claude Code's internal API), and who pays for what built it (the Free Software Foundation turning down cash in the Bartz v. Anthropic settlement and asking for open weights, data and code instead). Shorter items cover OpenTelemetry tracing, an OpenUI parser rewrite, Mistral Forge and data brokers, followed by an open-source spotlight and release notes for Next.js 16.2, Bun 1.3.11, Spring Boot 4.0.4, TypeScript 6.0 and Hugging Face's hf-agents.

## Key takeaways

- TypeScript 6.0 is the bridge to the Go-based TS 7.0 and changes defaults: `strict` true, `module` esnext, `target` es2025, `types` now `[]` (no longer every `@types` package) and `rootDir` the tsconfig folder. Most Node projects must set `"types": ["node"]` and probably `"rootDir": "./src"`; options like `--moduleResolution node`, `--baseUrl`, `--outFile` and `target es5` are deprecated and become errors in 7.0 (silence with `"ignoreDeprecations": "6.0"` for now).
- An open-source licence keeps code forkable but doesn't guarantee its roadmap: with Ruff, uv, ty and python-build-standalone inside OpenAI, the toolchain an agent runs in and the Python binaries you deploy now sit with one AI vendor. Codex had about 2 million weekly active users.
- OpenCode's plugin shipped Claude Code's actual system prompt verbatim so sessions on flat-rate subscriptions believed they were Claude Code; workaround plugins break whenever a header rotates. A sanctioned route exists (Zed's Agent Client Protocol integration), but it is poorly documented.
- The court in Bartz had already ruled training on books fair use; whether mass-downloading pirated copies was legal was settled, not decided, so every lab's dataset pipeline still sits in that grey zone.
- Bun 1.3.11 adds `Bun.cron` to register OS-level cron jobs (crontab, launchd, Task Scheduler) with a Workers-style `scheduled()` API, plus `Bun.sliceAnsi` for ANSI and grapheme-aware slicing.
- Next.js 16.2 claims about 87% faster `next dev` startup and 25 to 60% faster server rendering from an RSC payload deserialisation fix, and logs Server Function calls in dev.
- Rewriting a Rust/WASM parser in TypeScript made OpenUI's parser about 3x faster, because crossing the JS/WASM boundary cost more than the work itself.

## Links

The mail's links are tracking redirects; the pages below cover the same items and were found by search.

- [OpenAI to acquire Astral (OpenAI)](https://openai.com/index/openai-to-acquire-astral) — OpenAI's announcement that Astral's team and tools join Codex, with a commitment to keep the tools open source. (not read: fetch limit)
- [Free Software Foundation calls for free-range LLMs (The Register)](https://www.theregister.com/2026/03/16/free_software_foundation_urges_ai/) — Report on the FSF's response to the Bartz v. Anthropic settlement notice, asking for released weights, training inputs and code rather than money. (not read: fetch limit)
- [Next.js 16.2](https://nextjs.org/blog/next-16-2) — Release post: faster dev startup and rendering, Turbopack fixes, better error and hydration overlays, View Transition support on Link, stable Adapters API. (not read: fetch limit)
- [Bun v1.3.11](https://bun.com/blog/bun-v1.3.11) — Release notes with Bun.cron, Bun.sliceAnsi, richer markdown render callbacks and many bug fixes. (not read: fetch limit)
- [Announcing TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/) — The release post covering new defaults, Temporal types, `Map.getOrInsert`, `RegExp.escape`, `#/` subpath imports and the list of deprecations ahead of 7.0. (not read: fetch limit)
- [Bun cron docs](https://bun.com/docs/runtime/cron) — Reference for registering and parsing cron schedules with Bun. (not read: fetch limit)

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — 6.0 flips defaults (strict, esnext, es2025, empty `types`) and deprecates legacy options before the native 7.0. · area: build-tooling
- [bun](https://www.npmjs.com/package/bun) — 1.3.11 adds Bun.cron and Bun.sliceAnsi. · area: runtime
- [next](https://www.npmjs.com/package/next) — 16.2 speeds up dev startup and server rendering and improves error overlays. · area: web-frameworks
- [Ruff](https://github.com/astral-sh/ruff) — Fast Python linter and formatter from Astral, now under OpenAI. · area: build-tooling
- [uv](https://github.com/astral-sh/uv) — Python package and project manager from Astral. · area: build-tooling
- [ty](https://github.com/astral-sh/ty) — Astral's Python type checker. · area: build-tooling
- [python-build-standalone](https://github.com/astral-sh/python-build-standalone) — Portable Python builds used inside many deployments, also part of the Astral deal. · area: devops-infra
- [OpenCode](https://github.com/sst/opencode) — Open-source terminal coding agent that removed its Claude subscription plugin. · area: ai-llm
- [Spring Boot](https://github.com/spring-projects/spring-boot) — 4.0.4 bug-fix release; ZipkinSpanExporter deprecated for removal in 4.2. · area: web-frameworks
- [OpenTelemetry JS](https://github.com/open-telemetry/opentelemetry-js) — Tracing SDK, paired with Jaeger in the tidbit on tracing data fetching. · area: observability
- [Jaeger](https://www.jaegertracing.io/) — Distributed tracing backend. · area: observability

## Worth learning next

- Plan a TypeScript 6.0 upgrade for a Node service: set `types`, `rootDir` and `module` explicitly and clear deprecations before 7.0.
- Add OpenTelemetry spans around outbound HTTP and database calls to catch slow retries and double-billed requests.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/the-legal-and-ethical-state-of-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d1f2ec3bfadda5)
