---
title: "Bytes: Practice safe npx with Deno"
source: "Bytes"
date: 2026-01-15
topic: nodejs
tags: [deno, supply-chain-security, npm, ai-coding, garbage-collection, zig]
link: "https://bytes.dev/archives/454"
gmail_thread: "19bbe6b7791a0ec7"
---

## Summary

Bytes #454 leads with `dx`, the npx equivalent shipped in Deno 2.6: it runs package binaries from npm or JSR without a global install, but asks before downloading a package, asks again before running lifecycle scripts, refuses local files and surfaces permissions explicitly. The issue also notes ui.dev merging into Fireship. Cool Bits cover the Astro 6 beta, antirez urging developers not to fall into anti-AI hype, CodeRabbit's report that AI-authored PRs carry about 1.7x more issues, a Rust GC-handle variance essay from the Nova JS engine, nested `contrast-color()` focus rings, Addy Osmani's advice for the next two years of software engineering and Lightpanda rewriting its DOM in Zig.

## Key takeaways

- Deno 2.6 `dx` adds a confirmation step before downloading and before lifecycle scripts run, which closes the most common npx supply-chain hole; it still defaults to all permissions unless you pass permission flags.
- Deno 2.6 also brought `deno audit` for known-vulnerable dependencies, `deno approve-scripts` for lifecycle scripts, `--ignore-read`/`--ignore-env` and experimental `tsgo` type checking.
- CodeRabbit's study of 470 PRs found AI co-authored PRs averaged 10.83 issues vs 6.45 for human-only ones: logic errors 75% more common, readability issues over 3x, security issues up to 2.74x and excessive I/O about 8x.
- Astro 6 runs the dev server in the production runtime (including workerd for Cloudflare Workers), makes live content collections and CSP stable, and requires Node 22+ and Zod 4.
- Senior engineers' edge is shifting to quality, mentoring, architecture and oversight of AI-driven work (Osmani); juniors need AI fluency plus fundamentals and proof they understand what they ship.

## Links

### The Main Thing

- [Deno 2.6](https://deno.com/blog/v2.6) — Release post: `dx` for running npm/JSR binaries with download and lifecycle-script prompts, finer permissions, `tsgo` type checking, `deno audit`, Wasm source phase imports, `--require` for CommonJS preloading and `deno approve-scripts`.

### Cool Bits

- [Code is clay](https://campedersen.com/code-is-clay) — Code and clay are both malleable and break often, so hold implementations loosely; as AI automates routine code, the human craft shifts to unusual, creative ideas.
- [Astro 6.0 beta](https://astro.build/blog/astro-6-beta/) — Redesigned dev server that matches the production runtime, stable live content collections and CSP, and breaking changes such as Node 22+ and Zod 4.
- [Don't fall into the anti-AI hype](https://antirez.com/news/158) — Redis creator antirez says recent LLMs can finish large subtasks and medium projects, so refusing them won't protect careers; test them seriously and use them to multiply output, while staying worried about jobs and concentration of power.
- [State of AI vs human code generation report](https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report) — Analysis of 320 AI co-authored and 150 human-only open-source PRs showing about 1.7x more issues in AI PRs, broken down by logic, readability, security, I/O and formatting.
- [Garbage collection is contrarian](https://trynova.dev/blog/garbage-collection-is-contrarian) — Nova's author argues GC handles in Rust are lifetime-contravariant, which could remove about 800 manual bind/unbind calls, but the idea is unsound without runtime checks or new language features.
- [Nested contrast-color() focus rings](https://daverupert.com/2026/01/nested-contrast-color-focus-rings/) — Nesting `contrast-color()` to derive inner and outer focus-ring colours from one background token, concluding that `color-scheme` with `light-dark()` is simpler today.
- [Harrison Chase on observability for agent-written code](https://x.com/hwchase17/status/2010044779225329688) — A post arguing that good observability is essential to understand code and actions produced by AI agents (not read: failed).
- [Navigating the next two years of software engineering](https://addyosmani.com/blog/next-two-years/) — Juniors should pair AI fluency with fundamentals and a portfolio; seniors should protect quality, mentor and move toward architecture and oversight of AI work; everyone keeps learning and stays sceptical of AI output.
- [Migrating our DOM to Zig](https://lightpanda.io/blog/posts/migrating-our-dom-to-zig) — Lightpanda replaced LibDOM with its own Zig DOM ("zigdom") to remove friction between V8, Zig and LibDOM around events, Custom Elements, Shadow DOM and memory, adopting html5ever for parsing and V8 snapshots for faster startup.

## Packages and tools

- [Deno](https://deno.com/) — JavaScript/TypeScript runtime; 2.6 adds `dx`, `deno audit` and `deno approve-scripts` · area: runtime
- [Astro](https://astro.build/) — Content-focused web framework; 6.0 beta with production-matching dev server and stable CSP · area: frontend-ui
- [CodeRabbit](https://www.coderabbit.ai/) — AI code review service; published the AI vs human PR quality report · area: ai-llm
- [Nova](https://trynova.dev) — JavaScript engine written in Rust, whose GC handle design the essay discusses · area: runtime
- [Lightpanda](https://lightpanda.io/) — Headless browser written in Zig, now with its own DOM implementation · area: testing

## Worth learning next

- Hardening `npx`/`npm exec` in Node.js projects: `--ignore-scripts`, lockfile-only installs and npm's allow-list for lifecycle scripts.
- Review checklists that target the categories where AI PRs fail most (logic errors, excessive I/O, security).

## Source

- Issue on the web: https://bytes.dev/archives/454
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bbe6b7791a0ec7)
