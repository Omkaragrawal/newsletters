---
title: "Node Weekly #606: The story of how require(esm) became stable"
source: "Node Weekly"
date: 2026-01-08
topic: nodejs
tags: [node-weekly, esm, npm-security, v8, express, aws-lambda]
link: "https://nodeweekly.com/issues/606"
gmail_thread: "19b9e6d48c3c041b"
---

## Summary

The first issue of 2026 leads with npm's plan for "staged publishing", a review window before new versions go live, after a year of phishing, the Shai Hulud worm and token changes. Joyee Cheung's two-part series tells how `require(esm)` went from experiment to stable, alongside her Nordic.js talk on shipping packages. Other items include an Express 4 vs 5 benchmark, built-in `.env` loading, V8 pre-tenuring, compiling JavaScript to C with Static Hermes, streaming JSON, and tools like npmgraph, Fabric.js 7, Middy 7 and Repomix.

## Key takeaways

- npm plans staged publishing, adding a review period before packages go live, as part of its response to 2025's supply-chain attacks and token changes.
- `require(esm)` took years of work in Node's module loader to become stable; Joyee Cheung's series explains the design and implementation.
- Node 24+ can load `.env` files natively (`--env-file`, `process.loadEnvFile`), so dotenv is optional for scripts.
- Benchmark Express 4 vs 5 on your own workload; RepoFlow's results across Node 18-24 are a starting point only.
- Middy 7, the Lambda middleware engine, now supports AWS Lambda Durable Functions.
- pnpm 10.27 can skip trust policy checks for packages published longer ago than a set age.
- Repomix packs a whole repo into one LLM-friendly file.

## Links

### Top stories

