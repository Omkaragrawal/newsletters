---
title: "Bytes #544: Leanning In"
source: "Bytes"
date: 2026-12-10
topic: nodejs
tags: [bytes, formal-verification, lean, ci, javascript-ecosystem]
link: "https://bytes.dev/archives/544"
gmail_thread: "1a25cebcd661ec8b"
---

## Summary
The lead story is a light-hearted explainer of why formal verification with the Lean proof assistant is moving into web-dev circles. Lean works like a type checker for proofs: the statement to prove is a type, and the proof term must match it. Several well-known JS developers are now experimenting in this space. The "Cool Bits" round-up links to making a CI pipeline 3x faster, Shopify migrating its storefront renderer from Ruby to Rust, Hono 5's "agent-first" release, the Cloudflare CLI reaching GA, and a multi-model coding-agent harness claiming similar results at a third of the cost.

## Key takeaways
- Formal proofs (Lean) build on facts verified step by step, and the kernel checks a proof the way a compiler checks types. Expect more JS tooling experiments with provable correctness.
- Formal verification pairs naturally with AI-written code, since the checker gives independent evidence of correctness.
- Large rewrites to faster languages (Ruby to Rust for a storefront renderer) are increasingly done with heavy agent assistance.
- Multi-model harnesses that route subtasks to cheaper models are a practical cost lever for coding agents.
- Hono 5 is ESM only and needs Node.js 22.12+; runtime adapters move to separate `@hono/*` packages and v4 signed cookies fail verification, so read the migration guide before upgrading.
- The Cloudflare CLI going GA gives agents scripted access to the whole platform, so scope credentials carefully.

## Links

### The Main Thing

- [Formally detecting logical errors in US law](https://lexifina.com/blog/logical-errors-in-us-law) — Lexifina encoded US federal law in Lean and flagged 4,626 logic errors (2,365 confirmed on a second reading), such as conflicting or circular definitions and references that point at the wrong section, mostly introduced by amendments; it also "lints" a bill before Congress and re-checks it after revisions.
- [slean](https://github.com/vjeux/slean) — Vjeux's experimental Lean 4 implementation in Rust, aiming at much faster Lean builds through a shared knowledge database, a resident incremental build server and a fast kernel; the README says nothing works yet.
- [Lil Pump on Lean](https://x.com/lilpump/status/2130227886078689765) — A viral post from the rapper riffing on the Lean proof language, which Bytes uses as proof that formal verification has gone mainstream.

### Cool Bits

- [How we made our CI 3x faster](https://glass.ramp.com/news/how-we-made-our-ci-3x-faster) — Ramp cut a full CI build from six minutes to 1 min 50 s by moving formatting, linting, type checking and tests onto Bun, then parallelising independent steps and balancing test files across machines by recorded duration, without retries or skipped tests.
- [Hono v5.0.0 release](https://github.com/honojs/hono/releases/tag/v5.0.0) — Hono 5 halves the package size by going ESM-only (Node.js 22.12+), moving runtime adapters into separate `@hono/*` packages and dropping deprecated APIs; it adds `defineHandler()`, JSX Signals and Hono CLI 1.0, which lets agents test an app without starting a server. Breaking changes include `c.req.json()` returning `unknown` and v4 signed cookies failing verification.
- [Pull Requests: The Good Parts](https://delta.dev/blog/pull-requests-the-good-parts) — Richard Feldman describes how his team reviews, checks and merges code without opening pull requests, keeping the review discussion while agents handle conflict resolution and status reporting.
- [Shopify's 90-day Storefront Renderer rewrite in Rust](https://shopify.engineering/rust) — Shopify used a fleet of AI agents and a shared spec suite to rewrite its Ruby storefront renderer in Rust in 90 days, validated it with request mirroring, and now serves up to 80 billion requests a day with up to 3x faster loads and over 50% less CPU and memory.
- [Cloudflare CLI (cf) 1.0 is generally available](https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/) — The new `cf` CLI is now the recommended default for Cloudflare projects: more than 2,900 commands generated from the API schema, JSON output, a typed `cloudflare.config.ts`, Vite integration and a `cf migrate` command for Wrangler projects.
- [WebGPU for Two Computers](https://wcandillon.dev/articles/webgpu-for-two-computers) — A thought experiment on what GPU programming would look like if JavaScript had been born on the GPU, with closures across the CPU and GPU boundary, and a proof-of-concept TypeScript compiler (Ombre) using a `use gpu` directive.
- [Introducing CSS Hooks v4](https://nsaunders.dev/posts/css-hooks-v4/) — CSS Hooks v4 adds flags, Boolean values that pass styling state down the tree through CSS inheritance instead of React Context, plus a conflict-safe `mergeStyles`, nested conditions, `@scope` support and wider framework support.
- [Copilot Fusion: #1 among coding agents, at one-third the cost](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/) — GitHub explains Copilot Fusion, a harness that picks the model, workflow and reasoning effort for each turn of an agent task, with caching and fallbacks, topping the Artificial Analysis coding-agent index at about a third of rivals' cost.
- [Running the Rust compiler in the browser](https://lope.adebesin.com/blog/the-compiler-in-your-browser) — Explains how Panda CSS v2 ships one Rust engine twice, as a native binding and as WebAssembly, and how the browser build works with an in-memory file system and a JSON config snapshot so the playground and real builds give the same output.

## Packages and tools

- [Lean 4](https://lean-lang.org/) — Proof assistant and functional language whose kernel checks proofs the way a type checker checks types. · area: utilities
- [slean](https://github.com/vjeux/slean) — Experimental fast Lean 4 implementation written in Rust. · area: utilities
- [Bend](https://github.com/HigherOrderCO/Bend) — Massively parallel high-level language by Victor Taelin, mentioned as an earlier proof-oriented project. · area: runtime
- [hono](https://www.npmjs.com/package/hono) — Small multi-runtime web framework; v5 is ESM only (Node.js 22.12+), half the size, moves adapters to `@hono/*` packages and ships Hono CLI 1.0 for agents. · area: web-frameworks
- [Bun](https://bun.sh/) — JavaScript runtime and toolkit that Ramp moved formatting, linting, type checking and tests onto. · area: runtime
- [Cloudflare CLI (cf)](https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/) — Cloudflare's new default CLI, 1.0 GA, covering the whole API with typed config and Wrangler migration. · area: devops-infra
- [wrangler](https://www.npmjs.com/package/wrangler) — Cloudflare's previous Workers CLI, which `cf migrate` converts projects from. · area: devops-infra
- [@css-hooks/react](https://www.npmjs.com/package/@css-hooks/react) — CSS Hooks for React; v4 adds flags for passing styling state through CSS inheritance. · area: frontend-ui
- [Copilot Fusion](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/) — GitHub's multi-model coding-agent harness that routes each turn to a fitting model and effort level. · area: ai-llm
- [Panda CSS](https://panda-css.com/) — CSS-in-JS styling engine whose v2 Rust compiler also runs in the browser via WebAssembly. · area: frontend-ui

## Worth learning next
- A Lean 4 intro tutorial, to understand propositions-as-types
- CI speed-ups: test sharding, caching and remote build execution

## Source

- Issue on the web: https://bytes.dev/archives/544
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25cebcd661ec8b)
