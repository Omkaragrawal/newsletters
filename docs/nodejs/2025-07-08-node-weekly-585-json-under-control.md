---
title: "Node Weekly #585: A way to get your JSON under control"
source: "Node Weekly"
date: 2025-07-08
topic: nodejs
tags: [node-weekly, json, worker-threads, api-testing, nodejs-docs]
link: "https://nodeweekly.com/issues/585"
gmail_thread: "197eaa391b252dfb"
---

## Summary

The lead item is jsonrepair, a library and CLI that fixes malformed JSON such as LLM output, alongside a write-up on emoji-safe string truncation that replaces `slice` with code-point-aware handling. The issue also previews a redesign of Node's API docs, compares data egress costs across hosts, and rounds up tools like Bruno, Poolifier 5.0 (abortable worker-pool tasks), grammY and 0x 6.0 flamegraph profiling.

## Key takeaways

- `String.prototype.slice` works on UTF-16 code units, so truncating user text can split emoji; spreading the string into code points (or using `Intl.Segmenter`) avoids broken characters.
- jsonrepair can recover broken JSON from LLMs or non-compliant systems, as a library, CLI or online tool.
- Node's API docs are getting a new design and build pipeline built on the `api-docs-tooling` project.
- Poolifier 5.0 adds abortable tasks to its `worker_threads`/`cluster` pool; 0x 6.0 makes one-command flamegraphs for Node processes.
- Babel 7.28 supports native TypeScript config files on Node 24+, explicit resource management and a CommonJS `sourceType`.
- Deno 2.4 brings back `deno bundle` and improves Node globals and API compatibility; Rspack 1.4 can run in the browser via WebAssembly.

## Links

