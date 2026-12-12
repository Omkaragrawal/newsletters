---
title: "Node Weekly #496: The Node.js best practices list gets a 2023 update"
source: "Node Weekly"
date: 2023-07-25
topic: nodejs
tags: [node-weekly, best-practices, nodejs-releases, npm-security, cli-apps, llm]
link: "https://nodeweekly.com/issues/496"
gmail_thread: "1898d918138e3d82"
---

## Summary

The long-running Node.js Best Practices list got a 2023 refresh with modern library picks, and Node 18.17.0 LTS brought the faster Ada URL parser and better Web Crypto support. The issue also covers Microsoft's TypeChat for typed LLM responses, a proposal and PR for native `.env` support in Node, Bun 0.7, a North Korea-linked npm attack, and tools such as Ink 4.3, Necord and MailDev.

## Key takeaways

- The Node.js Best Practices repo keeps its topics but updates library recommendations for 2023.
- Node v18.17.0 LTS adds Ada 2.0 (WHATWG URL parser) and improved Web Crypto; v20.5.0 is a quiet release.
- Native `.env` file support for Node has moved from a discussion to an open pull request.
- TypeChat uses TypeScript types to get structured, predictable responses from LLMs.
- pkg-size.dev installs a package in a browser WebContainer to show its true size with dependencies.
- Bun 0.7 improves Node compatibility, Vite support and Web Workers, and adds `--smol` for low-memory environments.

## Links

