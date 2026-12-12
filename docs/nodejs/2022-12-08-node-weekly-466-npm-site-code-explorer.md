---
title: "Node Weekly #466: The official npm site gets a code explorer"
source: "Node Weekly"
date: 2022-12-08
topic: nodejs
tags: [node-weekly, npm, supply-chain-security, prisma, testing, openai]
link: "https://nodeweekly.com/issues/466"
gmail_thread: "184f2bc756e9595a"
---

## Summary

GitHub adds granular access tokens for npm publishing and a code explorer on npmjs.com for browsing a package's files before installing. Yoni Goldberg asks whether Prisma beats traditional ORMs, alongside a production experience report, and a large repo collects 40+ integration test best practices. Other items cover TypeScript setup, an OpenAI image generator, gRPC versus GraphQL, and tools like node-calls-python, Pechkin, pdfreader, chatgpt-api and a fun corner of terminal text effects.

## Key takeaways

- npm granular access tokens can be scoped to specific packages, scopes and permissions with expiry, which is safer for CI publishing.
- npmjs.com's Code tab lets you inspect a package's published files before installing it.
- Prisma is a solid choice for some use cases but not a universal default; weigh its query engine and abstraction trade-offs.
- Integration tests should exercise the real API and database with realistic setup; the best-practices repo shows patterns for Jest, Mocha, Express, Fastify and Nest.
- gRPC suits internal service-to-service calls; GraphQL suits flexible client-driven queries.
- node-calls-python runs Python in-process from Node, useful for ML libraries.

## Links

### Top stories

