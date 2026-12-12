---
title: "Node Weekly #533: The Node.js Advocacy Ambassador program?"
source: "Node Weekly"
date: 2024-05-21
topic: nodejs
tags: [node-weekly, nodejs-releases, pagination, background-jobs, web-scraping, documentation]
link: "https://nodeweekly.com/issues/533"
gmail_thread: "18f9bfc9bf8531f1"
---

## Summary

Node 22.2.0 is a smaller release focused on bug fixes, developer experience, ESLint v9 readiness and a new `--inspect-wait` flag. The issue also covers documenting JavaScript packages with JSDoc, a GitHub activity feed with Socket.io, Drizzle ORM with Postgres in NestJS, offset versus cursor pagination, RAG note-taking, BullMQ background jobs, a draft Node.js Advocacy Ambassador programme, and tools like Jira.js 4, Crawlee 3.10 and env-var.

## Key takeaways

- Node 22.2.0 adds `--inspect-wait`, which waits for a debugger to attach before running.
- Node's internal ESLint rules are being prepared for ESLint v9.
- Cursor-based pagination avoids the performance and consistency problems offset pagination has on large Postgres tables.
- BullMQ gives reliable, retryable background task execution backed by Redis.
- Playwright request interception can skip unneeded resources to make tests and scrapers faster.
- The Node project is drafting an annual Advocacy Ambassador programme; it was not final yet.
- env-var 7.5 validates, sanitises and coerces environment variables with no dependencies.

## Links

