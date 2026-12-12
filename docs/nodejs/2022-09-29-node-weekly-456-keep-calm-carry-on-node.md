---
title: "Node Weekly #456: Keep calm and carry on (using Node)"
source: "Node Weekly"
date: 2022-09-29
topic: nodejs
tags: [node-weekly, security-releases, nodejs-releases, sql, typescript]
link: "https://nodeweekly.com/issues/456"
gmail_thread: "183898404fff8d68"
---

## Summary

Fernando Doglio argues that neither Deno nor Bun is about to replace Node, and Node 18.10.0 adds strict Content-Length checking and `tee()` for byte streams. The September 23 security releases (14.20.1, 16.17.1, 18.9.1) fix DNS rebinding, request smuggling, weak WebCrypto key generation and an old OpenSSL config issue. Other items cover composable SQL with Slonik, heap allocations, type-level TypeScript and tools like create-t3-app and Tesseract.js 3.0.

## Key takeaways

- Upgrade to Node 14.20.1, 16.17.1 or 18.9.1+: they fix a macOS DNS rebinding bug, HTTP request smuggling via multi-line Transfer-Encoding headers, weak WebCrypto keygen randomness and an OpenSSL config path issue.
- Node 18.10.0 adds an http option to reject bodies whose length doesn't match Content-Length and `ReadableByteStream.tee()`.
- AWS App Runner now offers a managed Node 16 runtime.
- Slonik keeps queries as plain, composable SQL; Knex.js suits teams wanting more abstraction.
- The heap allocations article has factual errors; a V8 engineer posted corrections on Hacker News.
- create-t3-app scaffolds a type-safe Next.js project interactively; Tesseract.js 3.0 does OCR in 100+ languages.

## Links

### Featured

