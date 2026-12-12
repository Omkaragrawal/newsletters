---
title: "Node Weekly #399: Using Google Drive as a CMS?"
source: "Node Weekly"
date: 2021-07-29
topic: nodejs
tags: [node-weekly, worker-threads, websockets, monorepos, code-coverage]
link: "https://nodeweekly.com/issues/399"
gmail_thread: "17af3347374d8a6f"
---

## Summary

This issue opens with a practical guide to running CPU-bound work on worker threads and the ws 8.0 WebSocket release. Articles cover using Google Drive as a content source, simple monorepos with npm workspaces and TypeScript project references, and Microsoft's Beachball for automated version bumps, followed by a batch of utility libraries such as Globby 12, c8 and xmlbuilder2.

## Key takeaways

- Move CPU-heavy work to worker threads so it doesn't block the event loop; the guide shows a practical pattern.
- ws 8.0 is a major release of the WebSocket library with an ES module wrapper; review its release notes before upgrading.
- npm workspaces plus TypeScript project references give a two-package monorepo without extra tooling.
- Beachball automates npm publishing with changelog generation and zero-config semver bumps.
- c8 produces Istanbul-compatible coverage from Node's built-in V8 coverage, with no code instrumentation.
- node-stream-zip reads ZIP archives in chunks to keep memory low; Flan snapshots and shares Postgres dumps through git.

## Links

### Top stories

- [Running CPU-Bound Tasks in Node with Worker Threads](https://yarin.dev/nodejs-cpu-bound-tasks-worker-threads/) — Yarin Ronel's practical guide to working around Node's single thread with worker threads. (summary from the issue)
- [ws 8.0 release](https://github.com/websockets/ws/releases/tag/8.0.0) — Major release of the mature WebSocket client and server, improving developer experience and adding an ES module wrapper. (summary from the issue)

### Articles and news

- [Using Google Drive as a CMS](https://css-tricks.com/using-google-drive-as-a-cms/) — Nathan Babcock keeps site content in Google Drive and renders it through the Drive API with Node. (summary from the issue)
- [Simple Monorepos via npm Workspaces and TypeScript Project References](https://2ality.com/2021/07/simple-monorepos.html) — Axel Rauschmayer sets up a two-package monorepo using only npm and TypeScript. (summary from the issue)
- [Microsoft Beachball](https://microsoft.github.io/beachball/) — A tool that automates npm publishing with changelogs and zero-config semantic version bumps. (summary from the issue)
- [Beachball GitHub repo](https://github.com/microsoft/beachball) — Source code for Beachball. (summary from the issue)
- [All You Need to Know About Netcat (nc)](https://blog.ikuamike.io/posts/2021/netcat/) — A guide to the netcat networking tool that ships with most POSIX systems. (summary from the issue)
- [How to Migrate Your App from Express to Fastify](https://simonplend.com/how-to-migrate-your-app-from-express-to-fastify/) — Simon Plenderleith's walkthrough of moving an Express app to Fastify, rerun from earlier. (summary from the issue)
- [Building a GraphQL Server in Next.js With Neo4j Aura and Vercel](https://www.youtube.com/watch?v=XVhdpP2GtPQ) — William Lyon's video tutorial on a GraphQL server built with these tools. (summary from the issue)

### Code and tools

- [xmlbuilder2 3.0](https://github.com/oozcitak/xmlbuilder2) — Builds XML from JavaScript objects or chained calls, and parses and serializes XML. (summary from the issue)
- [Globby 12.0](https://github.com/sindresorhus/globby) — Returns paths matching an array of globs, with negation and .gitignore support. (summary from the issue)
- [Junk 4.0](https://github.com/sindresorhus/junk) — Filters OS junk files such as .DS_Store and thumbs.db out of directory listings. (summary from the issue)
- [Insight](https://github.com/yeoman/insight) — Lets a CLI tool report anonymous usage metrics to analytics services; the issue notes the privacy concern. (summary from the issue)
- [node-stream-zip 1.14.0](https://github.com/antelle/node-stream-zip) — Reads ZIP archives chunk by chunk to keep memory use low. (summary from the issue)
- [Flan](https://www.npmjs.com/package/@sdelements/flan) — Wraps Postgres dump and restore to save, load and share database snapshots via git. (summary from the issue)
- [ttf2woff](https://github.com/fontello/ttf2woff) — Converts TTF fonts to WOFF. (summary from the issue)
- [c8 v7.8.0](https://github.com/bcoe/c8) — Coverage reports from Node's built-in coverage, compatible with Istanbul reporters. (summary from the issue)
- [O-Stream](https://gitlab.com/itayronen/o-stream) — A TypeScript-friendly interface for working with Node streams. (summary from the issue)

## Packages and tools

- [ws](https://github.com/websockets/ws) — WebSocket client and server; 8.0 adds an ES module wrapper. · area: http-networking
- [npm](https://www.npmjs.com/package/npm) — Package manager, here used for workspaces. · area: build-tooling
- [typescript](https://www.npmjs.com/package/typescript) — TypeScript compiler with project references. · area: build-tooling
- [beachball](https://github.com/microsoft/beachball) — Semantic version bumper and publisher. · area: build-tooling
- [netcat](https://blog.ikuamike.io/posts/2021/netcat/) — Classic command-line networking tool. · area: cli-terminal
- [fastify](https://www.npmjs.com/package/fastify) — Web framework, migration target from Express. · area: web-frameworks
- [xmlbuilder2](https://github.com/oozcitak/xmlbuilder2) — XML builder and parser; 3.0. · area: utilities
- [globby](https://github.com/sindresorhus/globby) — Glob matching; 12.0. · area: utilities
- [junk](https://github.com/sindresorhus/junk) — Filters OS junk files; 4.0. · area: utilities
- [insight](https://github.com/yeoman/insight) — Usage metrics for CLI tools. · area: observability
- [node-stream-zip](https://github.com/antelle/node-stream-zip) — Streaming ZIP reader; 1.14.0. · area: utilities
- [@sdelements/flan](https://www.npmjs.com/package/@sdelements/flan) — Postgres snapshot tool. · area: databases-orms
- [ttf2woff](https://github.com/fontello/ttf2woff) — TTF to WOFF converter. · area: utilities
- [c8](https://github.com/bcoe/c8) — Native V8 code coverage; 7.8.0. · area: testing
- [o-stream](https://gitlab.com/itayronen/o-stream) — TypeScript interface for Node streams. · area: utilities

## Worth learning next

- npm workspaces with TypeScript project references for a small monorepo.
- Native V8 coverage with c8 instead of Istanbul instrumentation.

## Source

- Issue on the web: https://nodeweekly.com/issues/399
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17af3347374d8a6f)
