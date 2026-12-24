---
title: "Bytes: CSS-in-JS is back"
source: "Bytes"
date: 2026-08-28
topic: nodejs
tags: [bytes, css, coding-agents, pnpm, javascript-ecosystem]
link: "https://bytes.dev/archives/516"
gmail_thread: "1a0499eaaaa6211a"
---

## Summary

Bytes #516 leads with a comeback for CSS-in-JS: Linear wrote about migrating its styles to Meta's StyleX, which also revealed that Cursor is moving from Tailwind to StyleX, and the reason given is coding agents. StyleX compiles JavaScript style objects to atomic CSS at build time, and its constraints, types and deterministic merging give agents a tighter generate, check and repair loop. Cool Bits covers pnpm 12 being rewritten in Rust, Rspack 2.2, Cloudflare saving 100 TB of memory in its DNS cache, Poolside's model factory, an essay on AI coding preventing expertise, Vercel Labs' vgpu WebGPU shader library for agents, and a post arguing small models have arrived.

## Key takeaways

- Tools that constrain agents produce more consistent agent code: StyleX limits how styles are created, composed and overridden, gives typed tokens and compiler errors, and resolves conflicts per property with last-applied-wins, so agents don't reason about CSS source order or utility-class precedence.
- StyleX avoids runtime style generation by compiling style objects into atomic classes during the build, giving small bundles; the cost is yet another compiler in the toolchain.
- pnpm 12.0.0 is written in Rust: faster, with breaking changes to check before upgrading CI and lockfiles.
- Rspack 2.2 brings better performance, more supported platforms and `import.meta` improvements.
- The small-models argument: for most work people want fast, cheap and "good enough" over the strongest model.

## Links

Links in the email are ConvertKit redirects whose targets are encoded in the URL; they were decoded, not opened. The fetch budget was used up, so summaries come from the issue text. Sponsored items are left out.

### The Main Thing

- [Styling Linear for the future: StyleX](https://linear.app/now/styling-linear-for-the-future-stylex) — Linear's post on migrating its styles to StyleX, which also mentions Cursor moving from Tailwind to StyleX. (not read: fetch limit)
- [StyleX](https://stylexjs.com/) — Meta's compile-time CSS-in-JS library, announced in 2019 and open-sourced in 2023. (not read: fetch limit)
- [Lauren Tan on agents needing constraints](https://x.com/poteto/status/2091925411580232187) — Short post arguing that agents work better with constraints. (not read: failed)

### Cool Bits

- [Poolside: Introducing the model factory](https://poolside.ai/blog/introducing-the-model-factory#high-level-layout-of-the-model-factory) — Poolside describes the infrastructure it uses to train and ship models, including its Kubernetes layout. (not read: fetch limit)
- [AI coding will prevent expertise](https://larsfaye.com/articles/ai-coding-will-prevent-expertise) — Lars Faye argues that leaning on AI coding stops people from building deep expertise. (not read: fetch limit)
- [Announcing Rspack 2.2](https://rspack.rs/blog/announcing-2-2) — Release notes: performance gains, more platforms and `import.meta` improvements. (not read: fetch limit)
- [Moving Around a Grid and Respecting Boundaries](https://www.kirupa.com/data_structures_algorithms/moving_around_a_grid.htm) — Kirupa explains how to move objects around a grid while staying inside its bounds. (not read: fetch limit)
- [pnpm v12.0.0 release](https://github.com/pnpm/pnpm/releases/tag/v12.0.0) — pnpm's major release, now written in Rust, with breaking changes. (not read: fetch limit)
- [vgpu](https://vgpu.sh/) — Vercel Labs' WebGPU shader library designed for agents, written in TypeScript. (not read: fetch limit)
- [Cloudflare: DNS cache memory optimisation](https://blog.cloudflare.com/dns-cache-memory-optimization-1111) — How Cloudflare saved 100 TB of memory by optimising the DNS cache behind 1.1.1.1. (not read: fetch limit)
- [StyleX deep dive](https://flaviocopes.com/stylex/) — Flavio Copes walks through StyleX in depth. (not read: fetch limit)
- [Small models have arrived](https://calv.info/small-models-have-arrived) — Calvin French-Owen argues that small models now cover what most people want: fast, cheap and good enough. (not read: fetch limit)

## Packages and tools

- [@stylexjs/stylex](https://www.npmjs.com/package/@stylexjs/stylex) — Meta's compile-time CSS-in-JS library producing atomic CSS; adopted by Linear and Cursor. · area: frontend-ui
- [tailwindcss](https://www.npmjs.com/package/tailwindcss) — Utility-first CSS framework that Cursor is migrating away from. · area: frontend-ui
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; v12.0.0 is rewritten in Rust, with breaking changes. · area: build-tooling
- [@rspack/core](https://www.npmjs.com/package/@rspack/core) — Rust-based webpack-compatible bundler; 2.2 improves performance, platform support and `import.meta`. · area: build-tooling
- [vgpu](https://vgpu.sh/) — WebGPU shader library from Vercel Labs aimed at agents. · area: frontend-ui

## Worth learning next

- Check pnpm 12's breaking changes against Node.js monorepo CI before upgrading.
- Why compile-time constraints and typed APIs make coding-agent output more reliable, and how to apply that to backend code (strict types, schemas, lint rules).

## Source

- Issue on the web: https://bytes.dev/archives/516
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0499eaaaa6211a)
