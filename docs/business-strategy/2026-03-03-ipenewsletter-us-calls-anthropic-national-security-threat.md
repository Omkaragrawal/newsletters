---
title: "The United States calls Anthropic a National Security Threat"
source: "Last Week in Plain English"
date: 2026-03-03
topic: business-strategy
tags: [ai-policy, ai-industry, data-sovereignty, open-weight-models, releases]
link: "https://ipenewsletter.substack.com/p/the-us-ai-power-grab-is-backfiring"
gmail_thread: "19cb30966548a3ee"
---

## Summary

Sunil's weekly roundup argues that US pressure on its own AI vendors and on other countries' data laws is pushing the world to build independent AI infrastructure. It covers the breakdown between the US Department of War and Anthropic over two red lines (no mass domestic surveillance, no fully autonomous weapons), the supply-chain-risk designation that followed, OpenAI's classified-network deal with vaguer language, a State Department cable telling diplomats to lobby against data-localisation laws and GDPR, and sovereign AI efforts in the EU, India (Sarvam's MoE models, BharatGen Param2) and China (Qwen3.5 Medium). It ends with tidbits, an open-source pick (Octrafic) and a release digest for Node.js, Bun, pnpm, ESLint, Claude Code and Codex CLI.

## Key takeaways

- "Where is your data and who can access it" is now a geopolitical question: if you build on US AI infrastructure, track data residency and vendor policy risk, because a vendor's standing with its government can change overnight.
- Open-weight models are a practical hedge: Qwen3.5 Medium models reportedly beat GPT-5-mini and Claude Sonnet 4.5 on third-party benchmarks, run on a 32GB consumer GPU, and three of four are Apache 2.0, so they can run behind your own firewall.
- Node.js 25.7.0 adds `http1Options` to `http2` for configurable HTTP/1 fallback, ESM entry points in single executable apps, and moves the built-in `sqlite` module to release candidate; Node.js 24.14.0 LTS adds a `trackPromises` option to `async_hooks.createHook()` and `http.setGlobalProxyFromEnv()`.
- pnpm 11 alpha switches to a non-backward-compatible MessagePack store and isolates each global install with its own lockfile; it is pure ESM and drops Node 18 to 21, so don't upgrade production yet.
- Bun 1.3.10 rewrites the REPL in Zig, adds TC39 stage-3 decorators, `bun build --compile --target=browser` for self-contained HTML, Windows ARM64 and a `--retry` flag for `bun test`.
- Tidbits worth a look: Karpathy's microgpt is a complete GPT (tokenizer, autograd, attention, optimizer, inference) in one 200-line, zero-dependency Python file, and Octrafic is an MIT CLI that tests APIs in natural language and can generate an OpenAPI 3.1 spec by scanning source code.
- California's AB 1043 (effective Jan 1, 2027) requires OS providers, Linux distros included, to collect age brackets at account setup and expose them to apps through an API.

## Packages and tools

- [Node.js](https://nodejs.org) — 25.7.0 adds HTTP/1 fallback options to http2, ESM in single executable apps and an RC `sqlite` module; 24.14.0 LTS adds `trackPromises` to async_hooks and `http.setGlobalProxyFromEnv()` · area: runtime
- [Bun](https://bun.sh) — 1.3.10 brings a rewritten Zig REPL, standard decorators, self-contained browser builds, Windows ARM64 and `bun test --retry` · area: runtime
- [pnpm](https://www.npmjs.com/package/pnpm) — 11.0.0 alpha with a MessagePack store v11, isolated global installs, pure ESM and no Node 18 to 21 support · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — v10.0.2 with a security update to ajv 6.14.0 and docs fixes · area: build-tooling
- [@adonisjs/core](https://www.npmjs.com/package/@adonisjs/core) — AdonisJS 7.0.0 with a type-safe URL builder and end-to-end type safety · area: web-frameworks
- [@tanstack/react-router](https://www.npmjs.com/package/@tanstack/react-router) — v1.165.0 supports split base and basepath in the TanStack Start dev server · area: frontend-ui
- [svelte](https://www.npmjs.com/package/svelte) — v5.53.6 with parser and compiler speed-ups and SSR fixes · area: frontend-ui
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — v2.1.63 with `/simplify`, `/batch`, HTTP hooks and memory-leak fixes · area: ai-llm
- [Codex CLI](https://github.com/openai/codex) — 0.106.0 with a direct install script, realtime thread APIs and diff-based memory forgetting · area: ai-llm
- [Playwright](https://www.npmjs.com/package/playwright) — E2E testing framework featured in a team's story of how it changed their release culture · area: testing

## Worth exploring next

- Try Node.js 25's built-in `sqlite` and `http.setGlobalProxyFromEnv()` in a small service.
- Data-residency and vendor-risk checklists for products that call hosted LLM APIs.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/the-us-ai-power-grab-is-backfiring
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cb30966548a3ee)
