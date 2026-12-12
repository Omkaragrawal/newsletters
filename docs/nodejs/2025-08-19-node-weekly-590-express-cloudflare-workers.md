---
title: "Node Weekly #590: Express support coming to Cloudflare Workers?"
source: "Node Weekly"
date: 2025-08-19
topic: nodejs
tags: [node-weekly, nodejs-releases, background-jobs, cloudflare-workers, express]
link: "https://nodeweekly.com/issues/590"
gmail_thread: "198c3827808ba189"
---

## Summary

Sidequest.js debuts as a TypeScript-first background job processor with a dashboard and several storage backends, and Node 24.6.0 adds system CA support, Zstd dictionaries and an HTTP keep-alive buffer option. The issue notes Express support arriving in Cloudflare Workers, a new Node EOL explainer page, a Shopify webhook bug that led to a database wipe through Prisma, and tools like Pyodide for running Python from Node and an LLM-powered text adventure engine.

## Key takeaways

- Node 24.6.0: `NODE_USE_SYSTEM_CA` uses the OS trust store, `zlib` supports Zstd dictionaries, and HTTP servers gain a `keepAliveTimeoutBuffer` option.
- Sidequest.js offers queued background jobs for Node with multiple backends and a web dashboard.
- Cloudflare Workers is adding direct Express support (local development first).
- An unexpected `undefined` in a parsed webhook payload reached a Prisma query and deleted data; validate webhook input before it hits the ORM.
- Node.js now documents what EOL means and the status of each version; Vercel can bulk-upgrade projects off deprecated Node versions.
- Oxlint has type-aware linting in preview; zx 8.8 improves piping; Fastify 5.5 and Prisma 6.14 shipped.

## Links

