---
title: "Bytes: Elm architecture makes a comeback"
source: "Bytes"
date: 2026-12-02
topic: nodejs
tags: [typescript, functional-programming, rust, mcp, property-based-testing, digest]
link: "https://bytes.dev/archives/542"
gmail_thread: "1a2337926eb18602"
---

## Summary

Bytes #542 leads with Effect UI, the Effect team's TypeScript UI library built on the Elm Architecture (model, view, update via messages), with a shared data cache and browser-free "play" tests. Cool Bits include Anthropic moving its Messages API from Python to Rust with Claude's help, Datadog's agent-oriented property-based testing library, Socket's function-level reachability for Rust, Atlassian's design notes for its Jira MCP server, and Laravel going multi-framework with Rust. The Spot the Bug is a JavaScript strict-mode gotcha.

## Key takeaways

- Anthropic's Python→Rust rewrite of the Messages API was verified by shadowing live traffic against the Python version as the reference; it cut CPU per request ~70%, memory >80% and median time-to-first-token ~20%.
- Design MCP servers around user jobs, not one tool per REST endpoint: Atlassian's Jira server loads 6 core tools up front and defers 46 behind discovery tools, down from ~15k tokens of tool definitions.
- Return agent-actionable errors and measure success by the end state in the system, not by what the agent claims.
- A function with default (or destructured/rest) parameters cannot contain a `"use strict"` directive: it's a SyntaxError before anything runs; initialise defaults inside the body instead.
- Reachability analysis cuts vulnerability noise: Socket traces calls through dependencies, generated code and std to see if a flagged function can actually run.
- Effect UI's appeal is typed errors, concurrency and dependencies (Effect's server-side strengths) carried into UI components, with tests that run real commands against in-memory layers and a test clock.

## Links

### The main thing

- [Effect UI](https://ui.effect.website/) — Effect-based library using the Elm Architecture for web, terminal and native apps: self-contained components with state, messages, update and view, one shared query cache, and browser-free play, story and scene tests.

### Cool bits

- [Migrating the Messages API to Rust](https://www.anthropic.com/research/migrating-api-to-rust) — Claude wrote the new Rust request path; shadow traffic against the production Python API exposed divergences that agent teams investigated, giving large CPU, memory and latency savings with no downtime.
- [Ephyra](https://github.com/datadog-labs/ephyra) — Datadog's Rust property-based testing library where coding agents write generators and rewrite them, guided by coverage, to reach unexercised code.
- [We Must Pace the Frontier, Part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) — Dario Amodei's follow-up essay on AI policy and frontier pacing (not read: from issue text).
- [AI is smarter than me](https://geohot.github.io/blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html) — George Hotz's personal post on AI surpassing him (not read: from issue text).
- [Function-level reachability for Rust](https://socket.dev/blog/rust-function-level-reachability) — Traces execution from app code through dependencies, generated code and std to vulnerable functions, accounting for features and target; one-line changes can make a CVE unreachable; ~99.6% of observed functions identified.
- [Jira: depth on demand](https://www.atlassian.com/blog/how-we-build/jira-depth-on-demand) — Atlassian built the Jira MCP server around jobs instead of ~725 REST operations, with deferred tools grouped by risk, clear "when to use" descriptions and fix-it errors.
- [ROFL design system for agents](https://www.kirupa.com/design/introduction.htm) — Kirupa's design system that guides agents producing educational content (not read: from issue text).
- [Ergo](https://huggingface.co/Amazon-FMR/Ergo) — Amazon open-weight model specialised in writing PR/FAQ documents (not read: from issue text).
- [Laravel, Rust and Laravel Cloud for every framework](https://laravel.com/blog/laravel-rust-and-laravel-cloud-for-every-framework) — Laravel's announcement of a Rust-based version and broader Cloud support (not read: from issue text).

## Packages and tools

- [Effect UI](https://ui.effect.website/) — Elm-architecture UI library on Effect with shared query cache and browser-free tests · area: frontend-ui
- [effect](https://www.npmjs.com/package/effect) — TypeScript library modelling errors, concurrency and dependencies as typed values · area: utilities
- [Ephyra](https://github.com/datadog-labs/ephyra) — Agent-driven, coverage-guided property-based testing in Rust · area: testing
- [Socket](https://socket.dev/) — Supply-chain security scanner, now with function-level reachability for Rust · area: security
- [Atlassian Jira MCP server](https://www.atlassian.com/blog/how-we-build/jira-depth-on-demand) — Job-oriented MCP server for Jira with deferred tool loading · area: ai-llm
- [Laravel](https://laravel.com/) — PHP web framework, adding a Rust-based version · area: web-frameworks

## Worth learning next

- Shadow-traffic verification for rewrites of a hot Node.js service path.
- MCP tool design: deferred tool loading and job-shaped tools to cut context cost.

## Source

- Issue on the web: https://bytes.dev/archives/542
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2337926eb18602)
