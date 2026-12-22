---
title: "Bytes #547: 2026 Winners & Losers"
source: "Bytes"
date: 2026-12-19
topic: nodejs
tags: [bytes, year-in-review, javascript-ecosystem, typescript, rust, turbopack]
link: "https://bytes.dev/archives/547"
gmail_thread: "1a28b1a8dbc4197b"
---

## Summary

The last Bytes issue of 2026 looks back at the year's winners and losers in its usual joking tone: Rust (Bun and the Copilot runtime migrated to it), Linux on the desktop, Cloudflare and TanStack on the winning side; GitHub (57 GitHub Actions outages in a year under agent-generated PR load) and "developer experience" (now outweighed by agent experience) on the losing side. The Cool Bits round-up covers TypeScript 7.1 shipping, Next.js deprecating Webpack for Turbopack, a Go vs Rust comparison, a result on deterministic dynamic hash tables, and a Lynx plus Node.js desktop framework.

## Key takeaways

- Agent-generated PR volume is now an infrastructure load problem: GitHub Actions had 57 outages in twelve months by the issue's count, and other vendors are reportedly building their own git hosting.
- TypeScript 7.1 is out of beta and shipped, and Next.js is deprecating Webpack support as it moves fully to Turbopack, so check build tooling and type-check pipelines ahead of upgrades.
- The issue's year-end thesis: Rust rewrites of JS tooling and runtimes keep accelerating because agents lower the cost of writing Rust, and "agent experience" (how easily agents work with a tool) now matters more than how nice an abstraction feels to humans.
- Cloudflare's 2026 acquisitions and hires (Astro, plus several well-known JavaScript figures) are pitched as making its platform a fuller AWS competitor for JavaScript apps.

## Links

### Cool Bits

- [Deterministic dynamic hash tables (arXiv 2612.15100)](https://arxiv.org/abs/2612.15100) — Paper by Sorrachai Yingchareonthawornchai and Goran Zuzic on the 35-year-old question of whether dynamic hash tables need randomness to keep O(1) operations. (not read: from issue text)
- [TasteLab](https://github.com/postHog/tastelab) — A local web interface and MCP server for iterating on design, motion and UI copy. (not read: from issue text)
- [PlanetScale: Go vs Rust](https://planetscale.com/blog/go-vs-rust) — An in-depth PlanetScale blog post comparing Go and Rust. (not read: from issue text)
- [WebKit features for Safari 27.3](https://webkit.org/blog/18661/webkit-features-for-safari-27-3/) — Safari 27.3 release notes, including a new adaptive dark mode. (not read: from issue text)
- [Announcing TanStack Hotkeys v1](https://tanstack.com/blog/announcing-tanstack-hotkeys-v1) — TanStack's keyboard shortcut library reaches 1.0. (not read: from issue text)
- [Announcing TypeScript 7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/) — TypeScript 7.1 leaves beta and ships. (not read: from issue text)
- [Lynxtron](https://lynxjs.org/next/blog/lynxtron) — The Lynx team's framework for desktop apps that combines Lynx with Node.js, an Electron alternative. (not read: from issue text)
- [The chonky SDK](https://jo3-l.dev/posts/chonky-sdk/) — A developer's complaint that adopting Anthropic's SDK left them with a 100 MB binary and slow builds. (not read: from issue text)
- [Next.js: Deprecating Webpack support as Next.js moves to Turbopack](https://nextjs.org/blog/deprecating-webpack-support-as-nextjs-moves-to-turbopack) — Next.js announces the deprecation of its Webpack integration in favour of Turbopack. (not read: from issue text)

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — TypeScript 7.1 is out of beta and shipped. · area: build-tooling
- [next](https://www.npmjs.com/package/next) — Next.js is deprecating Webpack support in favour of Turbopack. · area: web-frameworks
- [Turbopack](https://turbo.build/pack) — Rust-based bundler that becomes the only bundler for Next.js. · area: build-tooling
- [webpack](https://www.npmjs.com/package/webpack) — JavaScript bundler losing its Next.js integration. · area: build-tooling
- [TanStack Hotkeys](https://tanstack.com/blog/announcing-tanstack-hotkeys-v1) — Keyboard shortcut library from TanStack, now at v1.0. · area: frontend-ui
- [TasteLab](https://github.com/postHog/tastelab) — Local web UI and MCP server for iterating on design, motion and UI copy. · area: ai-llm
- [Lynxtron](https://lynxjs.org/next/blog/lynxtron) — Desktop app framework pairing Lynx with Node.js. · area: frontend-ui
- [Bun](https://www.npmjs.com/package/bun) — JavaScript runtime the issue lists among 2026's migrations to Rust. · area: runtime

## Worth learning next

- Try a TypeScript 7.x upgrade on a Node.js service and measure type-check time in CI.
- How GitHub Actions reliability affects your deploy pipeline: self-hosted runners or fallback CI for critical releases.

## Source

- Issue on the web: https://bytes.dev/archives/547
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28b1a8dbc4197b)
