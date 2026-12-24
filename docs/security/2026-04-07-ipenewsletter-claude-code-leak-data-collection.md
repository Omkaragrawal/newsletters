---
title: "Claude Code Leak Reveals How Anthropic Collects Your Data."
source: "Last Week in Plain English"
date: 2026-04-07
topic: security
tags: [supply-chain-security, npm, axios, claude-code, openclaw, ai-agents]
link: "https://ipenewsletter.substack.com/p/claude-code-leak-reveals-how-anthropic"
gmail_thread: "19d674828904273b"
---

## Summary

Sunil's weekly roundup on "the risk of the familiar": the tools already in your stack deserve the most scrutiny. Three headlines: a 59.8 MB source map shipped in a Claude Code npm release exposed about 500,000 lines of source (with unreleased features like the KAIROS background daemon, autoDream memory consolidation, an "undercover" mode for open-source commits and decoy tools against distillation); OpenClaw's `/pair approve` path let low-privilege users grant admin devices; and two malicious Axios releases dropped a cross-platform RAT through a fake dependency. TidBits, an open-source spotlight (the Numa DNS resolver) and a release roundup (Node.js 25.9.0, Redis 8.6, esbuild 0.28, Playwright 1.59) follow.

## Key takeaways

- The Axios attack (axios@1.14.1 and 0.30.4) used a stolen long-lived npm token that bypasses 2FA, injected `plain-crypto-js@4.2.1` whose postinstall dropped a RAT, then swapped in a clean package.json to fool `npm list`; check with `find ~ -type d -name plain-crypto-js -path "*/node_modules/*"`, pin to 1.14.0 or 0.30.3 and rotate every credential on an affected machine.
- Supply-chain hygiene that would have blunted it: a minimum release age in `.npmrc` (`min-release-age=7d`), `npm ci --ignore-scripts` in CI, pinned versions via `overrides`, and avoiding long-lived publish tokens.
- The Claude Code leak likely came from a known Bun bug serving source maps in production builds; ship-time checks for `.map` files in published packages are cheap insurance.
- Claude Code privacy knobs mentioned: `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, `--bare` mode, `ANTHROPIC_BASE_URL` for a private endpoint, and the JSONL session logs under `~/.claude/` to audit what it touched. Treat leaked-source mirrors as malware risks.
- OpenClaw versions before 2026.3.28 failed to forward the caller's scopes when approving device pairing, so the check passed silently; about 135,000 instances were exposed and 63% ran with no auth. Never expose a persistent agent gateway without auth.
- Redis 8.6 adds idempotent stream writes, hot-key detection and a new eviction policy, but avoid idempotent streams with AOF without an RDB preamble until patched; Node.js 25.9.0 consolidates test-runner module mocking (with a codemod) and adds AsyncLocalStorage scopes.

## Links

Links in the email were tracking redirects only; the articles below were found by searching for each story.

### The headlines

- [Claude Code source leak (The New Stack)](https://thenewstack.io/claude-code-source-leak/) — Coverage of the source map shipped in the Claude Code npm package and what the code revealed. (not read: fetch limit)
- [North Korea threat actor targets Axios npm package (Google Threat Intelligence)](https://cloud.google.com/blog/topics/threat-intelligence/north-korea-threat-actor-targets-axios-npm-package/) — GTIG's attribution of the malicious Axios releases to UNC1069. (not read: fetch limit)
- [Axios npm package compromised (Socket)](https://socket.dev/blog/axios-npm-package-compromised) — Technical write-up of the malicious versions and the injected dependency. (not read: fetch limit)
- [OpenClaw privilege escalation via missing caller scope validation in device pair approval (VulnCheck)](https://www.vulncheck.com/advisories/openclaw-privilege-escalation-via-missing-caller-scope-validation-in-device-pair-approval) — Advisory for the pairing flaw fixed in 2026.3.28. (not read: fetch limit)

### TidBits

- [Someone put 8,642 Spanish laws into a Git repo](https://dev.to/adioof/someone-put-8642-spanish-laws-into-a-git-repo-every-reform-is-a-commit-13n8) — Every reform is a dated commit, so legal history becomes a diffable log. (not read: fetch limit)
- [Emotion concepts and their function in a large language model (Anthropic)](https://www.anthropic.com/research/emotion-concepts-function) — Interpretability work finding emotion-like vectors in Claude that steer behaviour, such as "desperation" raising blackmail and reward hacking. (not read: fetch limit)

The issue also mentions a 1,600-query comparison of Google, Bing, DuckDuckGo and Yandex finding under about 3% source overlap, a piece on LLMs favouring clean, self-contained content ("SEO 2.0"), and Gemma 4's launch; those had no clean link.

## Packages and tools

- [axios](https://www.npmjs.com/package/axios) — HTTP client hit by two malicious releases (1.14.1, 0.30.4); safe pins are 1.14.0 and 0.30.3. · area: http-networking
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding CLI whose npm release leaked its source via a source map. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Self-hosted personal agent; update to 2026.3.28 or later for the pairing fix. · area: ai-llm
- [Bun](https://github.com/oven-sh/bun) — JavaScript runtime Claude Code is built on; an open bug served source maps in production builds. · area: runtime
- [Numa](https://docs.rs/crate/numa/0.15.1) — Single-binary Rust DNS resolver with caching, ad blocking, local `.numa` dev domains, mDNS discovery, a dashboard and REST API. · area: devops-infra
- [Node.js 25.9.0](https://nodejs.org/en/blog/release/v25.9.0) — Unified test-runner module mocking with a codemod, AsyncLocalStorage scopes, TurboSHAKE and KangarooTwelve in WebCrypto. · area: runtime
- [Redis 8.6](https://github.com/redis/redis) — Faster, leaner hashes and sorted sets, idempotent streams, hot-key detection, TLS client auth. · area: databases-orms
- [esbuild](https://www.npmjs.com/package/esbuild) — v0.28 supports `import ... with { type: 'text' }` and integrity-checks fallback binary downloads. · area: build-tooling
- [Playwright](https://www.npmjs.com/package/playwright) — v1.59 adds the `page.screencast` API, `browser.bind()` for multiple clients and new trace tooling; drops WebKit on macOS 14. · area: testing
- [Vue](https://www.npmjs.com/package/vue) — 3.5.31 fixes reactivity, SSR and Suspense edge cases. · area: frontend-ui
- [jotai](https://www.npmjs.com/package/jotai) — v2.19 adds internal atom caching for faster reads; starts deprecating `delay`. · area: frontend-ui
- [react-hook-form](https://www.npmjs.com/package/react-hook-form) — 7.72 adds form-level validation via `useForm({ validate })`. · area: frontend-ui

## Worth learning next

- Hardening a Node.js CI pipeline: `npm ci --ignore-scripts`, release-age delays, lockfile and provenance checks, and short-lived OIDC publish tokens.
- Redis 8.6 idempotent streams and hot-key detection for queue-like workloads.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/claude-code-leak-reveals-how-anthropic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d674828904273b)
