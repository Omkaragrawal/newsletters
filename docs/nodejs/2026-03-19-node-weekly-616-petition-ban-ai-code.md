---
title: "Node Weekly #616: Petition calls for ban on AI-generated code in Node.js core"
source: "Node Weekly"
date: 2026-03-19
topic: nodejs
tags: [node-weekly, ai-assisted-development, virtual-file-system, worker-threads, webassembly, tc39]
link: "https://nodeweekly.com/issues/616"
gmail_thread: "19d07402be6e56bf"
---

## Summary

A petition led by Fedor Indutny asks the Node.js TSC to restrict AI-generated code in core, prompted partly by a 19K-line PR for a `node:vfs` virtual file system, which Matteo Collina argues Node genuinely needs. The issue also flags upcoming security releases for all lines, TC39 moving Temporal to stage 4, and Bun 1.3.11 with `Bun.cron`. Articles cover worker threads at Inngest and a TypeScript rewrite of Machina, and tools include Wasmer's Edge.js WASM sandbox, jsdom 29 and better-sqlite3 12.8.

## Key takeaways

- The AI-code petition is less about AI tools than about huge PRs; r/node commenters mostly backed AI use but opposed 10,000+ line changes.
- A `node:vfs` module would hook into `node:fs` and module resolution so code can import in-memory modules; a userland package exists with trade-offs.
- Temporal reached TC39 stage 4, alongside progress on Import Text, Error Stack Accessor and Iterator Includes.
- Moving a WebSocket SDK's connection handling into a worker thread fixed event-loop starvation at Inngest, though `worker_threads` has real limits.
- Edge.js (alpha) runs existing Node apps and native modules unmodified inside a WASIX WebAssembly sandbox.
- better-sqlite3 12.8 moves to SQLite 3.51.3 and requires Node 20+; node-oom-heapdump captures a heap snapshot right before an OOM crash.
- One Postgres query used about 2TB of memory through `work_mem` before the OOM killer stopped it.

## Links

### Top story

