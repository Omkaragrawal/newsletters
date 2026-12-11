---
title: "JavaScript Weekly #814: Why ESLint isn't being rewritten in Rust"
source: "JavaScript Weekly"
date: 2026-12-09
topic: nodejs
tags: [javascript-weekly, tooling, eslint, typescript, testing]
link: "https://javascriptweekly.com/issues/814"
---

## Summary
ESLint's creator explains why the project won't follow the trend of rewriting JS tooling in Rust: its plugin ecosystem and volunteer team matter more. He also shares a modernization plan (built-in TypeScript, an async core, cross-file rules). Other items: TanStack Oracles, a property-style testing approach where plain-English "laws" are checked across thousands of generated scenarios; the TypeScript 7.1 RC; TC39 Import Text reaching Stage 4; Hono 5.0; and projects closing external PRs because of opaque AI-written submissions.

## Key takeaways
- Rewriting a tool in a faster language is not automatically worth it when a JS plugin ecosystem is the main value.
- TanStack Oracles generates scenarios from written rules and has already found bugs in lru-cache. An interesting testing model for agent-written code.
- TypeScript 7.1 RC claims up to 2.2x faster type checking than 7.0 and adds an experimental WASM build.
- Import Text (Stage 4) allows importing text files as strings with { type: "text" }.
- Miro removed the last of AngularJS in 30 working days with agent help, but keeping the agents on track took a lot of work.
- ESM adoption: 47.6% of popular packages include ESM and 22% are ESM-only.

## Worth learning next
- Property-based testing in JS (fast-check) as a baseline for "laws"-style testing
- ESLint's flat config and plugin APIs ahead of the async core
