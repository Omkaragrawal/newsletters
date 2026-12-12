---
title: "Node Weekly #578: Making and parsing RSS and Atom feeds"
source: "Node Weekly"
date: 2025-05-13
topic: nodejs
tags: [node-weekly, rss, nodejs-releases, npm-packages, load-testing, cli-tools]
link: "https://nodeweekly.com/issues/578"
gmail_thread: "196c9fd8737f8a4b"
---

## Summary

Feedsmith is a new library for parsing and generating RSS, Atom, JSON Feed, OPML and RDF, and the long-running feed library reaches v5. Node 24.0.1 restores `SlowBuffer` because popular packages still depend on it, and Bun 1.2.13 adds `worker_threads` compatibility. The tools section covers PptxGenJS for PowerPoint generation, ANSIS 4 for terminal colours, Hyparquet for Parquet files, jsdiff 8 and Glob 11, and Grafana's k6 load tester reaches 1.0.

## Key takeaways

- Node 24.0.1 brings back `SlowBuffer`, removed in 24.0, because widely used packages still call it.
- Feedsmith handles five feed formats for both parsing and generating; `feed` 5.0 remains a mature option for generation.
- VS Code 1.100 supports Node's network debugging in its experimental network view.
- Yagiz Nizipli has started work on improving Node's HTTP performance.
- PptxGenJS builds PowerPoint/Keynote-compatible files from JavaScript; Hyparquet reads Parquet with no dependencies, even in the browser.
- k6 1.0 is stable for load testing scripted in JavaScript or TypeScript.

## Links

### Featured