- [npm to Implement 'Staged Publishing' After Turbulent Shift Off Classic Tokens](https://socket.dev/blog/npm-to-implement-staged-publishing) — Sarah Gooding reviews npm's hard 2025 and GitHub's planned review period before releases go live. (summary from the issue)
- [require(esm) in Node: From Experiment to Stability](https://joyeecheung.github.io/blog/2025/12/30/require-esm-in-node-js-from-experiment-to-stability/) — Part one of Joyee Cheung's history of making `require()` load ES modules. (summary from the issue)
- [require(esm) in Node: implementer's tales](https://joyeecheung.github.io/blog/2025/12/30/require-esm-in-node-js-implementers-tales/) — Part two, on the implementation details. (summary from the issue)
- [Shipping Node.js packages in 2025](https://www.youtube.com/watch?v=I0jvOJW7NaI) — Joyee Cheung's Nordic.js talk covering related package-shipping ground. (summary from the issue)

### In brief

- [Why Node.js is not considered "enterprise"](https://www.reddit.com/r/node/comments/1plnmqb/why_nodejs_is_not_considered_enterprise_like_c/) — r/node discussion comparing Node's reputation with C# and Java. (summary from the issue)
- [pnpm in 2025](https://pnpm.io/blog/2025/12/29/pnpm-in-2025) — Zoltan Kochan looks back on a transformative year for pnpm. (summary from the issue)

### Articles

- [Fixing TypeScript Performance Problems: A Case Study](https://www.viget.com/articles/fixing-typescript-performance-problems) — How a team fixed slow IntelliSense, type checks and builds in a large TypeScript monorepo. (summary from the issue)
- [How to Automatically Load .env Files in Node Scripts](https://www.stefanjudis.com/today-i-learned/load-env-files-in-node-js-scripts/) — Stefan Judis notes that `.env` loading is a stable built-in from Node 24. (summary from the issue)
- [Benchmarking Express 4 vs Express 5](https://www.repoflow.io/blog/express-4-vs-express-5-benchmark-node-18-24) — RepoFlow compares Express versions on Node 18-24 and urges readers to test their own apps. (summary from the issue)
- [How Pre-Tenuring Works in V8](https://wingolog.org/archives/2026/01/05/pre-tenuring-in-v8) — Andy Wingo explains how V8 decides to allocate objects directly in the old generation. (summary from the issue)
- [How to Compile JavaScript to C with Static Hermes](https://devongovett.me/blog/static-hermes.html) — Devon Govett compiles JavaScript to C with Static Hermes. (summary from the issue)
- [Implementing Streaming JSON in 200 Lines of JavaScript](https://krasimirtsonev.com/blog/article/streaming-json-in-just-200-lines-of-javascript) — Krasimir Tsonev builds a compact streaming JSON parser. (summary from the issue)

### Code and tools

- [npmgraph](https://npmgraph.js.org/) — Visualises npm dependency graphs from package names or a `package.json`, with colouring by criteria like maintainer count and SVG export. (summary from the issue)
- [Fabric.js 7](https://fabricjs.com/) — Canvas object model with SVG-to-canvas and canvas-to-SVG conversion, usable in Node through node-canvas. (summary from the issue)
- [pnpm 10.27](https://pnpm.io/blog/releases/10.27) — Adds a setting to skip trust policy checks for packages published long enough ago. (summary from the issue)
- [file-type 21.2](https://github.com/sindresorhus/file-type) — Detects file types from binary data; adds Mach-O Universal binaries. (summary from the issue)
- [Fast HTML Parser 7.0.2](https://github.com/taoqf/node-html-parser) — Fast HTML parser producing a simplified DOM with basic queries. (summary from the issue)
- [Middy 7.0 upgrade guide](https://middy.js.org/docs/upgrade/6-7/) — The Lambda middleware engine's 7.0 adds Durable Functions support. (summary from the issue)
- [Node File Trace 1.2](https://github.com/vercel/nft) — Determines exactly which files an app needs to run. (summary from the issue)
- [Orange ORM 4.8](https://orange-orm.io/) — ORM for Node, Bun and Deno. (summary from the issue)
- [Repomix 1.11](https://github.com/yamadashy/repomix/releases/tag/v1.11.0) — Packs a repository into a single LLM-friendly file. (summary from the issue)
- [hot-shots 12.0 and 12.1](https://github.com/bdeitte/hot-shots) — Client for StatsD, DogStatsD and Telegraf. (summary from the issue)

### Elsewhere in the ecosystem

- [MicroQuickJS](https://github.com/bellard/mquickjs/blob/main/README.md) — Fabrice Bellard's JavaScript engine for embedded systems that runs in as little as 10KB of RAM. (summary from the issue)
- [Ultimate Linux](https://github.com/popovicu/ultimate-linux) — A minimal Linux userspace written in JavaScript on QuickJS. (summary from the issue)
- [QuickJS](https://bellard.org/quickjs/) — The small JavaScript engine powering Ultimate Linux. (summary from the issue)
- [21 lessons from 14 years at Google](https://addyosmani.com/blog/21-lessons/) — Addy Osmani's career advice for staying an engaged engineer. (summary from the issue)
- [State of HTML 2025](https://2025.stateofhtml.com/en-US/) — Results of the annual HTML survey. (summary from the issue)
- [GitHub profile URL tricks](https://bsky.app/profile/cassidoo.co/post/3mbs2sqipuc25) — Appending `.png`, `.keys` or `.atom` to a GitHub profile URL returns the avatar, public keys or activity feed. (summary from the issue)

## Packages and tools

- [npm](https://socket.dev/blog/npm-to-implement-staged-publishing) — Registry and CLI; staged publishing planned. · area: build-tooling
- [Node.js](https://joyeecheung.github.io/blog/2025/12/30/require-esm-in-node-js-from-experiment-to-stability/) — Runtime; `require(esm)` stable and built-in `.env` loading since 24. · area: runtime
- [pnpm](https://pnpm.io/blog/releases/10.27) — Package manager; 10.27 adds a trust-policy age exception. · area: build-tooling
- [express](https://www.repoflow.io/blog/express-4-vs-express-5-benchmark-node-18-24) — Web framework; 4 vs 5 benchmarked. · area: web-frameworks
- [Static Hermes](https://devongovett.me/blog/static-hermes.html) — Ahead-of-time compiler for JavaScript to native code via C. · area: build-tooling
- [npmgraph](https://npmgraph.js.org/) — npm dependency graph visualiser. · area: build-tooling
- [fabric](https://fabricjs.com/) — Fabric.js canvas library; v7 released. · area: frontend-ui
- [canvas](https://www.npmjs.com/package/canvas) — node-canvas, used to run Fabric.js in Node. · area: utilities
- [file-type](https://github.com/sindresorhus/file-type) — File type detection; 21.2 adds Mach-O Universal. · area: utilities
- [node-html-parser](https://github.com/taoqf/node-html-parser) — Fast HTML parser; 7.0.2 released. · area: utilities
- [@middy/core](https://middy.js.org/docs/upgrade/6-7/) — Middy Lambda middleware; 7.0 supports Durable Functions. · area: devops-infra
- [@vercel/nft](https://github.com/vercel/nft) — Node File Trace; 1.2 released. · area: build-tooling
- [orange-orm](https://orange-orm.io/) — ORM; 4.8 released. · area: databases-orms
- [repomix](https://github.com/yamadashy/repomix/releases/tag/v1.11.0) — Repo-to-LLM packer; 1.11 released. · area: ai-llm
- [hot-shots](https://github.com/bdeitte/hot-shots) — StatsD client; 12.0 and 12.1 released. · area: observability
- [MicroQuickJS](https://github.com/bellard/mquickjs/blob/main/README.md) — Tiny embedded JavaScript engine. · area: runtime
- [QuickJS](https://bellard.org/quickjs/) — Small embeddable JavaScript engine. · area: runtime
- [Ultimate Linux](https://github.com/popovicu/ultimate-linux) — Linux userspace in JavaScript. · area: utilities

## Worth learning next

- How Node's module loader resolves CommonJS versus ESM now that `require(esm)` is stable.
- V8 garbage collection basics (young generation, pre-tenuring) for tuning memory-heavy services.
- Middy middleware patterns for Node on AWS Lambda.

## Source

- Issue on the web: https://nodeweekly.com/issues/606
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b9e6d48c3c041b)
