---
title: "Bytes #452: The fate of React"
source: "Bytes"
date: 2026-01-07
topic: nodejs
tags: [react, trpc, data-fetching, typescript, coding-agents, weekly-digest]
link: "https://bytes.dev/archives/452"
gmail_thread: "19b98ef67c12138f"
---

## Summary

Bytes #452 leads with fate, an alpha data client for React and tRPC from Christoph Nakazawa (original React/Relay team, creator of Jest, Metro and Yarn) that brings Relay-style co-located data requirements, data masking and a normalized cache to plain TypeScript without GraphQL. The tip covers Chrome DevTools console shortcuts (`$`, `$$`, `$0`, `$_`, `$x`). Cool Bits include how Twitch keeps lint exceptions in a million-line TypeScript monolith visible with lint snapshots, why some developers get far more out of coding agents, the "industrialisation" of software, a catalogue of agentic patterns, Addy Osmani's 21 lessons and Andy Pavlo's 2025 database review. Sponsored items are left out.

## Key takeaways

- fate's model: each component declares a "view" selecting exactly the fields it needs, `useRequest` composes the views on a screen into one batched request (no waterfalls), data masking hides fields a component didn't select, and actions apply optimistic updates with automatic rollback over a normalized ID-and-type cache. It plugs into an existing tRPC API by adding `byId` and `list` queries.
- Twitch's lint snapshot trick: run ESLint with disable comments ignored, write all violations (without line numbers) to a snapshot file owned by the core team in CODEOWNERS, so any new or moved exception gets reviewed without blocking developers.
- Coding agents reward people who make implicit knowledge explicit: constraints, curated context, verifiable checks (tests as oracles) and small incremental steps; experienced engineers benefit most because they already carry the unwritten spec.
- Industrialised, cheap software creates a maintenance problem: more disposable code means more dependencies, security exposure and tech debt to own.
- DevTools console: `$()` is `querySelector`, `$$()` is `querySelectorAll`, `$0`-`$4` are the last selected elements, `$_` is the last result, `$x()` runs XPath.

## Links

### The main thing

- [fate](https://fate.technology/) — Home page: "a modern data client for the web".
- [Introducing fate](https://fate.technology/posts/introducing-fate) — Explains views, `useRequest`, `list` queries, data masking, actions with optimistic updates and the normalized cache, and how to adopt it incrementally on tRPC without GraphQL.

### Cool bits

- [Seven ways (Sunil Pai)](https://sunilpai.dev/posts/seven-ways/) — Maps Steven Johnson's seven patterns of innovation onto working with agents: small steps, curated context, persistent hypotheses, feeding real anomalies, tests as steering, reuse and extracting primitives.
- [21 Lessons from 14 Years at Google](https://addyosmani.com/blog/21-lessons/) — Start from user problems, aim for alignment not winning, favour clarity over cleverness, delete work before adding complexity, ship early.
- [Tahoe icons](https://tonsky.me/blog/tahoe-icons/) — Nikita Prokopov argues macOS Tahoe's menu icons defeat their purpose: one on every item, inconsistent across apps, reused for different actions, too small and detailed, against Apple's own 1992 guidelines.
- [Web development is fun again](https://ma.ttias.be/web-development-is-fun-again/) — AI tools let one person cover the whole stack again and make building enjoyable.
- [Repogrep](https://app.ami.dev/repogrep) — Aiden Bai's AI agent that searches across any public GitHub repository. (not read: failed)
- [Lint snapshots at Twitch](https://www.joshribakoff.com/blog/lint-snapshots/) — How a 300-developer, million-line TypeScript monolith made lint exceptions visible and reviewable through a CODEOWNERS-owned snapshot file.
- [The rise of industrial software](https://chrisloy.dev/post/2025/12/30/the-rise-of-industrial-software) — AI coding industrialises software into cheap, disposable output; by Jevons paradox there will be much more of it, and maintaining it becomes the hard problem.
- [Awesome Agentic Patterns](https://github.com/nibzard/awesome-agentic-patterns) — Curated catalogue of production agent patterns in eight groups: context and memory, feedback loops, learning, orchestration, reliability and evals, security, tool use, and UX.
- [Databases in 2025: A Year in Review](https://www.cs.cmu.edu/~pavlo/blog/2026/01/2025-databases-retrospective.html) — Postgres acquisitions and sharding projects, MCP servers everywhere, and vendor consolidation.

## Packages and tools

- [fate](https://fate.technology/) — Alpha React data client over tRPC with views, data masking, normalized cache and optimistic actions. · area: frontend-ui
- [tRPC](https://www.npmjs.com/package/@trpc/server) — End-to-end type-safe RPC for TypeScript APIs, the transport fate builds on. · area: http-networking
- [Relay](https://relay.dev) — Meta's GraphQL client whose ideas fate borrows. · area: frontend-ui
- [ESLint](https://www.npmjs.com/package/eslint) — Linter used for Twitch's snapshot workflow. · area: build-tooling
- [Chrome DevTools](https://developer.chrome.com/docs/devtools) — Browser devtools with `$`-prefixed console helpers. · area: frontend-ui

## Worth learning next

- Compare fate's view composition with what you do today for tRPC or REST endpoints that cause request waterfalls.
- Try a lint-snapshot file in a Node.js monorepo to track `eslint-disable` growth in code review.

## Source

- Issue on the web: https://bytes.dev/archives/452
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b98ef67c12138f)
