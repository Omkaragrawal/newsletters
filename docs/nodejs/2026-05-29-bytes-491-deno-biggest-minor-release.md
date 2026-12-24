---
title: "Bytes: Deno's biggest minor release ever"
source: "Bytes"
date: 2026-05-29
topic: nodejs
tags: [deno, node-compatibility, npm, coding-agents, git-hooks]
link: "https://bytes.dev/archives/491"
gmail_thread: "19e753d374a79827"
---

## Summary

Bytes #491 leads with Deno 2.8, which the Deno team calls its biggest minor release. Most of it is about compatibility: Deno now passes 76% of Node's own test suite (up from 42%), supports Node's `registerHooks` for custom module loading, adds browser APIs such as OffscreenCanvas and the Geometry Interfaces, and improves npm workspaces, package auditing and `deno install` defaulting bare names to npm. It also adds six subcommands and makes TypeScript 6 the default compiler. Cool Bits covers Armin Ronacher on calling agents "clankers", Nolan Lawson on using AI to write better code slowly, Evil Martians on replacing AGENTS.md rules with hooks, Callstack's React Native coding model, Astro 6.4's Rust markdown pipeline and a build-your-own key-value database guide.

## Key takeaways

- Deno's strategy has shifted from replacing npm to fixing it: 76% of Node's test suite passing, `registerHooks` support and npm-by-default installs make it closer to a drop-in Node replacement, so testing an existing Node service on Deno is now more realistic.
- Instead of writing "always run lint before committing" in AGENTS.md (which agents forget and which costs tokens every session), enforce it with git or agent hooks and a staged-files runner such as nano-staged, so the tool runs whether or not the agent remembers.
- AI can be used to raise code quality rather than volume: slow down, review and iterate with it, instead of using it to ship more code faster.

## Links

### The main thing

- [Deno 2.8](https://deno.com/blog/v2.8) — Release post: Node compatibility work, Web API additions, npm workspace and audit improvements, TypeScript 6 default and new subcommands. (not read: fetch limit)
- [Node test suite viewer](https://node-test-viewer.deno.dev/) — Deno's dashboard of which Node.js tests pass on Deno. (not read: fetch limit)
- [Deno Web Platform APIs: Geometry Interfaces](https://docs.deno.com/runtime/reference/web_platform_apis/#geometry-interfaces) — Docs for the DOMMatrix/DOMPoint-style geometry APIs now in Deno. (not read: fetch limit)
- [Ryan Dahl's post on X](https://x.com/rough__sea/status/2059663015402950761) — The joke the lead opens with. (not read: failed)

### Cool bits

- [Clankers (Armin Ronacher)](https://lucumr.pocoo.org/2026/5/26/clankers/) — Ronacher argues for a distinct, slightly derogatory word for coding agents. (not read: fetch limit)
- [Using AI to write better code more slowly (Nolan Lawson)](https://nolanlawson.com/2026/05/25/using-ai-to-write-better-code-more-slowly/) — The case that LLMs can improve code quality if used deliberately rather than as slop generators. (not read: fetch limit)
- [Foldkit](https://foldkit.dev/) — A front-end framework combining the Elm architecture with Effect and TypeScript, pitched as "the front end framework for correctness". (not read: fetch limit)
- [Introducing Apex, a fast specialised model for React Native (Callstack)](https://www.callstack.com/blog/introducing-apex-a-fast-specialized-model-for-react-native) — A coding model tuned on React Native conventions and cross-platform details. (not read: fetch limit)
- [Stop writing rules in AGENTS.md: use agent hooks and nano-staged instead (Evil Martians)](https://evilmartians.com/chronicles/stop-writing-rules-in-agents-md-use-agent-hooks-and-nano-staged-instead) — Andrey Sitnik on enforcing pre-commit checks with hooks instead of spending tokens teaching the agent. (not read: fetch limit)
- [Navigating the age-old problem of checkmarks in UI with progressive enhancement (Piccalilli)](https://piccalil.li/blog/navigating-the-age-old-problem-of-checkmarks-in-ui-with-progressive-enhancement/) — Styling checkbox ticks accessibly. (not read: fetch limit)
- [Astro 6.4](https://astro.build/blog/astro-640/) — Release with a markdown processor rewritten in Rust. (not read: fetch limit)
- [Build your own database (Nanda Syahrasyad)](https://www.nan.fyi/database) — An interactive step-by-step guide to building a key-value database from scratch. (not read: fetch limit)
- React Aria 1.18.0 adds multi-date selection to Calendar and easier Slider styling; the issue gives no link.

## Packages and tools

- [Deno](https://github.com/denoland/deno) — JavaScript/TypeScript runtime; 2.8 passes 76% of Node's tests, adds `registerHooks`, OffscreenCanvas, Geometry Interfaces, npm workspace and audit improvements, TypeScript 6 default. · area: runtime
- [nano-staged](https://www.npmjs.com/package/nano-staged) — Tiny runner for commands on git-staged files, suggested for agent-proof pre-commit checks. · area: build-tooling
- [react-aria](https://www.npmjs.com/package/react-aria) — Adobe's accessible React primitives; 1.18.0 adds multiple date selection and Slider styling updates. · area: frontend-ui
- [Foldkit](https://foldkit.dev/) — Elm-architecture front-end framework built on Effect and TypeScript. · area: frontend-ui
- [Astro](https://www.npmjs.com/package/astro) — Content-site framework; 6.4 moves markdown processing to Rust. · area: frontend-ui
- [Apex](https://www.callstack.com/blog/introducing-apex-a-fast-specialized-model-for-react-native) — Callstack's specialised coding model for React Native. · area: ai-llm

## Worth learning next

- Running an existing Express or Fastify service under Deno 2.8 to see which Node APIs still break.
- Node's module customisation hooks (`module.registerHooks`) and what they enable for loaders and mocking.
- Enforcing lint, format and tests with git hooks so coding agents can't skip them.

## Source

- Issue on the web: https://bytes.dev/archives/491
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e753d374a79827)
