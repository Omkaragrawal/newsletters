---
title: "Node Weekly #483: Performance with Rust-y Node addons"
source: "Node Weekly"
date: 2023-04-25
topic: nodejs
tags: [node-weekly, rust, grpc, supply-chain-security, postgres]
link: "https://nodeweekly.com/issues/483"
gmail_thread: "187b8826b5188e29"
---

## Summary

Processing a CSV file several times faster by moving the work into a Rust addon built with NAPI-RS leads this issue, followed by Dopt's write-up of a gRPC microservice built with Node and Connect. Supply-chain security features twice: Sandworm dissects five malicious npm packages and their install scripts, and GitHub launches npm package provenance from Actions. Also covered are the Node 20 permission model docs, Postgres triggers, a stateless Dockerized Node app, and tools like Linker.js, SuperTest and chalk-animation.

## Key takeaways

- NAPI-RS builds pre-compiled Rust addons for Node; moving CPU-heavy parsing like CSV into Rust can give several-fold speedups.
- Connect provides gRPC-compatible libraries that make building gRPC services in Node and TypeScript more approachable.
- Malicious npm packages often do their damage in install scripts; disabling or reviewing lifecycle scripts reduces exposure.
- npm package provenance, published from GitHub Actions, records which repo and workflow built a package so consumers can verify it.
- Postgres triggers can move some backend logic into the database, running automatically on table events.
- SuperTest chains HTTP requests and assertions for testing Node servers and supports HTTP/2.

## Links

- [How to Process a CSV File Faster in Node with Rust and NAPI-RS](https://www.alxolr.com/articles/how-to-process-a-csv-file-five-times-faster-in-node-js-with-rust-and-napi-rs) — Alexandru Olaru speeds up CSV processing by writing the hot path as a pre-compiled Rust addon with NAPI-RS. (summary from the issue)
- [Building a Modern gRPC Microservice with Node and Connect](https://blog.dopt.com/building-a-modern-grpc-powered-microservice) — Joe McKenney explains how Dopt built an internal gRPC microservice using Node and the Connect libraries. (summary from the issue)
- [Dissecting npm Malware: Five Packages and Their Evil Install Scripts](https://blog.sandworm.dev/dissecting-npm-malware-five-packages-and-their-evil-install-scripts) — Gabi Dobocan analyses five malicious npm packages and how their install scripts attack. (summary from the issue)
- [GitHub Introduces npm Package Provenance](https://github.blog/2023-04-19-introducing-npm-package-provenance/) — GitHub Actions can now publish provenance that links a package to the repo and workflow that built it. (summary from the issue)

### In brief

- [NodeSource and GitHub partner on Node.js security](https://nodesource.com/blog/strengthening-nodejs-security) — NodeSource plans to bring its certified modules features into GitHub Actions. (summary from the issue)
- [Node.js 20 permissions model docs](https://nodejs.org/api/permissions.html#permissions) — Full documentation for Node 20's experimental permission model. (summary from the issue)

### Articles

- [How Postgres Triggers Can Simplify Your Backend Development](https://themythicalengineer.com/how-postgres-triggers-can-simplify-your-backend-development.html) — Explains how triggers run automatically on table events so some backend logic can live in the database. (summary from the issue)
- [Building and Dockerizing a Node App with Stateless Architecture](https://www.smashingmagazine.com/2023/04/building-dockerizing-nodejs-app-stateless-architecture-kinsta/) — Smashing Magazine builds a stateless Node app in Docker and deploys it on Kinsta. (summary from the issue)
- [How to Install Node.js 20 on Ubuntu 20.04 LTS](https://joshtronic.com/2023/04/23/how-to-install-nodejs-20-on-ubuntu-2004-lts/) — Josh Sherman's step-by-step install guide. (summary from the issue)

### Code and tools

- [Linker.js: Access C, C++, Rust and Go Libraries from Node](https://github.com/bitair-org/linker.js) — A dynamic linker that lets Node call any C-shared library, currently Linux only. (summary from the issue)
- [SuperTest: HTTP Assertions Made Easy](https://github.com/ladjs/supertest) — A fluent API for chaining HTTP requests and assertions, built on superagent with HTTP/2 support. (summary from the issue)
- [chalk-animation](https://github.com/bokub/chalk-animation) — Adds rainbow, pulse, glitch and other animated effects to terminal text. (summary from the issue)
- [npm-publish 2.0 release](https://github.com/JS-DevTools/npm-publish/releases/tag/v2.0.0) — Major release of the GitHub Action for publishing to npm. (summary from the issue)
- [Prisma 4.13 release](https://github.com/prisma/prisma/releases/tag/4.13.0) — New release of the Prisma ORM. (summary from the issue)

## Packages and tools

- [@napi-rs/cli](https://www.npmjs.com/package/@napi-rs/cli) — NAPI-RS tooling for building pre-compiled Rust addons for Node. · area: build-tooling
- [Linker.js](https://github.com/bitair-org/linker.js) — Calls C-shared libraries (C, C++, Rust, Go) from Node; Linux only. · area: runtime
- [SuperTest](https://github.com/ladjs/supertest) — HTTP assertions for testing servers. · area: testing
- [superagent](https://github.com/ladjs/superagent) — HTTP client SuperTest builds on. · area: http-networking
- [chalk-animation](https://github.com/bokub/chalk-animation) — Animated terminal text effects. · area: cli-terminal
- [p-map](https://github.com/sindresorhus/p-map) — Concurrency-limited promise mapping; 6.0 released. · area: utilities
- [lowdb](https://github.com/typicode/lowdb) — Simple local JSON database; 6.0 released. · area: databases-orms
- [npm-publish](https://github.com/JS-DevTools/npm-publish) — GitHub Action to publish packages to npm; 2.0 released. · area: devops-infra
- [docx](https://github.com/dolanmiu/docx) — Creates .docx files from JavaScript; 8.0.3 released. · area: utilities
- [file-type](https://github.com/sindresorhus/file-type) — Detects file type from a Buffer; 18.3 released. · area: utilities
- [xmlbuilder2](https://github.com/oozcitak/xmlbuilder2) — XML builder library; 3.1 released. · area: utilities
- [grammY](https://github.com/grammyjs/grammY) — Telegram bot framework; 1.16 released. · area: utilities
- [Mongoose](https://github.com/Automattic/mongoose) — MongoDB object modeling; 7.0.5 released. · area: databases-orms
- [Prisma](https://github.com/prisma/prisma) — ORM for Node and TypeScript; 4.13 released. · area: databases-orms

## Worth learning next

- When to write a native addon (NAPI-RS) versus worker threads for CPU-heavy Node work.
- Publishing internal and public packages with npm provenance from CI.

## Source

- Issue on the web: https://nodeweekly.com/issues/483
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/187b8826b5188e29)