- [jsonrepair](https://github.com/josdejong/jsonrepair) — Library and CLI that repairs invalid JSON documents, for example from LLMs or non-compliant software. (summary from the issue)
- [jsonrepair online demo](https://josdejong.github.io/jsonrepair/) — Browser version of the repair tool. (summary from the issue)
- [Codepoint-Safe Truncation: Fixing Emoji Slicing in Node](https://attio.com/engineering/blog/javascript-string-slice-considered-harmful) — How a CSV importer broke on emoji and was fixed by truncating on code points instead of using `slice`. (summary from the issue)

### In brief

- [Node.js API docs](https://nodejs.org/api/) — The Node team is reworking the design and build process of the API reference. (summary from the issue)
- [api-docs-tooling](https://github.com/nodejs/api-docs-tooling) — The new tooling behind the API docs revamp. (summary from the issue)
- [api-docs-tooling PR #285](https://github.com/nodejs/api-docs-tooling/pull/285) — The pull request to follow for the docs redesign. (summary from the issue)
- [A comparison of data egress costs](https://getdeploying.com/reference/data-egress) — Compares egress pricing across about 40 providers such as Vercel, AWS, Fly and Linode. (summary from the issue)
- [Scalable file structure for unopinionated Node apps](https://www.reddit.com/r/node/comments/1lstbp1/best_scalable_file_structure_for_unopinionated/) — A /r/node discussion on how to lay out Node app files. (summary from the issue)

### Articles and videos

- [How to Build Your Own Color Search Engine](https://lui.ie/guides/semantic-search-colors) — Walkthrough of an AI-powered, semantic colour suggestion tool. (summary from the issue)
- [Color Genie demo](https://brandmint.ai/color-genie) — The live version of the colour search tool from the article. (summary from the issue)
- [How to Build Your First MCP Server](https://www.youtube.com/watch?v=egVm_z1nnnQ) — Video building an MCP server that connects AI assistants to live weather data. (summary from the issue)
- [What's the Difference Between Ordinary Functions and Arrow Functions?](https://jrsinclair.com/articles/2025/whats-the-difference-between-named-functions-and-arrow-functions/) — Compares named functions and arrow functions in JavaScript. (summary from the issue)
- [Am I Online?](https://antonz.org/is-online/) — How to check whether an app really has connectivity by requesting a special Google URL. (summary from the issue)

### Code and tools

- [Bruno](https://github.com/usebruno/bruno) — Open-source desktop IDE for building and testing HTTP API requests, a lighter Postman alternative. (summary from the issue)
- [Poolifier](https://github.com/poolifier/poolifier) — Worker pool on `worker_threads` and `cluster`; 5.0 adds abortable tasks. (summary from the issue)
- [grammY](https://grammy.dev/) — Telegram bot framework that tracks the latest Bot API. (summary from the issue)
- [0x](https://github.com/davidmarkclements/0x) — Single-command flamegraph profiling for Node processes, now at 6.0. (summary from the issue)
- [Babel 7.28.0](https://babeljs.io/blog/2025/06/30/7.28.0) — Adds native TypeScript configs on Node 24+, explicit resource management and a CommonJS `sourceType` mode. (summary from the issue)
- [Inquirer.js](https://github.com/SBoudrias/Inquirer.js) — Interactive CLI prompts such as password entry and select lists, now at 12.7. (summary from the issue)
- [Repomix 1.1 release](https://github.com/yamadashy/repomix/releases/tag/v1.1.0) — Packs a whole repository into one AI-friendly file. (summary from the issue)
- [Secretlint 10.2 release](https://github.com/secretlint/secretlint/releases/tag/v10.2.0) — Tool that stops credentials and secrets from being committed. (summary from the issue)
- [Faker](https://github.com/faker-js/faker) — Fake data generator, now at 9.9. (summary from the issue)
- [Oxlint 1.6 release](https://github.com/oxc-project/oxc/releases/tag/oxlint_v1.6.0) — Rust-based linter for JavaScript and TypeScript. (summary from the issue)

### Elsewhere in JavaScript

- [Deno 2.4](https://deno.com/blog/v2.4) — Adds `deno bundle` and better Node globals and Node API support. (summary from the issue)
- [JS1024](https://js1024.fun/) — Annual 1024-byte code-golf contest, this year with a "Creepy" theme. (summary from the issue)
- [JavaScript is being rewritten in Rust](https://endform.dev/blog/js-is-being-rewritten-in-rust/) — Argues that much of JavaScript's tooling is moving to Rust. (summary from the issue)
- [Reactive state manager with ES6 Proxies](https://www.lorenstew.art/blog/reactive-state-manager-with-proxies) — Builds a small reactive state manager on Proxies. (summary from the issue)
- [Rspack 1.4](https://rspack.rs/blog/announcing-1-4) — The webpack-compatible Rust bundler can now run in the browser via WebAssembly. (summary from the issue)
- [Open sourcing GitHub Copilot Chat in VS Code](https://code.visualstudio.com/blogs/2025/06/30/openSourceAIEditorFirstMilestone) — Microsoft open-sourced the Copilot Chat extension, a reference for how it builds extensions. (summary from the issue)

## Packages and tools

- [jsonrepair](https://github.com/josdejong/jsonrepair) — Repairs malformed JSON documents; library, CLI and web demo. · area: utilities
- [api-docs-tooling](https://github.com/nodejs/api-docs-tooling) — Node project's new tooling for generating its API docs. · area: build-tooling
- [Bruno](https://github.com/usebruno/bruno) — Desktop app for exploring and testing HTTP APIs. · area: testing
- [poolifier](https://github.com/poolifier/poolifier) — Worker threads and cluster pool; 5.0 adds abortable tasks. · area: runtime
- [grammY](https://github.com/grammyjs/grammY) — Telegram bot framework supporting the latest Bot API. · area: utilities
- [0x](https://github.com/davidmarkclements/0x) — Flamegraph profiler for Node; 6.0 released. · area: observability
- [Babel](https://babeljs.io/) — JavaScript compiler; 7.28 adds TS config files, resource management and CommonJS sourceType. · area: build-tooling
- [Inquirer.js](https://github.com/SBoudrias/Inquirer.js) — Interactive command-line prompts; 12.7 released. · area: cli-terminal
- [Repomix](https://github.com/yamadashy/repomix) — Packs repos into a single AI-friendly file; 1.1 released. · area: ai-llm
- [Secretlint](https://github.com/secretlint/secretlint) — Scans for secrets before commit; 10.2 released. · area: security
- [Faker](https://github.com/faker-js/faker) — Generates fake test data; 9.9 released. · area: testing
- [Oxlint](https://github.com/oxc-project/oxc) — Rust-based JS/TS linter; 1.6 released. · area: build-tooling
- [Deno](https://deno.com/) — JavaScript runtime; 2.4 adds deno bundle and better Node compatibility. · area: runtime
- [Rspack](https://rspack.rs/) — Rust bundler compatible with webpack; 1.4 runs in the browser via Wasm. · area: build-tooling

## Worth learning next

- Unicode-safe string handling in Node (`Intl.Segmenter`, code points vs code units) for user-facing text and CSV imports.
- Profiling CPU hot paths with flamegraphs (0x or `--cpu-prof`) on a real service.
- Offloading CPU-heavy work to a worker pool with cancellation.

## Source

- Issue on the web: https://nodeweekly.com/issues/585
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/197eaa391b252dfb)