- [Feedsmith](https://github.com/macieklamberski/feedsmith) — Maciej Lamberski's parser and generator for RSS, Atom, JSON Feed, OPML and RDF (summary from the issue)
- [feed](https://github.com/jpmonette/feed) — Mature feed generation library, now at v5.0 (summary from the issue)

### Node.js news

- [Node v24.0.1 (Current) Released](https://nodejs.org/en/blog/release/v24.0.1) — Patch release that restores SlowBuffer for package compatibility (summary from the issue)
- [Node v24.0.0](https://nodejs.org/en/blog/release/v24.0.0) — The Node 24 release (summary from the issue)
- [SlowBuffer docs (Node 10)](https://nodejs.org/download/release/v10.2.0/docs/api/buffer.html#buffer_class_slowbuffer) — Old documentation for the SlowBuffer class (summary from the issue)
- [Node.js 24 is Here: What You Need to Know](https://nodesource.com/blog/Node.js-version-24) — NodeSource's overview of Node 24 (summary from the issue)

### In brief

- [PR: HTTP performance work](https://github.com/nodejs/node/pull/58288) — Yagiz Nizipli starts improving Node's HTTP performance (summary from the issue)
- [Bun v1.2.13](https://bun.sh/blog/bun-v1.2.13) — More Node compatibility, notably worker_threads (summary from the issue)
- [VS Code 1.100](https://code.visualstudio.com/updates/v1_100) — Release notes for the latest VS Code (summary from the issue)
- [VS Code JavaScript debugger network view](https://code.visualstudio.com/updates/v1_100#_javascript-debugger-network-view) — Support for Node's network debugging in the network view (summary from the issue)
- [Node.js Next 10 survey](https://linuxfoundation.research.net/r/2025nodenext10) — Survey to help the core team set priorities (summary from the issue)

### Articles

- [Best Practices for Creating a Modern npm Package](https://snyk.io/blog/best-practices-create-modern-npm-package/) — Snyk's updated step-by-step guide (summary from the issue)
- [Working with File System Paths and File URLs in Node](https://exploringjs.com/nodejs-shell-scripting/ch_nodejs-path.html) — Axel Rauschmayer on paths and file URLs (summary from the issue)
- [Migrating from Prettier and ESLint to Biome](https://blog.appsignal.com/2025/05/07/migrating-a-javascript-project-from-prettier-and-eslint-to-biomejs.html) — Damilola Olatunji moves a project's tooling to Biome (summary from the issue)
- [Working with Regular Expressions in JavaScript](https://www.honeybadger.io/blog/javascript-regular-expressions/) — Adebayo Adams's regex guide (summary from the issue)
- [The Story of Fastify + Vue](https://hire.jonasgalvez.com.br/2025/apr/30/fastify-vue/) — Jonas Galvez on pairing Fastify with Vue (summary from the issue)

### Code and tools

- [PptxGenJS](https://github.com/gitbrent/PptxGenJS) — Builds PowerPoint presentations from JavaScript (summary from the issue)
- [PptxGenJS demos](https://gitbrent.github.io/PptxGenJS/demo/browser/index.html) — Browser demos of the library (summary from the issue)
- [ANSIS](https://github.com/webdiscus/ansis) — ANSI colour library for terminals, browsers and runtimes; 4.0 (summary from the issue)
- [ANSIS 4.0 release notes](https://github.com/webdiscus/ansis/releases/tag/v4.0.0) — Breaking changes and migration guide (summary from the issue)
- [Hyparquet](https://github.com/hyparam/hyparquet) — Dependency-free Parquet parser (summary from the issue)
- [Hyperparam demo](https://hyperparam.app/) — Browser demo of reading Parquet files (summary from the issue)
- [jsdiff](https://github.com/kpdecker/jsdiff) — Text diffing and patch creation; 8.0 (summary from the issue)
- [jsdiff online demo](http://incaseofstairs.com/jsdiff/) — Try jsdiff in the browser (summary from the issue)
- [Glob](https://github.com/isaacs/node-glob) — Shell-style file matching; 11 (summary from the issue)
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — SQS consumer library; 12.0 (summary from the issue)
- [express-openapi-validator](https://github.com/cdimascio/express-openapi-validator) — Validates Express requests and responses against OpenAPI 3; 5.5 (summary from the issue)
- [OpenAI Node](https://github.com/openai/openai-node) — 4.98 supports reinforcement fine-tuning (summary from the issue)
- [Reinforcement fine-tuning guide](https://platform.openai.com/docs/guides/reinforcement-fine-tuning) — OpenAI docs for the RFT API (summary from the issue)
- [dnt](https://github.com/denoland/dnt) — Deno-to-Node transform for publishing npm packages; 0.42 (summary from the issue)
- [cron-parser](https://github.com/harrisiirak/cron-parser) — Parses cron expressions; 5.2 (summary from the issue)
- [Undici 7.9 release](https://github.com/nodejs/undici/releases/tag/v7.9.0) — Node's HTTP client release (summary from the issue)

### Elsewhere in JavaScript

- [k6](https://github.com/grafana/k6) — Grafana's JS/TS-scripted load testing tool (summary from the issue)
- [k6 v1.0.0 release](https://github.com/grafana/k6/releases/tag/v1.0.0) — The 1.0 release (summary from the issue)
- [The power of spread and rest patterns](https://allthingssmitty.com/2025/05/05/the-power-of-spread-and-rest-patterns-in-javascript.md/) — Matt Smith on the `...` syntax (summary from the issue)
- [Mantine 8.0 changelog](https://mantine.dev/changelog/8-0-0/) — The React component suite reaches 8.0 (summary from the issue)
- [Pinkerton](https://github.com/000pp/Pinkerton) — Python tool that scans a site's JS files for exposed secrets (summary from the issue)

## Packages and tools

- [feedsmith](https://github.com/macieklamberski/feedsmith) — Feed parser and generator for five formats. · area: utilities
- [feed](https://github.com/jpmonette/feed) — Feed generator; 5.0. · area: utilities
- [Node.js](https://nodejs.org/) — Runtime; 24.0.1 restores SlowBuffer. · area: runtime
- [Bun](https://bun.sh/) — Runtime; 1.2.13 adds worker_threads support. · area: runtime
- [VS Code](https://code.visualstudio.com/updates/v1_100) — Editor with Node network debugging view. · area: build-tooling
- [@biomejs/biome](https://www.npmjs.com/package/@biomejs/biome) — Fast formatter and linter replacing Prettier and ESLint. · area: build-tooling
- [fastify](https://www.npmjs.com/package/fastify) — Web framework paired with Vue. · area: web-frameworks
- [pptxgenjs](https://github.com/gitbrent/PptxGenJS) — PowerPoint generation. · area: utilities
- [ansis](https://github.com/webdiscus/ansis) — ANSI colours; 4.0. · area: cli-terminal
- [hyparquet](https://github.com/hyparam/hyparquet) — Parquet reader. · area: utilities
- [diff](https://github.com/kpdecker/jsdiff) — Text diffing; 8.0. · area: utilities
- [glob](https://github.com/isaacs/node-glob) — File globbing; 11. · area: utilities
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — SQS consumer; 12.0. · area: messaging-queues
- [express-openapi-validator](https://github.com/cdimascio/express-openapi-validator) — OpenAPI validation for Express; 5.5. · area: data-validation
- [openai](https://github.com/openai/openai-node) — OpenAI SDK; 4.98. · area: ai-llm
- [dnt](https://github.com/denoland/dnt) — Deno to npm build tool; 0.42. · area: build-tooling
- [cron-parser](https://github.com/harrisiirak/cron-parser) — Cron parsing; 5.2. · area: utilities
- [undici](https://github.com/nodejs/undici) — HTTP client; 7.9. · area: http-networking
- [k6](https://github.com/grafana/k6) — Load testing; 1.0. · area: testing
- [Mantine](https://mantine.dev/) — React components; 8.0. · area: frontend-ui
- [Pinkerton](https://github.com/000pp/Pinkerton) — Secret scanner for site JavaScript. · area: security

## Worth learning next

- Load test a Node API with k6 and compare p95 latency across versions.
- Evaluate Biome as a single replacement for ESLint and Prettier.
- Request/response validation against an OpenAPI spec in Express.

## Source

- Issue on the web: https://nodeweekly.com/issues/578
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/196c9fd8737f8a4b)
