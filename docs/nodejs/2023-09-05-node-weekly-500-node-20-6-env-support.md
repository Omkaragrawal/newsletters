---
title: "Node Weekly #500: Node v20.6.0 released with .env support"
source: "Node Weekly"
date: 2023-09-05
topic: nodejs
tags: [node-weekly, dotenv, nodejs-releases, rust, docker, node-16-eol]
link: "https://nodeweekly.com/issues/500"
gmail_thread: "18a667554fe13c65"
---

## Summary

Issue 500 leads with Node v20.6.0, which can load environment variables from `.env` files natively and adds `import.meta.resolve` plus module customization hook improvements. It also covers Wix's 25x speedup from swapping a Node module for a Rust one, choosing a Node Docker base image, Node 16's imminent end of life, odd npm package names, TLS pinning, dual-mode cross-runtime packages and a CSV parser benchmark.

## Key takeaways

- Node v20.6.0 adds built-in `.env` file loading (via `--env-file`), which may replace dotenv for simple cases, plus `import.meta.resolve`.
- Phil Nash's write-up shows the new `.env` feature and lists what it does not yet do compared with dotenv.
- Wix got a 25x performance boost by replacing a JavaScript module with a native Rust module; napi-rs and Neon are the usual routes.
- Do not default to `FROM node` in Dockerfiles; slimmer or distroless base images are often better.
- Node 16 reaches end of life the following week, after which every supported line has Web Streams and fetch.
- In a benchmark of 24 Node CSV parsers, μDSV won most cases; better-sqlite3 8.6 bundles SQLite 3.43.0.

## Links