- [No AI Code in Node.js Core? A Petition to the Node.js TSC](https://github.com/indutny/no-slop-in-nodejs-core) — Fedor Indutny and others ask the TSC to restrict AI-generated contributions to Node core after debate over AI-assisted work and a 19K LOC PR. (summary from the issue)
- [r/node discussion of the petition](https://www.reddit.com/r/node/comments/1rx8jsq/a_petition_to_disallow_acceptance_of_llm_assisted/) — Reddit thread where most commenters supported AI tools but objected to very large PRs. (summary from the issue)
- [Why Node.js Needs a Virtual File System](https://blog.platformatic.dev/why-nodejs-needs-a-virtual-file-system) — Matteo Collina argues for hooking `node:fs` and the module resolver to load in-memory modules, describing both a proposed core `node:vfs` and a userland package. (summary from the issue)
- [PR: node:vfs](https://github.com/nodejs/node/pull/61478) — The large virtual file system PR that helped trigger the petition. (summary from the issue)

### In brief

- [March 2026 security releases](https://nodejs.org/en/blog/vulnerability/march-2026-security-releases) — Advance notice of security releases for 25.x, 24.x, 22.x and 20.x fixing nine vulnerabilities. (summary from the issue)
- [TC39 advances Temporal to stage 4](https://socket.dev/blog/tc39-advances-temporal-to-stage-4) — Socket's roundup of proposals that moved at the latest TC39 meeting. (summary from the issue)
- [Temporal](https://bloomberg.github.io/js-blog/post/temporal/) — Bloomberg's post on the Temporal date/time API reaching the finish line. (summary from the issue)
- [Import Text proposal](https://github.com/tc39/proposal-import-text) — TC39 proposal for importing files as text. (summary from the issue)
- [Error Stack Accessor proposal](https://github.com/tc39/proposal-error-stack-accessor) — TC39 proposal standardising access to error stacks. (summary from the issue)
- [Iterator Includes proposal](https://github.com/tc39/proposal-iterator-includes) — TC39 proposal adding an `includes` helper for iterators. (summary from the issue)
- [PR: opt-in TLS certificate compression](https://github.com/nodejs/node/pull/62217) — Proposed Node feature to shrink TLS handshakes and reduce fingerprintability. (summary from the issue)
- [Bun v1.3.11](https://bun.sh/blog/bun-v1.3.11) — Adds `Bun.cron` for OS-level cron jobs, ANSI- and grapheme-aware string slicing, and Node compatibility fixes. (summary from the issue)

### Articles

- [Node Worker Threads are Problematic, But Work Great for Us](https://www.inngest.com/blog/node-worker-threads) — Inngest moved WebSocket SDK connection internals into a worker thread to stop event-loop starvation, while noting `worker_threads` drawbacks. (summary from the issue)
- [Rewriting a 12-Year-Old JavaScript Library in TypeScript](https://ifandelse.com/blog/rewriting-a-12-year-old-javascript-library-in-typescript/) — Jim Cowart on porting the Machina finite state machine library to TypeScript. (summary from the issue)
- [Machina](https://machina-js.org/) — The finite state machine library that was rewritten. (summary from the issue)
- [Monitoring Your Node.js App's Health on Fly.io](https://blog.appsignal.com/2026/03/12/monitoring-your-node.js-app-health-on-fly-io.html) — AppSignal's guide to health monitoring for Node apps on Fly.io. (summary from the issue)

### Code and tools

- [Edge.js: Running Node Apps Inside a WebAssembly Sandbox](https://wasmer.io/posts/edgejs-safe-nodejs-using-wasm-sandbox) — Wasmer's alpha runtime that sandboxes unsafe execution with WASIX syscalls while running existing apps and native modules unchanged. (summary from the issue)
- [Edge.js site](https://edgejs.org/) — Project site for Edge.js. (summary from the issue)
- [jsdom 29.0.0](https://github.com/jsdom/jsdom) — Pure JavaScript DOM and HTML implementation for testing and scraping in Node. (summary from the issue)
- [node-rate-limiter-flexible 10.0](https://github.com/animir/node-rate-limiter-flexible/releases/tag/v10.0.0) — Rate limiting with atomic and non-atomic counters. (summary from the issue)
- [better-sqlite3 12.8](https://github.com/WiseLibs/better-sqlite3/releases/tag/v12.8.0) — Updates to SQLite 3.51.3 and requires Node 20+. (summary from the issue)
- [SQLite 3.51.3 release log](https://sqlite.org/releaselog/3_51_3.html) — Release notes for the bundled SQLite version. (summary from the issue)
- [pnpm/action-setup 5.0](https://github.com/pnpm/action-setup) — The pnpm GitHub Action now runs on Node 24. (summary from the issue)
- [OpenAI v6.32.0](https://github.com/openai/openai-node) — OpenAI's Node client adds GPT 5.4 mini and nano. (summary from the issue)
- [Introducing GPT 5.4 mini and nano](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/) — OpenAI's announcement of the smaller models. (summary from the issue)
- [Node File Trace 1.4](https://github.com/vercel/nft) — Works out exactly which files an app needs to run. (summary from the issue)
- [XO 2.0](https://github.com/xojs/xo) — Opinionated, configurable ESLint 10 wrapper. (summary from the issue)
- [node-oom-heapdump 3.8](https://github.com/blueconic/node-oom-heapdump) — Writes a V8 heap snapshot just before an out-of-memory crash. (summary from the issue)
- [node-osc 11.3](https://github.com/MylesBorins/node-osc) — Simple Open Sound Control client and server. (summary from the issue)
- [Hookable 6.1](https://github.com/unjs/hookable) — Awaitable hooks system from UnJS. (summary from the issue)

### Elsewhere in the ecosystem

- [Next.js 16.2](https://nextjs.org/blog/next-16-2) — Faster `next dev` startup and rendering, Turbopack work and AI-assisted development features. (summary from the issue)
- [Next.js 16.2 Turbopack](https://nextjs.org/blog/next-16-2-turbopack) — The Turbopack improvements in 16.2. (summary from the issue)
- [Next.js 16.2 AI](https://nextjs.org/blog/next-16-2-ai) — The AI-assisted development features in 16.2. (summary from the issue)
- [BigInt constants proposal](https://github.com/qntm/proposal-bigint-constants) — qntm's tongue-in-cheek proposal for mathematical constants on `BigInt`. (summary from the issue)
- [Comprehension debt](https://addyosmani.com/blog/comprehension-debt/) — Addy Osmani argues the real cost of agent-written code is understanding it. (summary from the issue)
- [work_mem: it's a trap](https://mydbanotebook.org/posts/work_mem-its-a-trap/) — A Postgres query that consumed about 2TB of memory before the OOM killer ended it. (summary from the issue)
- [Awesome Mac](https://github.com/jaywcjlove/awesome-mac) — Curated list of macOS software with a large developer tools section. (summary from the issue)
- [JavaScript Weekly #777](https://javascriptweekly.com/issues/777) — The sister newsletter's issue covering Vite 8 and more. (summary from the issue)

## Packages and tools

- [Node.js](https://github.com/nodejs/node/pull/61478) — Runtime; `node:vfs` and TLS certificate compression proposed in core. · area: runtime
- [Bun](https://bun.sh/blog/bun-v1.3.11) — Runtime; 1.3.11 adds `Bun.cron`. · area: runtime
- [machina](https://machina-js.org/) — Finite state machine library, rewritten in TypeScript. · area: utilities
- [AppSignal](https://blog.appsignal.com/2026/03/12/monitoring-your-node.js-app-health-on-fly-io.html) — APM used to monitor Node apps on Fly.io. · area: observability
- [Edge.js](https://edgejs.org/) — Wasmer's WASM-sandboxed Node runtime (alpha). · area: runtime
- [jsdom](https://github.com/jsdom/jsdom) — DOM implementation for Node; 29.0.0 released. · area: testing
- [rate-limiter-flexible](https://github.com/animir/node-rate-limiter-flexible/releases/tag/v10.0.0) — Rate limiter; 10.0 released. · area: security
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3/releases/tag/v12.8.0) — Synchronous SQLite driver; 12.8 uses SQLite 3.51.3 and needs Node 20+. · area: databases-orms
- [pnpm/action-setup](https://github.com/pnpm/action-setup) — GitHub Action for pnpm; 5.0 runs on Node 24. · area: devops-infra
- [openai](https://github.com/openai/openai-node) — OpenAI's Node SDK; 6.32.0 adds GPT 5.4 mini and nano. · area: ai-llm
- [@vercel/nft](https://github.com/vercel/nft) — Node File Trace; 1.4 released. · area: build-tooling
- [xo](https://github.com/xojs/xo) — ESLint wrapper; 2.0 targets ESLint 10. · area: build-tooling
- [node-oom-heapdump](https://github.com/blueconic/node-oom-heapdump) — Heap snapshot on OOM; 3.8 released. · area: observability
- [node-osc](https://github.com/MylesBorins/node-osc) — OSC client and server; 11.3 released. · area: http-networking
- [hookable](https://github.com/unjs/hookable) — Awaitable hooks; 6.1 released. · area: utilities
- [Next.js](https://nextjs.org/blog/next-16-2) — React framework; 16.2 speeds up dev and rendering. · area: web-frameworks

## Worth learning next

- `worker_threads` versus child processes for keeping the event loop responsive in WebSocket-heavy services.
- Capturing heap snapshots on OOM in Kubernetes Node pods.
- Postgres memory settings like `work_mem` and how per-query memory can explode.

## Source

- Issue on the web: https://nodeweekly.com/issues/616
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d07402be6e56bf)
