---
title: "Bytes #535: The CSS ballot for Interop 2027"
source: "Bytes"
date: 2026-11-03
topic: nodejs
tags: [bytes, javascript-ecosystem, postgres, coding-agents]
link: "https://bytes.dev/archives/535"
gmail_thread: "1a1a2aaa4a0638bd"
---

## Summary

The lead story explains Interop, the joint browser-vendor effort that ships new HTML, CSS and JavaScript features across all major browsers within months, and lists the CSS features Bytes wants prioritized for Interop 2027. The rest is a roundup of JavaScript-ecosystem and tooling links, including Postgres 19's REPACK for table bloat and OpenAI's custom Git backend. Most items are frontend-focused, so the backend relevance is limited.

## Key takeaways

- Interop got :has(), container queries and subgrid into every major browser within a year of being picked in 2023.
- Wishlist: interpolate-size/calc-size() for animating to height: auto, a real line-clamp property, and transitionable display/content-visibility for exit animations without JavaScript.
- Postgres 19 adds REPACK, a built-in way to clean up table bloat.
- OpenAI published a deep dive on Pando, its own Git backend built to scale source control.
- Tooling links: a CLI + Chrome DevTools Protocol skill for coding agents, an experimental library for building inference engines (resin), and motion's timeline sequences.

## Links

### The Main Thing

- [2027 Web Platform Feature Ranking](https://interop-rank.fxdx.dev/) — A community poll where developers ranked the candidate proposals for Interop 2027 (CSS, JavaScript, performance and new APIs); about 1,900 people took part, and the results feed into which features browsers prioritise. The poll has since closed.
- [Interop project README](https://github.com/web-platform-tests/interop/blob/main/README.md) — Explains the Interop project: browser vendors agree on a yearly set of mature web-standard features, chosen from developer pain points, and track their cross-browser progress publicly through automated web-platform-tests scores.

### Cool Bits

- [Sparks of Weight-Space Programming](https://rikiyat.github.io/blog/weight-space-programming/) — A research write-up showing frontier LLMs can read raw neural network weights to explain what a small network does, spot and fix defects in a model, and even write working networks from scratch without training.
- [resin](https://github.com/ekzhang/resin) — An experimental set of building blocks for LLM inference engines (Rust scheduler, KV cache, metrics server); the authors say they used it to build standalone engines for two open models in about 12 hours that compete with vLLM and SGLang, while warning it is not production quality.
- [Motion timeline sequences](https://motion.dev/docs/timeline-sequences) — Docs for Motion's timelines: pass an array of animations to `animate()` to play them in sequence, schedule segments with labels and offsets, nest sequences, and add, move or remove segments while the timeline is playing.
- [Skullet](https://skullet.lochie.me/) — A library that renders your real component with sample data invisibly, measures it, and generates a matching skeleton loading state, so you avoid hand-drawn placeholders and layout shift.
- [react-resizable-panels Workspace](https://react-resizable-panels.vercel.app/examples/workspace) — Docs for the new Workspace component, which gives IDE-style layouts: drag tabs to move or split tabsets, keep tab state while moving, and save or restore the layout through a serialisable model and an imperative API.
- [Postgres 19 REPACK: built-in online table bloat cleanup](https://www.snowflake.com/en/blog/engineering/postgres-19-repack-table-bloat/) — Walks through the new REPACK command, which rebuilds bloated tables (optionally CONCURRENTLY, or reordered by an index) without the long locks of VACUUM FULL or the extension pg_repack; it shows how to measure bloat with pg_stat_user_tables and suggests acting above roughly 50% bloat.
- [Scaling Git at OpenAI](https://openai.com/index/scaling-git-at-openai/) — How OpenAI built Pando, a Git-compatible backend for a monorepo flooded with Codex pushes; it handles many concurrent writers with causal consistency and packfile reuse, cutting push latency about 5x and serving close to a petabyte of Git data a day.
- [What's new in Astro, October 2026](https://astro.build/blog/whats-new-october-2026/) — Monthly Astro roundup: Astro 7.4 adds a `--timings` flag for profiling builds and experimental prerender and redirect features, plus showcase sites, new themes and community tutorials.
- [faster-chrome-devtools-skill](https://github.com/zeke/faster-chrome-devtools-skill) — An agent skill plus a dependency-free Node.js CLI that drives Chrome directly over the Chrome DevTools Protocol, with a background daemon to keep the connection open and support for remote browsers with human hand-off.

## Packages and tools

- [resin](https://github.com/ekzhang/resin) — Experimental Rust building blocks for LLM inference engines (scheduler, KV cache, Prometheus metrics, speculative decoding). · area: ai-llm
- [motion](https://www.npmjs.com/package/motion) — JavaScript and React animation library; adds timeline sequences for GSAP-style orchestration of complex animations. · area: frontend-ui
- [skullet](https://www.npmjs.com/package/skullet) — Generates skeleton loading UIs automatically by measuring your real components. · area: frontend-ui
- [react-resizable-panels](https://www.npmjs.com/package/react-resizable-panels) — Resizable panel layouts for React; new Workspace component for draggable, splittable tabsets. · area: frontend-ui
- [PostgreSQL](https://www.postgresql.org/) — Relational database; version 19 adds REPACK for online table bloat cleanup. · area: databases-orms
- [pg_repack](https://github.com/reorg/pg_repack) — Postgres extension for removing bloat with minimal locking, which the new built-in REPACK largely replaces. · area: databases-orms
- [faster-chrome-devtools-skill](https://github.com/zeke/faster-chrome-devtools-skill) — Agent skill and Node.js CLI to control Chrome through the DevTools Protocol. · area: ai-llm
- [astro](https://www.npmjs.com/package/astro) — Content-focused web framework; 7.4 adds build timings and experimental prerender and redirect options. · area: web-frameworks

## Worth learning next

- Postgres table bloat, VACUUM and REPACK for high-churn tables behind Node.js services.
- How large monorepos scale Git for many concurrent agent-generated PRs.

## Source

- Issue on the web: https://bytes.dev/archives/535
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a2aaa4a0638bd)