- [Node v22.2.0 (Current) Released](https://nodejs.org/en/blog/release/v22.2.0) — Bug fixes, developer experience work, ESLint v9 prep and the `--inspect-wait` flag. (summary from the issue)
- [Node v22.0.0](https://nodejs.org/en/blog/release/v22.0.0) — The earlier, larger Node 22 release. (summary from the issue)
- [Node v22.1.0](https://nodejs.org/en/blog/release/v22.1.0) — The previous feature release. (summary from the issue)
- [Node's ESLint rules](https://github.com/nodejs/node/tree/main/tools/eslint-rules) — Custom lint rules used in the Node codebase. (summary from the issue)
- [ESLint v9.0.0 released](https://eslint.org/blog/2024/04/eslint-v9.0.0-released/) — The ESLint major release Node is preparing for. (summary from the issue)
- [How to Document Your JavaScript Package](https://deno.com/blog/document-javascript-package) — Deno on why docs matter and how to use JSDoc alongside code. (summary from the issue)
- [JSDoc](https://jsdoc.app/) — JSDoc documentation. (summary from the issue)
- [Building a GitHub Activity Feed with Node and Socket.io](https://knock.app/blog/building-a-github-activity-feed-with-nodejs-and-socket-io) — Receiving GitHub webhooks in Node and pushing notifications over WebSockets. (summary from the issue)
- [An Introduction to the Drizzle ORM with PostgreSQL](https://wanago.io/2024/05/20/api-nestjs-drizzle-orm-postgresql/) — Part 149 of a NestJS API series, introducing Drizzle with Postgres. (summary from the issue)
- [API with NestJS course](https://wanago.io/courses/api-with-nestjs/) — The full series. (summary from the issue)
- [NestJS](https://nestjs.com/) — The NestJS framework. (summary from the issue)
- [Speed Up Your Playwright Scripts with Request Interception](https://www.checklyhq.com/blog/speed-up-playwright-scripts-request-interception/) — Blocking unneeded resources to speed up tests and scraping. (summary from the issue)
- [Understanding Offset and Cursor-Based Pagination in Node](https://blog.appsignal.com/2024/05/15/understanding-offset-and-cursor-based-pagination-in-nodejs.html) — Compares the two pagination approaches with Postgres. (summary from the issue)
- [Building a Note-Taking App with RAG](https://thecodebarbarian.com/building-a-note-taking-app-with-rag.html) — Valeri Karpov's note app built on retrieval augmented generation. (summary from the issue)
- [Reliable background task execution using BullMQ and Node.js](https://gauravbytes.hashnode.dev/reliable-background-task-execution-using-bullmq-and-nodejs) — Running background jobs reliably with BullMQ. (summary from the issue)

### Quick bits

- [Node.js Advocacy Ambassador program draft](https://github.com/nodejs/node/blob/3de8e769265ed04821eb7c4905b7fd5dfaab7d2e/doc/contributing/advocacy-ambasador-program.md) — Draft plan to name yearly ambassadors who promote Node topics. (summary from the issue)
- [Node.js Next 10 survey](https://linuxfoundation.surveymonkey.com/r/nodenext10survey24) — Survey guiding core team decisions, closing 24 May. (summary from the issue)
- [2024 Stack Overflow developer survey](https://stackoverflow.az1.qualtrics.com/jfe/form/SV_6rJVT6XXsfTo1JI) — The annual developer survey, open until 7 June. (summary from the issue)

### Video

- [Learn with Me: Hono](https://www.youtube.com/watch?v=gY-TK33G6kQ) — Takuya Matsuyama works through the Hono web framework. (summary from the issue)
- [Inkdrop](https://www.inkdrop.app/) — The presenter's note-taking app. (summary from the issue)
- [Hono](https://hono.dev/) — The Hono web framework. (summary from the issue)

### Code and tools

- [Jira.js 4.0](https://github.com/MrRefactoring/jira.js) — Wrapper for Atlassian Jira's cloud APIs. (summary from the issue)
- [jira.js docs](https://mrrefactoring.github.io/jira.js/) — Library documentation. (summary from the issue)
- [Crawlee 3.10](https://crawlee.dev/) — Mature crawling and scraping library with switchable backends and JS rendering. (summary from the issue)
- [Crawlee quick start](https://crawlee.dev/docs/quick-start) — Getting started guide. (summary from the issue)
- [Crawlee on GitHub](https://github.com/apify/crawlee) — Source repository. (summary from the issue)
- [env-var](https://github.com/evanshortiss/env-var) — Dependency-free env var validation and type coercion, now 7.5. (summary from the issue)
- [env-var usage gist](https://gist.github.com/evanshortiss/0cb049bf676b6138d13384671dad750d) — Example usage. (summary from the issue)
- [VitePress 1.2](https://vitepress.dev/) — Markdown-focused static site generator on Vite and Vue. (summary from the issue)
- [Commander 12.1](https://github.com/tj/commander.js) — Long-standing CLI library kept up to date. (summary from the issue)

### Releases

- [Mongoose 8.4](https://github.com/Automattic/mongoose) — MongoDB object modelling. (summary from the issue)
- [Piscina 4.5](https://github.com/piscinajs/piscina) — Worker thread pool. (summary from the issue)
- [Prisma 5.14](https://github.com/prisma/prisma/releases/tag/5.14.0) — ORM release for Node and TypeScript. (summary from the issue)
- [Axios 1.7](https://github.com/axios/axios) — Promise-based HTTP client. (summary from the issue)
- [Gaxios 6.6](https://github.com/googleapis/gaxios) — Axios-like client on node-fetch. (summary from the issue)
- [Happy DOM 14.11](https://github.com/capricorn86/happy-dom) — Browser environment without a UI. (summary from the issue)
- [express-validator 7.1](https://github.com/express-validator/express-validator) — Express validation middleware built on validator.js. (summary from the issue)
- [validator.js](https://github.com/validatorjs/validator.js) — String validation library underneath express-validator. (summary from the issue)
- [Undici 6.18](https://github.com/nodejs/undici/releases/tag/v6.18.0) — Node's HTTP/1.1 client release. (summary from the issue)
- [ESLint v9.3.0](https://eslint.org/blog/2024/05/eslint-v9.3.0-released/) — ESLint release post. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v22.2.0) — Runtime; 22.2.0 adds --inspect-wait. · area: runtime
- [eslint](https://eslint.org/blog/2024/05/eslint-v9.3.0-released/) — Linter; v9 line, 9.3.0 released. · area: build-tooling
- [jsdoc](https://www.npmjs.com/package/jsdoc) — Generates docs from code comments. · area: build-tooling
- [socket.io](https://www.npmjs.com/package/socket.io) — Realtime WebSocket library used for the activity feed. · area: http-networking
- [drizzle-orm](https://www.npmjs.com/package/drizzle-orm) — TypeScript ORM used with Postgres and NestJS. · area: databases-orms
- [NestJS](https://nestjs.com/) — Server framework. · area: web-frameworks
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation; request interception speeds scripts. · area: testing
- [bullmq](https://www.npmjs.com/package/bullmq) — Redis-backed job queue. · area: messaging-queues
- [hono](https://hono.dev/) — Web-standards web framework. · area: web-frameworks
- [jira.js](https://github.com/MrRefactoring/jira.js) — Jira cloud API wrapper; 4.0 released. · area: utilities
- [crawlee](https://github.com/apify/crawlee) — Scraping and browser automation; 3.10 released. · area: http-networking
- [env-var](https://github.com/evanshortiss/env-var) — Environment variable validation; 7.5. · area: data-validation
- [vitepress](https://vitepress.dev/) — Static site generator; 1.2 released. · area: frontend-ui
- [commander](https://github.com/tj/commander.js) — CLI framework; 12.1 released. · area: cli-terminal
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.4 released. · area: databases-orms
- [piscina](https://github.com/piscinajs/piscina) — Worker thread pool; 4.5 released. · area: runtime
- [prisma](https://github.com/prisma/prisma/releases/tag/5.14.0) — ORM; 5.14 released. · area: databases-orms
- [axios](https://github.com/axios/axios) — HTTP client; 1.7 released. · area: http-networking
- [gaxios](https://github.com/googleapis/gaxios) — HTTP client; 6.6 released. · area: http-networking
- [happy-dom](https://github.com/capricorn86/happy-dom) — Headless DOM; 14.11 released. · area: testing
- [express-validator](https://github.com/express-validator/express-validator) — Express validation; 7.1 released. · area: data-validation
- [validator](https://github.com/validatorjs/validator.js) — String validators. · area: data-validation
- [undici](https://github.com/nodejs/undici/releases/tag/v6.18.0) — HTTP/1.1 client; 6.18 released. · area: http-networking

## Worth learning next

- Keyset (cursor) pagination in Postgres and how to build stable cursors.
- Designing idempotent, retryable background jobs with BullMQ.
- Debugging startup code with `--inspect-wait` and `--inspect-brk`.

## Source

- Issue on the web: https://nodeweekly.com/issues/533
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18f9bfc9bf8531f1)
