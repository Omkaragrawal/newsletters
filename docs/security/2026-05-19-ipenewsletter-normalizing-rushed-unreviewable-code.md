---
title: "The Industry Is Normalizing Rushed, Unreviewable Code."
source: "Last Week in Plain English"
date: 2026-05-19
topic: security
tags: [supply-chain, ci-security, npm, github-actions, bun, ai-coding]
link: "https://ipenewsletter.substack.com/p/the-industry-is-normalizing-rushed"
gmail_thread: "19e3f936ab6eae18"
---

## Summary

A weekly roundup arguing that the industry is trading reviewability for speed. Lead story: TanStack's May 11 npm compromise, where attackers used the project's own release pipeline to publish 84 malicious versions across 42 `@tanstack/*` packages. Then OpenAI's new Deployment Company ("DeployCo"), which embeds engineers inside client organisations, and Bun's AI-ported Rust rewrite merged as a single million-line change. Shorter items cover Anthropic buying Stainless, the Coursera/Udemy merger, arXiv's one-year bans for unreviewed LLM slop, browser automation in production, and Files.md as an open-source notes app.

## Key takeaways

- The TanStack attack needed no stolen npm credentials: a `pull_request_target` workflow ran fork code, GitHub Actions cache poisoning crossed the fork-to-base trust boundary, and the OIDC token was pulled from the runner, so the trusted pipeline itself published malware; install-time lifecycle hooks then harvested secrets from dev machines and CI.
- Treat CI as production infrastructure with access to registries, clouds, secrets and identity, not as "automation glue"; the weak assumption is that untrusted contributor code and trusted release infrastructure are cleanly separated.
- A one-shot PR that adds about a million lines (Bun's Zig-to-Rust port, +1,009,257 / -4,024) cannot be meaningfully reviewed by humans; passing an existing test suite becomes the only check, which is a big bet for critical infrastructure.
- OpenAI's DeployCo (over $4B in backing, about 150 engineers from the Tomoro acquisition) signals that models alone are not a durable business; the Palantir-style play is to embed engineers until the vendor is part of daily operations.
- Browser automation that works in tests but fails in production usually fails at the identity layer (IP reputation, session persistence, fingerprint stability), not at the Playwright/Selenium interaction layer.

## Links

### Headlines

- [Postmortem: TanStack npm supply-chain compromise](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) — TanStack's own account of how the malicious versions were published through its release pipeline. (not read: fetch limit)
- [OpenAI launches the Deployment Company](https://openai.com/index/openai-launches-the-deployment-company) — OpenAI's announcement: a majority-owned unit that places specialised engineers inside client organisations to move frontier AI into production and redesign workflows, launched with over $4 billion and nineteen partners, and buying Tomoro for about 150 deployment engineers.
- [Bun's Rust rewrite merged at the speed of AI (The Register)](https://www.theregister.com/devops/2026/05/14/anthropics-bun-rust-rewrite-merged-at-speed-of-ai/5240381) — Coverage of the merge of Bun's AI-generated Rust port and the review concerns around it. (not read: fetch limit)

### TidBits

- [Anthropic acquires Stainless](https://www.anthropic.com/news/anthropic-acquires-stainless) — Anthropic bought the SDK and MCP-server generator that has produced every official Anthropic SDK, on the view that agents are only as useful as what they can connect to.
- [arXiv will ban authors for a year if they let AI do all the work (TechCrunch)](https://techcrunch.com/2026/05/16/research-repository-arxiv-will-ban-authors-for-a-year-if-they-let-ai-do-all-the-work) — arXiv's new one-strike rule for papers with hallucinated references, fake tables or leftover chatbot text. (not read: fetch limit)
- Other tidbits (a guide to five data-fetching patterns from simple fetch to durable workflows, the Coursera and Udemy merger, a free AEO/GEO course, a Bitcoin wallet password recovered with Claude, a browser-automation demo-vs-production rundown, and Claude for Small Business) were only linked through tracking redirects and are summarised in the takeaways above.

### Open source spotlight

- [files.md](https://github.com/zakirullin/files.md) — Local-first, MIT-licensed browser PWA for notes, journals and tasks stored as plain Markdown files, with optional sync and a Telegram bot, deliberately without plugins or a build step. (not read: fetch limit)

## Packages and tools

- [@tanstack/react-router](https://www.npmjs.com/package/@tanstack/react-router) — Type-safe React router (12M+ weekly downloads); among the 42 TanStack packages hit by malicious versions on May 11. · area: frontend-ui
- [Bun](https://github.com/oven-sh/bun) — JavaScript runtime now largely rewritten from Zig to Rust with AI assistance. · area: runtime
- [Stainless](https://www.stainless.com/) — Generates SDKs, CLIs and MCP servers from an OpenAPI spec; acquired by Anthropic. · area: build-tooling
- [Playwright](https://github.com/microsoft/playwright) — Browser automation framework discussed in the demo-vs-production piece. · area: testing
- [files.md](https://github.com/zakirullin/files.md) — Plain-Markdown personal knowledge base PWA. · area: utilities

## Worth learning next

- GitHub Actions trust boundaries: `pull_request` vs `pull_request_target`, cache scoping, and OIDC token exposure on runners.
- Trusted publishing on npm and how to keep it safe when the build environment itself is compromised.
- How to review very large AI-generated changes: staged rollouts, differential testing and property-based tests.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/the-industry-is-normalizing-rushed
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e3f936ab6eae18)