- [Don't Worry, Nobody is Replacing Node.js](https://blog.bitsrc.io/dont-worry-nobody-is-replacing-node-js-not-even-bun-and-even-less-deno-4e7148cff78) — Fernando Doglio argues Deno and Bun won't replace Node soon, and most Node skills transfer anyway. (summary from the issue)

### Releases

- [Node v18.10.0 (Current) Released](https://nodejs.org/en/blog/release/v18.10.0/) — Adds an http option enforcing Content-Length matching, `ReadableByteStream.tee()` and libnode progress for embedding on iOS. (summary from the issue)
- [PR #44378](https://github.com/nodejs/node/pull/44378) — One of the pull requests behind the 18.10.0 changes. (summary from the issue)
- [PR #44505](https://github.com/nodejs/node/pull/44505) — Another pull request behind the 18.10.0 changes. (summary from the issue)
- [PR #44210](https://github.com/nodejs/node/pull/44210) — A further pull request behind the 18.10.0 changes. (summary from the issue)

### Articles

- [Writing Composable SQL using JavaScript](https://contra.com/p/AqZWWoUB-writing-composable-sql-using-java-script) — Gajus Kuizinas favours plain SQL composed with Slonik, noting Knex.js suits those wanting more abstraction. (summary from the issue)
- [Slonik](https://github.com/gajus/slonik) — The Postgres client used in the article. (summary from the issue)
- [Knex.js query builder](https://knexjs.org/guide/query-builder.html) — Docs for the alternative query builder. (summary from the issue)

### Security

- [The September 23rd 2022 Security Releases](https://nodejs.org/en/blog/vulnerability/september-2022-security-releases/) — Node 14.20.1, 16.17.1 and 18.9.1 fix DNS rebinding on macOS, request smuggling, weak WebCrypto keygen and an io.js-era OpenSSL config issue. (summary from the issue)
- [Node v14.20.1](https://nodejs.org/en/blog/release/v14.20.1/) — The 14.x security release. (summary from the issue)
- [Node v16.17.1](https://nodejs.org/en/blog/release/v16.17.1/) — The 16.x security release. (summary from the issue)
- [Node v18.9.1](https://nodejs.org/en/blog/release/v18.9.1/) — The 18.x security release. (summary from the issue)
- [CVE-2022-32222: openssl.cnf read from an old build path on macOS](https://nodejs.org/en/blog/vulnerability/september-2022-security-releases/#node-18-reads-openssl-cnf-from-home-iojs-build-upon-startup-on-macos-medium-cve-2022-32222) — Details of the medium-severity issue where Node 18 read an OpenSSL config from an io.js build path on startup. (summary from the issue)

### In brief

- [AWS App Runner now offers a Node.js v16 managed runtime](https://aws.amazon.com/about-aws/whats-new/2022/09/aws-app-runner-supports-node-js-managed-runtime/) — AWS's managed service for running code without handling ops now supports Node 16. (summary from the issue)
- [AWS App Runner](https://aws.amazon.com/apprunner/) — The service's homepage. (summary from the issue)
- [N|Solid v4.8.2](https://nodesource.com/blog/announcing-NSolid-version-482) — A new release of NodeSource's production and observability-focused Node distribution. (summary from the issue)

### More articles

- [Type-Level TypeScript: The Basics](https://type-level-typescript.com/) — A guide to TypeScript's type system with challenges; the first three of eleven chapters are available. (summary from the issue)
- [Minimize Heap Allocations in Node.js](https://blog.appsignal.com/2022/09/28/minimize-heap-allocations-in-nodejs.html) — Useful big picture on heap allocations, though with some factual errors. (summary from the issue)
- [Hacker News corrections thread](https://news.ycombinator.com/item?id=33007398) — Where V8 team member Leszek Swirski corrected the article. (summary from the issue)
- [Building a Kanban Board with Node, React, and WebSockets](https://javascript.plainenglish.io/building-a-beautiful-kanban-board-with-node-js-react-and-websockets-d6114e187e10) — A tutorial building a Kanban board with Node, React and WebSockets. (summary from the issue)
- [Creating a Simple UDP Client and Server in Node](https://bipinparajuli.com.np/blog/create-udp-clinet-and-server-with-node.js) — A walkthrough of a basic UDP client and server with Node's dgram module. (summary from the issue)

### Code and tools

- [Online Tool to Translate i18next JSON Files](https://translate.i18next.com/) — Machine-translates i18next JSON files into other languages; output needs checking. (summary from the issue)
- [i18next](https://www.i18next.com/) — The internationalisation framework the files belong to. (summary from the issue)
- [textlint](https://textlint.github.io/) — A pluggable linter for natural language text and Markdown. (summary from the issue)
- [textlint playground](https://textlint.github.io/playground/) — Try textlint rules online. (summary from the issue)
- [create-t3-app](https://github.com/t3-oss/create-t3-app) — Interactive CLI that scaffolds an opinionated, full-stack, type-safe Next.js project. (summary from the issue)
- [create-t3-app screencast](https://www.youtube.com/watch?v=PbjHxIuHduU) — A 10-minute demo of the CLI by Theo. (summary from the issue)
- [Tesseract.js 3.0](https://tesseract.projectnaptha.com/) — Pure JavaScript OCR supporting over 100 languages. (summary from the issue)
- [Tesseract (C++)](https://github.com/tesseract-ocr/tesseract) — The original OCR engine Tesseract.js ports. (summary from the issue)
- [Tesseract.js GitHub repo](https://github.com/naptha/tesseract.js) — Source code for Tesseract.js. (summary from the issue)
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js) — Fast cross-platform access to ExifTool for reading embedded photo metadata from Node. (summary from the issue)
- [ws 8.9](https://github.com/websockets/ws) — A fast, well-tested WebSocket client and server. (summary from the issue)
- [Strapi 4.4](https://github.com/strapi/strapi) — An open-source headless CMS. (summary from the issue)
- [Prisma 4.4](https://github.com/prisma/prisma) — ORM for Node and TypeScript. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 18.10.0 adds Content-Length enforcement and byte stream tee, security releases 14.20.1, 16.17.1 and 18.9.1. · area: runtime
- [slonik](https://github.com/gajus/slonik) — Postgres client for composable plain SQL. · area: databases-orms
- [knex](https://knexjs.org/guide/query-builder.html) — SQL query builder for Node. · area: databases-orms
- [AWS App Runner](https://aws.amazon.com/apprunner/) — Managed container and code hosting; adds a Node 16 runtime. · area: devops-infra
- [N|Solid](https://nodesource.com/blog/announcing-NSolid-version-482) — NodeSource's observability-focused Node distribution; 4.8.2 released. · area: observability
- [i18next](https://www.i18next.com/) — Internationalisation framework, with an online JSON translation tool. · area: utilities
- [textlint](https://textlint.github.io/) — Pluggable text and Markdown linter. · area: utilities
- [create-t3-app](https://github.com/t3-oss/create-t3-app) — Scaffolds type-safe Next.js projects. · area: cli-terminal
- [tesseract.js](https://github.com/naptha/tesseract.js) — JavaScript OCR engine; 3.0 released. · area: utilities
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js) — Node access to ExifTool for image metadata. · area: utilities
- [ws](https://github.com/websockets/ws) — WebSocket client and server; 8.9 released. · area: http-networking
- [strapi](https://github.com/strapi/strapi) — Headless CMS; 4.4 released. · area: web-frameworks
- [prisma](https://github.com/prisma/prisma) — ORM; 4.4 released. · area: databases-orms

## Worth learning next

- HTTP request smuggling and how Node's parser defends against it.
- How V8 allocates on the heap and when objects escape to the old generation.

## Source

- Issue on the web: https://nodeweekly.com/issues/456
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/183898404fff8d68)
