---
title: "Why Is Vite Creator Evan You Sounding the Alarm on AI Forks?"
source: "Last Week in Plain English"
date: 2026-09-29
topic: nodejs
tags: [vite, open-source, tc39, typescript-tooling, npm]
link: "https://ipenewsletter.substack.com/p/why-is-vite-creator-evan-you-sounding"
gmail_thread: "1a0ec81a4e256423"
---

## Summary

A weekly JS/AI news issue on how cheap AI-written code changes open source. Lovable built OJ, a Rust replacement for Vite's dev server, to cut memory and startup time across about a million sandboxes a day; Evan You pushed back on the benchmark but worried about a future of private "slop forks" that stop sharing maintenance upstream. Gravity Linux used agents to build an Apple M4 GPU driver in a month, but provenance and upstream acceptance became the hard part. TC39's meeting discusses its AI policy while Iterator join/includes/chunking seek Stage 4. An "AI trust audit" checks what models recommend for building and publishing a TypeScript library. Includes a sponsor block.

## Key takeaways

- For a new TypeScript library, tsup is no longer maintained and points to tsdown; most models still recommended tsup.
- Prefer npm trusted publishing (short-lived OIDC credentials from CI with automatic provenance) over long-lived tokens or the older `--provenance` flag alone.
- Before publishing, install your own packed tarball as a consumer would to catch broken exports, missing files or dependency mistakes that in-repo tests miss.
- Node can run TypeScript natively and has a stable built-in test runner, so a library may not need extra test tooling.
- Private rewrites of shared projects lose the main benefit of upstream contribution: shared maintenance and security fixes.
- RAG answers can vary a lot across repeated runs because retrieval, query expansion and selection are separate stages; measure trends, not one answer.

## Links

- Lovable replaced its Vite dev server with Rust — OJ and the startup/memory claims (not read: from issue text).
- Gravity Linux built an Apple M4 GPU driver in a month with AI — and the provenance process it needed (not read: from issue text).
- TC39 116th meeting agenda — AI policy discussion and Iterator proposals moving to Stage 4 (not read: from issue text).
- Node.js adds native `debounce()` and `throttle()` to `node:util` (not read: from issue text).
- LLM tokenization deep dive — why models struggle with reversing strings, arithmetic and trailing whitespace (not read: from issue text).
- [Why Is Vite Creator Evan You Sounding the Alarm on AI Forks?](https://ipenewsletter.substack.com/p/why-is-vite-creator-evan-you-sounding) — the issue itself; article links were tracking redirects that could not be resolved.

## Packages and tools

- [tsdown](https://tsdown.dev/) — Rolldown-based bundler for TypeScript libraries, the recommended successor to tsup. · area: build-tooling
- [Vitest](https://vitest.dev/) — Vite-native test runner that all audited models suggested. · area: testing
- [Vite](https://vite.dev/) — Frontend build tool and dev server at the centre of the fork debate. · area: build-tooling

## Worth learning next

- Setting up npm trusted publishing from GitHub Actions.
- Package `exports` maps and dual ESM/CJS publishing.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/why-is-vite-creator-evan-you-sounding
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ec81a4e256423)