- [Sidequest.js: A New Scalable Job Execution Option for Node](https://sidequestjs.com/posts/intro-to-sidequest/) — Introduces a background job processor with a web dashboard, several backends and a TypeScript-first design. (summary from the issue)
- [Sidequest dashboard docs](https://docs.sidequestjs.com/dashboard) — Documentation for the job monitoring dashboard. (summary from the issue)
- [Node.js v24.6.0 (Current) Released](https://nodejs.org/en/blog/release/v24.6.0) — Adds system trusted certificates via `NODE_USE_SYSTEM_CA`, Zstd dictionaries in `zlib` and `keepAliveTimeoutBuffer` for HTTP servers. (summary from the issue)

### In brief

- [Node.js End-of-Life page](https://nodejs.org/en/eol) — Explains what can break when a Node version reaches EOL and lists each version's status. (summary from the issue)
- [Bulk upgrade deprecated Node.js versions on Vercel](https://vercel.com/changelog/bulk-upgrade-deprecated-node-js-versions) — Vercel can now move many projects off deprecated Node versions at once. (summary from the issue)
- [Oxlint type-aware linting preview](https://oxc.rs/blog/2025-08-17-oxlint-type-aware) — Oxlint gains type-aware rules in preview. (summary from the issue)
- [Run Express.js on Cloudflare Workers](https://jross.me/run-express-js-on-cloudflare-workers/) — Cloudflare Workers is adding direct Express support, currently for local development. (summary from the issue)
- [AWS Lambda function deployment with GitHub Actions](https://aws.amazon.com/about-aws/whats-new/2025/08/aws-lambda-github-actions-function-deployment/) — Lambda functions can be deployed automatically from GitHub Actions on push. (summary from the issue)

### Articles

- [How Incorrect Shopify Webhook Parsing Led to Database Deletion](https://www.ingressr.com/blog/webhook-security-incident-analysis/) — Incident analysis where an unexpected `undefined` passed to Prisma deleted data, partly caught by a validation error. (summary from the issue)
- [npm Adopts OIDC for Trusted Publishing in CI/CD Workflows](https://socket.dev/blog/npm-trusted-publishing) — Explains how npm's trusted publishing lets CI publish packages using OpenID Connect. (summary from the issue)
- [Understanding Flame Graphs in Node.js](https://nodesource.com/blog/understanding-flame-graphs-in-nodejs) — How to read flame graphs when analysing Node performance. (summary from the issue)

### Code and tools

- [LooksSame](https://github.com/gemini-testing/looks-same) — Visual image comparison for regression tests that accounts for human colour perception (PNG only). (summary from the issue)
- [zx 8.8.0 release](https://github.com/google/zx/releases/tag/8.8.0) — Shell scripting with Node via a safer `child_process` wrapper; 8.8 improves piping. (summary from the issue)
- [zx docs](https://google.github.io/zx/getting-started) — Getting started guide for zx. (summary from the issue)
- [Pyodide](https://pyodide.org/en/stable/index.html) — CPython compiled to WebAssembly, usable from browsers and Node. (summary from the issue)
- [Pyodide Node.js usage](https://pyodide.org/en/stable/usage/index.html#node-js) — How to run Python code from Node with Pyodide. (summary from the issue)
- [QuickJS Sandbox 3.0](https://sebastianwessel.github.io/quickjs/) — Runs JS/TS in an isolated QuickJS sandbox with basic Node module support and a virtual file system. (summary from the issue)
- [YIKES](https://github.com/psema4/yikes) — Early-stage LLM-powered text adventure game engine. (summary from the issue)
- [NVM Desktop 4.1 release](https://github.com/1111mp/nvm-desktop/releases/tag/v4.1.0) — Desktop app for managing multiple Node versions on macOS, Windows and Linux. (summary from the issue)
- [fdir 6.5 release](https://github.com/thecodrr/fdir/releases/tag/v6.5.0) — Fast directory crawler and globbing library, now with an ESM build. (summary from the issue)
- [Strong SOAP](https://github.com/loopbackio/strong-soap) — SOAP client with mock server support, a node-soap rewrite, now at 5.0. (summary from the issue)
- [Ghost 6.0](https://ghost.org/changelog/6/) — Major release of the Node-powered publishing platform. (summary from the issue)
- [Fastify 5.5 release](https://github.com/fastify/fastify/releases/tag/v5.5.0) — New minor of the low-overhead web framework. (summary from the issue)
- [CryptoES](https://github.com/entronad/crypto-es) — Library of cryptography algorithms, now at 3.0. (summary from the issue)
- [Prisma 6.14 release](https://github.com/prisma/prisma/releases/tag/6.14.0) — New release of the TypeScript ORM. (summary from the issue)
- [Undici 7.14 release](https://github.com/nodejs/undici/releases/tag/v7.14.0) — Node's HTTP client library. (summary from the issue)
- [node-soap](https://github.com/vpulim/node-soap) — SOAP client and server library, now at 1.3. (summary from the issue)
- [ESLint v9.33.0 released](https://eslint.org/blog/2025/08/eslint-v9.33.0-released/) — The latest ESLint minor. (summary from the issue)

### Elsewhere in the ecosystem

- [How TC39 works (interview)](https://www.youtube.com/watch?v=v9Al9-0jkoQ) — A 47-minute interview with TC39's Daniel Ehrenberg on how the committee works and how to influence JavaScript. (summary from the issue)
- [A full-stack React framework 4x faster than Next.js](https://ryanskinner.com/posts/how-i-built-a-full-stack-react-framework-4x-faster-than-nextjs-with-4x-more-throughput) — Rari replaces the Node backend with Rust to render React server components faster. (summary from the issue)
- [Configuring GitHub Codespaces using devcontainers](https://til.simonwillison.net/github/codespaces-devcontainers) — A devcontainer setup with current Python and Node LTS in Codespaces. (summary from the issue)
- [Highlights from Git 2.51](https://github.blog/open-source/git/highlights-from-git-2-51/) — GitHub's summary of the Git 2.51 release. (summary from the issue)
- [A primer on JavaScript arrays](https://2ality.com/2025/08/javascript-arrays.html) — Axel Rauschmayer's beginner-friendly introduction to arrays. (summary from the issue)
- [jQuery 4.0.0 Release Candidate 1](https://blog.jquery.com/2025/08/11/jquery-4-0-0-release-candidate-1/) — The first RC of jQuery 4.0. (summary from the issue)

## Packages and tools

- [Sidequest](https://github.com/sidequestjs/sidequest) — Background job processor for Node with dashboard and multiple backends. · area: messaging-queues
- [Node.js](https://nodejs.org/) — Runtime; 24.6.0 adds system CA support, Zstd dictionaries and keepAliveTimeoutBuffer. · area: runtime
- [Oxlint](https://oxc.rs/) — Rust-based linter; type-aware linting in preview. · area: build-tooling
- [Express](https://expressjs.com/) — Web framework, gaining direct support on Cloudflare Workers. · area: web-frameworks
- [Hono](https://hono.dev/) — Multi-runtime web framework mentioned as the Workers-native alternative. · area: web-frameworks
- [Prisma](https://github.com/prisma/prisma) — TypeScript ORM; 6.14 released, and featured in a webhook data-loss incident. · area: databases-orms
- [looks-same](https://github.com/gemini-testing/looks-same) — Perceptual image comparison for visual regression tests. · area: testing
- [zx](https://github.com/google/zx) — Shell scripting with Node; 8.8 improves piping. · area: cli-terminal
- [Pyodide](https://pyodide.org/en/stable/index.html) — Python on WebAssembly, runnable from Node. · area: runtime
- [QuickJS Sandbox](https://github.com/sebastianwessel/quickjs) — Sandboxed JS/TS execution on QuickJS; 3.0 released. · area: security
- [YIKES](https://github.com/psema4/yikes) — LLM-powered text adventure engine. · area: ai-llm
- [NVM Desktop](https://github.com/1111mp/nvm-desktop) — GUI Node version manager; 4.1 released. · area: devops-infra
- [fdir](https://github.com/thecodrr/fdir) — Fast directory crawler and globber; 6.5 adds ESM. · area: utilities
- [strong-soap](https://github.com/loopbackio/strong-soap) — SOAP client with mock server; 5.0 released. · area: http-networking
- [Ghost](https://ghost.org/changelog/6/) — Node publishing platform; 6.0 released. · area: web-frameworks
- [fastify](https://github.com/fastify/fastify) — Web framework; 5.5 released. · area: web-frameworks
- [crypto-es](https://github.com/entronad/crypto-es) — Cryptography algorithms; 3.0 released. · area: security
- [undici](https://github.com/nodejs/undici) — Node's HTTP client; 7.14 released. · area: http-networking
- [soap](https://github.com/vpulim/node-soap) — SOAP client and server; 1.3 released. · area: http-networking
- [ESLint](https://eslint.org/) — Linter; 9.33.0 released. · area: build-tooling

## Worth learning next

- Background job design in Node: Sidequest vs BullMQ, retries, idempotency and dashboards.
- Validating webhook payloads (schema validation before the ORM) to avoid destructive queries on missing fields.
- Using the OS certificate store with `NODE_USE_SYSTEM_CA` for services behind corporate TLS.

## Source

- Issue on the web: https://nodeweekly.com/issues/590
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/198c3827808ba189)