- [New npm Features for Secure Publishing and Safe Consumption](https://github.blog/2022-12-06-new-npm-features-for-secure-publishing-and-safe-consumption/) — GitHub adds granular access tokens for publishing and a code explorer for viewing package contents on npmjs.com. (summary from the issue)
- [About granular access tokens](https://docs.npmjs.com/about-access-tokens#about-granular-access-tokens) — npm docs on the new token type. (summary from the issue)
- [npm code explorer example](https://www.npmjs.com/package/npm?activeTab=explore) — The code explorer tab on the npm package page. (summary from the issue)
- [Exploring an oddly named package](https://www.npmjs.com/package/aaaaaaaaaaaa?activeTab=explore) — The editor's tip: the explorer is handy for seeing what junk packages contain. (summary from the issue)

### Articles

- [Is Prisma Better Than Your 'Traditional' ORM?](https://practica.dev/blog/is-prisma-better-than-your-traditional-orm/) — Yoni Goldberg argues Prisma isn't a universal default but is a solid pick for some use cases. (summary from the issue)
- [Prisma](https://www.prisma.io/) — The ORM's homepage. (summary from the issue)
- [Practica](https://github.com/practicajs/practica) — Goldberg's Node starter and best-practices project. (summary from the issue)
- [Notes on using Prisma in production](https://jackpordi.com/posts/prisma-in-production) — Jack Pordi's balanced look at Prisma's pros and cons in production. (summary from the issue)
- [How to Setup Node.js with TypeScript in 2023](https://www.youtube.com/watch?v=H91aqUHn8sE) — A four-minute primer on running TypeScript with Node. (summary from the issue)
- [Build an AI Image Generator with OpenAI and Node.js](https://www.youtube.com/watch?v=fU4o_BKaUZE) — A 35-minute video integrating OpenAI's DALL-E 2 image API into a Node app. (summary from the issue)
- [DALL-E 2](https://openai.com/dall-e-2/) — OpenAI's image generation model used in the video. (summary from the issue)
- [40+ Node.js Integration Test Best Practices](https://github.com/testjavascript/nodejs-integration-tests-best-practices) — Component and integration testing patterns with a demo app and examples for Jest, Mocha, Express, Fastify and Nest. (summary from the issue)
- [When to Use gRPC vs GraphQL](https://stackoverflow.blog/2022/11/28/when-to-use-grpc-vs-graphql/) — Compares the two API protocols and where each fits best. (summary from the issue)

### Code and tools

- [node-calls-python](https://github.com/hmenyus/node-calls-python) — Calls Python from Node without spawning processes, handy for Python's ML tools. (summary from the issue)
- [Pechkin](https://www.npmjs.com/package/pechkin) — A fast, async file upload handler on busboy that writes no temp files and can replace Multer. (summary from the issue)
- [busboy](https://www.npmjs.com/package/busboy) — The multipart parser Pechkin builds on. (summary from the issue)
- [Multer](https://github.com/expressjs/multer) — The Express upload middleware Pechkin can replace. (summary from the issue)
- [pdfreader 3.0](https://github.com/adrienjoly/npm-pdfreader) — Reads text and tables from PDFs with column detection and rule-based parsing. (summary from the issue)
- [Snapstub](https://github.com/ruyadorno/snapstub) — Snapshots remote API responses and serves them locally as a mock server. (summary from the issue)
- [chatgpt-api](https://github.com/transitive-bullshit/chatgpt-api) — A Node client for ChatGPT via an unofficial API the author expects may break. (summary from the issue)
- [chatgpt-api projects list](https://github.com/transitive-bullshit/chatgpt-api#projects) — Projects already built on the client. (summary from the issue)
- [Odiff](https://github.com/dmtrKovalenko/odiff) — A CLI and Node library for very fast pixel-by-pixel image diffs across PNG, JPG and more. (summary from the issue)

### Quick bytes

- [Unfurl 6.1](https://github.com/jacktuck/unfurl) — Metadata scraper for oEmbed, Open Graph and more. (summary from the issue)
- [better-sqlite3 8.0.1](https://github.com/WiseLibs/better-sqlite3) — Fast, simple SQLite3 library. (summary from the issue)
- [node-geo-tz 7.0.6](https://github.com/evansiroky/node-geo-tz) — Time zone from latitude and longitude. (summary from the issue)
- [Mercurius 11.4](https://github.com/mercurius-js/mercurius) — GraphQL servers on Fastify. (summary from the issue)
- [Light My Request 5.8](https://github.com/fastify/light-my-request) — Fake HTTP injection. (summary from the issue)

### Fun text effects corner

- [gradient-string](https://github.com/bokub/gradient-string) — Colour gradients in terminal output. (summary from the issue)
- [cfonts](https://github.com/dominikwilkowski/cfonts) — Eye-catching text banners for terminal apps. (summary from the issue)

## Packages and tools

- [npm](https://github.blog/2022-12-06-new-npm-features-for-secure-publishing-and-safe-consumption/) — Registry and CLI; adds granular access tokens and a code explorer. · area: security
- [prisma](https://www.prisma.io/) — Node and TypeScript ORM weighed against traditional ORMs. · area: databases-orms
- [practica](https://github.com/practicajs/practica) — Node starter generator with best practices built in. · area: web-frameworks
- [OpenAI API](https://openai.com/dall-e-2/) — DALL-E 2 image generation used from Node. · area: ai-llm
- [node-calls-python](https://github.com/hmenyus/node-calls-python) — In-process Python calls from Node. · area: utilities
- [pechkin](https://www.npmjs.com/package/pechkin) — Async file upload handling on busboy. · area: web-frameworks
- [busboy](https://www.npmjs.com/package/busboy) — Streaming multipart form parser. · area: http-networking
- [multer](https://github.com/expressjs/multer) — Express multipart upload middleware. · area: web-frameworks
- [pdfreader](https://github.com/adrienjoly/npm-pdfreader) — PDF text and table extraction; 3.0 released. · area: utilities
- [snapstub](https://github.com/ruyadorno/snapstub) — Snapshot-based local API mocks. · area: testing
- [chatgpt](https://github.com/transitive-bullshit/chatgpt-api) — Unofficial Node client for ChatGPT. · area: ai-llm
- [odiff](https://github.com/dmtrKovalenko/odiff) — Fast pixel-by-pixel image diffing. · area: testing
- [unfurl.js](https://github.com/jacktuck/unfurl) — Metadata scraper; 6.1 released. · area: utilities
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite3 library; 8.0.1 released. · area: databases-orms
- [geo-tz](https://github.com/evansiroky/node-geo-tz) — Time zone lookup; 7.0.6 released. · area: utilities
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL for Fastify; 11.4 released. · area: web-frameworks
- [light-my-request](https://github.com/fastify/light-my-request) — HTTP injection; 5.8 released. · area: testing
- [gradient-string](https://github.com/bokub/gradient-string) — Terminal colour gradients. · area: cli-terminal
- [cfonts](https://github.com/dominikwilkowski/cfonts) — Terminal text banners. · area: cli-terminal

## Worth learning next

- Switching CI publishing to npm granular access tokens with minimal scope.
- Integration testing Node APIs against a real database in Docker.

## Source

- Issue on the web: https://nodeweekly.com/issues/466
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/184f2bc756e9595a)