- [The Node.js Best Practices List: 2023 Edition](https://github.com/goldbergyoni/nodebestpractices) — The well-known best practices repo, refreshed for 2023 with updated library recommendations (summary from the issue)
- [Introducing TypeChat](https://microsoft.github.io/TypeChat/blog/introducing-typechat/) — Microsoft's approach to turning free-form LLM output into typed, predictable data (summary from the issue)
- [Node v18.17.0 (LTS)](https://nodejs.org/en/blog/release/v18.17.0) — LTS release adding Ada 2.0 for URL parsing and better Web Crypto API support (summary from the issue)
- [Node v20.5.0 (Current)](https://nodejs.org/en/blog/release/v20.5.0) — A Current release without notable new features (summary from the issue)
- [pkg-size](https://pkg-size.dev/) — Shows an npm package's real installed size, dependencies included, by installing it in a browser WebContainer (summary from the issue)
- [Generating JS and Python SDKs from a Canonical Rust SDK](https://postgresml.org/blog/how-we-generate-javascript-and-python-sdks-from-our-canonical-rust-sdk) — PostgresML explains how it produces JavaScript and Python libraries from one Rust core (summary from the issue)
- [Content-Security-Policy (CSP) Testing Using Cypress](https://glebbahmutov.com/blog/csp-testing-using-cypress/) — Gleb Bahmutov tests a site's CSP rules with Cypress (summary from the issue)
- [Using npm Workspaces with Docker](https://nathanfries.com/posts/docker-npm-workspaces/) — Nathan Fries on building Docker images for a monorepo that uses npm workspaces (summary from the issue)

### Asides

- [Bun v0.7.0](https://bun.sh/blog/bun-v0.7.0) — Bun release with better Node compatibility, Vite support, Web Workers and a `--smol` low-memory mode (summary from the issue)
- [Native .env support discussion](https://github.com/orgs/nodejs/discussions/44975) — The Node discussion asking for built-in `.env` file loading (summary from the issue)
- [PR: native .env support](https://github.com/nodejs/node/pull/48890) — The pull request that implements `.env` loading in Node (summary from the issue)
- [Pretty TypeScript Errors](https://marketplace.visualstudio.com/items?itemName=yoavbls.pretty-ts-errors) — VS Code extension that formats long TypeScript errors so they are easier to read (summary from the issue)
- [June's sophisticated npm attack attributed to North Korea](https://blog.phylum.io/junes-sophisticated-npm-attack-attributed-to-north-korea/) — Phylum's report linking a multi-stage malicious npm campaign to North Korea (summary from the issue)

### Code and tools

- [Ink](https://github.com/vadimdemedes/ink) — React renderer for the terminal for building interactive CLI apps; 4.3 released (summary from the issue)
- [Necord](https://necord.org/) — Framework for Discord bots built on Nest and Discord.js, with example apps (summary from the issue)
- [MailDev](https://maildev.github.io/maildev/) — Local SMTP server plus web UI to preview outgoing emails during development (summary from the issue)
- [fast-png](https://github.com/image-js/fast-png) — Pure JavaScript PNG decoder and encoder; 6.2 released (summary from the issue)
- [brotli-wasm](https://github.com/httptoolkit/brotli-wasm) — Brotli compression and decompression via WebAssembly for Node and browsers; 2.0 released (summary from the issue)
- [Jasmine 5.1 release notes](https://github.com/jasmine/jasmine/blob/main/release_notes/5.1.0.md) — Release notes for the Jasmine testing framework (summary from the issue)
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — Friendlier SQLite3 bindings; 8.5 released (summary from the issue)
- [BullMQ](https://github.com/taskforcesh/bullmq) — Queue and job processing library; 4.6 released (summary from the issue)
- [AdminJS](https://adminjs.co/) — Admin panel for Node web apps; 7.1 released (summary from the issue)
- [Mongoose 7.4.0 release](https://github.com/Automattic/mongoose/releases/tag/7.4.0) — MongoDB object modelling release (summary from the issue)
- [Typegoose](https://github.com/typegoose/typegoose) — Define Mongoose models with TypeScript classes; 11.4 released (summary from the issue)
- [LDAPts](https://github.com/ldapts/ldapts) — TypeScript LDAP client; 5.0 released (summary from the issue)
- [oclif](https://github.com/oclif/oclif) — CLI framework; 3.10.0 released (summary from the issue)
- [pnpm 8.6.10 release](https://github.com/pnpm/pnpm/releases/tag/v8.6.10) — Patch release of pnpm (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v18.17.0) — Runtime; 18.17.0 LTS adds Ada 2.0 and Web Crypto improvements, 20.5.0 released. · area: runtime
- [typechat](https://www.npmjs.com/package/typechat) — Microsoft library for type-safe LLM responses. · area: ai-llm
- [pkg-size](https://pkg-size.dev/) — Measures an npm package's installed size. · area: build-tooling
- [cypress](https://www.npmjs.com/package/cypress) — End-to-end testing tool used to test CSP. · area: testing
- [Bun](https://bun.sh/) — Alternative runtime; 0.7 adds --smol and better Node compatibility. · area: runtime
- [Pretty TypeScript Errors](https://marketplace.visualstudio.com/items?itemName=yoavbls.pretty-ts-errors) — VS Code extension for readable TypeScript errors. · area: build-tooling
- [ink](https://github.com/vadimdemedes/ink) — React for CLIs; 4.3 released. · area: cli-terminal
- [necord](https://github.com/necordjs/necord) — Discord bot framework on Nest and Discord.js. · area: web-frameworks
- [discord.js](https://www.npmjs.com/package/discord.js) — Discord API library Necord builds on. · area: http-networking
- [maildev](https://maildev.github.io/maildev/) — SMTP server and web UI for testing emails. · area: testing
- [fast-png](https://github.com/image-js/fast-png) — PNG encoder and decoder; 6.2 released. · area: utilities
- [brotli-wasm](https://github.com/httptoolkit/brotli-wasm) — WebAssembly Brotli codec; 2.0 released. · area: utilities
- [jasmine](https://github.com/jasmine/jasmine) — Testing framework; 5.1 released. · area: testing
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite3 bindings; 8.5 released. · area: databases-orms
- [bullmq](https://github.com/taskforcesh/bullmq) — Job queue; 4.6 released. · area: messaging-queues
- [adminjs](https://adminjs.co/) — Admin panel; 7.1 released. · area: web-frameworks
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 7.4 released. · area: databases-orms
- [@typegoose/typegoose](https://github.com/typegoose/typegoose) — TypeScript classes for Mongoose models; 11.4 released. · area: databases-orms
- [ldapts](https://github.com/ldapts/ldapts) — LDAP client; 5.0 released. · area: http-networking
- [oclif](https://github.com/oclif/oclif) — CLI framework; 3.10.0 released. · area: cli-terminal
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 8.6.10 released. · area: build-tooling

## Worth learning next

- Review your service against the updated Node.js Best Practices list.
- Try TypeChat-style schema validation for LLM output in a small prototype.
- Learn how multi-stage npm malware campaigns work and how to spot them.

## Source

- Issue on the web: https://nodeweekly.com/issues/496
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1898d918138e3d82)