- [Node v20.6.0 (Current)](https://nodejs.org/en/blog/release/v20.6.0) — Release adding built-in .env loading, import.meta.resolve and better module customization hooks (summary from the issue)
- [Node.js now supports dotenv files](https://philna.sh/blog/2023/09/05/nodejs-supports-dotenv/) — Phil Nash demonstrates the .env feature and points out what is still missing (summary from the issue)
- [My Node.js is a Bit Rusty](https://gal.hagever.com/posts/my-node-js-is-a-bit-rusty) — Gal Schlezinger on replacing a Node module with native Rust at Wix for a 25x speedup (summary from the issue)
- [Exposing a Rust Library to Node with Napi-rs](https://johns.codes/blog/exposing-a-rust-library-to-node-with-napirs) — Article on wrapping a Rust library for Node using napi-rs (summary from the issue)
- [Creating Node.js libraries with Rust using Neon](https://www.youtube.com/watch?v=jkC4vik8__k) — Video on building native Node libraries in Rust with Neon (summary from the issue)
- [Choosing the Best Node.js Docker Image](https://snyk.io/blog/choosing-the-best-node-js-docker-image/) — Liran Tal argues against defaulting to the plain node image and compares alternatives, updated August 2023 (summary from the issue)

### Asides

- [Node.js releases](https://nodejs.dev/en/about/releases/) — Release schedule showing Node 16 reaching end of life the following week (summary from the issue)
- [Yes, there's an npm package called @!-!- and others like it](https://www.bleepingcomputer.com/news/technology/yes-theres-an-npm-package-called-env-and-some-others-like-it/) — Report on strangely named npm packages that may be testing tools for breakage or vulnerabilities (summary from the issue)
- [github-actions-workflow-ts](https://github.com/emmanuelnk/github-actions-workflow-ts) — Write GitHub Actions workflows in TypeScript instead of YAML (summary from the issue)
- [How to Use SSL/TLS Pinning in Node](https://snyk.io/blog/ssl-tls-pinning-node-js/) — Nwani Victory shows how pinning expected certificates or keys reduces man-in-the-middle risk (summary from the issue)
- [How to Create a Dual-Mode Cross-Runtime Package](https://hexagon.56k.guru/posts/dual-mode-cross-runtime-packages/) — Building packages that ship both ESM and CommonJS and work in Node, Deno and browsers (summary from the issue)
- [Tracking Errors in a Node.js Application](https://blog.appsignal.com/2023/08/30/tracking-errors-in-a-nodejs-application.html) — Rishabh Rawat on automated, safe error tracking for Node apps (summary from the issue)
- [How to Use Headless Chrome in Serverless Functions with a 50MB Limit](https://www.stefanjudis.com/blog/how-to-use-headless-chrome-in-serverless-functions/) — Stefan Judis fits headless Chrome into a size-limited serverless function (summary from the issue)

### Code and tools

- [Benchmarking 24 CSV parsing approaches](https://github.com/leeoniya/uDSV/tree/main/bench#readme) — Leon Sorokin's benchmark of 24 Node CSV parsers, where his μDSV wins most tests (summary from the issue)
- [Marked](https://github.com/markedjs/marked) — Fast Markdown parser and compiler; 8.0 released (summary from the issue)
- [Better SQLite3](https://github.com/WiseLibs/better-sqlite3) — Synchronous SQLite3 library with worker thread support; 8.6 bundles SQLite 3.43.0 (summary from the issue)
- [Mongoose](https://github.com/Automattic/mongoose) — MongoDB object modelling; 7.5 released (summary from the issue)
- [Typegoose](https://github.com/typegoose/typegoose) — Mongoose models from TypeScript classes; 11.5 released (summary from the issue)
- [Node-OracleDB 6.1](https://medium.com/oracledevs/node-oracledb-6-1-for-oracle-db-brings-in-enhanced-advanced-queuing-support-and-more-afa4f373b107) — Official Oracle driver release with improved Advanced Queuing support (summary from the issue)
- [ExpressoTS](https://github.com/expressots/expressots) — TypeScript server framework; 1.8 released (summary from the issue)
- [Cloud Spanner for Node.js](https://github.com/googleapis/nodejs-spanner) — Google Cloud Spanner client; v7.0 released (summary from the issue)
- [OpenAI Node](https://github.com/openai/openai-node) — OpenAI API client; 4.4 released (summary from the issue)
- [node-mssql](https://github.com/tediousjs/node-mssql) — Microsoft SQL Server client; 9.3 released (summary from the issue)
- [pnpm 8.7.3 release](https://github.com/pnpm/pnpm/releases/tag/v8.7.3) — Patch release of pnpm (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v20.6.0) — Runtime; 20.6.0 adds native .env loading and import.meta.resolve. · area: runtime
- [dotenv](https://www.npmjs.com/package/dotenv) — .env loader that native support may replace. · area: utilities
- [github-actions-workflow-ts](https://github.com/emmanuelnk/github-actions-workflow-ts) — GitHub Actions workflows written in TypeScript. · area: devops-infra
- [udsv](https://github.com/leeoniya/uDSV) — Fast CSV parser that won a 24-parser benchmark. · area: utilities
- [marked](https://github.com/markedjs/marked) — Markdown parser; 8.0 released. · area: utilities
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite3 library; 8.6 ships SQLite 3.43.0. · area: databases-orms
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 7.5 released. · area: databases-orms
- [@typegoose/typegoose](https://github.com/typegoose/typegoose) — TypeScript Mongoose models; 11.5 released. · area: databases-orms
- [oracledb](https://medium.com/oracledevs/node-oracledb-6-1-for-oracle-db-brings-in-enhanced-advanced-queuing-support-and-more-afa4f373b107) — Oracle Database driver; 6.1 improves Advanced Queuing. · area: databases-orms
- [expressots](https://github.com/expressots/expressots) — Server framework; 1.8 released. · area: web-frameworks
- [@google-cloud/spanner](https://github.com/googleapis/nodejs-spanner) — Cloud Spanner client; v7.0 released. · area: databases-orms
- [openai](https://github.com/openai/openai-node) — OpenAI SDK; 4.4 released. · area: ai-llm
- [mssql](https://github.com/tediousjs/node-mssql) — SQL Server client; 9.3 released. · area: databases-orms
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 8.7.3 released. · area: build-tooling

## Worth learning next

- Try `node --env-file=.env` in a project and note where dotenv is still needed.
- Profile a CPU-heavy module and evaluate whether a Rust addon via napi-rs would pay off.
- Compare image size and CVE count across node, node-slim and distroless base images.

## Source

- Issue on the web: https://nodeweekly.com/issues/500
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18a667554fe13c65)
