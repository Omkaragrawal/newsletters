---
title: "Node Weekly #525: Ryan Dahl on Deno and the future of JavaScript"
source: "Node Weekly"
date: 2024-03-19
topic: nodejs
tags: [node-weekly, es-modules, typescript, worker-threads, data-validation, deno]
link: "https://nodeweekly.com/issues/525"
gmail_thread: "18e57369a65fa1b1"
---

## Summary

Joyee Cheung explains how experimental `require(esm)` support landed in Node, letting CommonJS code require synchronous ES modules. Matt Pocock and a long video show how to set up Node and Express projects with TypeScript in 2024, Ryan Dahl talks about Deno and JSR on the Stack Overflow podcast, and the rest covers worker threads, ESM versus CommonJS, Drizzle versus Prisma, Eta 3.4, VineJS and date-fns 3.6.

## Key takeaways

- Node gained experimental support for `require()` of synchronous ES modules, easing interop between CommonJS and ESM.
- Matt Pocock's guide covers building a Node app with pnpm, TypeScript and ES modules.
- Deno released deployctl, a CLI for Deno Deploy, and Bun's Windows support was close with 93% of tests passing.
- unplugin-parcel-macros brings Parcel and Bun build-time macros to webpack, Vite, Rollup, esbuild and Next.js.
- Worker threads let Node run JavaScript in parallel for CPU-heavy work.
- VineJS offers fast form and JSON validation with both runtime and static type safety, positioned as an alternative to Zod.

## Links

- [Bringing require(esm) to Node](https://joyeecheung.github.io/blog/2024/03/18/require-esm-in-node-js/) — Joyee Cheung on landing experimental support for requiring synchronous ES modules. (summary from the issue)
- [Node PR #51977](https://github.com/nodejs/node/pull/51977) — The pull request that added `require(esm)`. (summary from the issue)
- [Building a Node App with TypeScript](https://www.totaltypescript.com/typescript-and-node) — Matt Pocock sets up a Node app with pnpm, TypeScript and ES modules. (summary from the issue)
- [Setting up an Express.js App with TypeScript in 2024](https://www.youtube.com/watch?v=Be7X6QJusJA) — An hour-long video on a modern Express dev setup. (summary from the issue)

### In brief

- [Why the creator of Node.js created a new JavaScript runtime](https://stackoverflow.blog/2024/03/19/why-the-creator-of-node-js-r-created-a-new-javascript-runtime/) — Stack Overflow podcast with Ryan Dahl on Deno, JSR, edge functions and JavaScript's future. (summary from the issue)
- [Deno](https://deno.com/) — Deno's homepage. (summary from the issue)
- [deployctl](https://deno.com/blog/deployctl) — Deno's new CLI for working with Deno Deploy. (summary from the issue)
- [JSR video introduction](https://www.youtube.com/watch?v=gOfOSRertMA) — Six-minute video on why JSR exists and what it adds beyond npm. (summary from the issue)
- [JSR](https://jsr.io/) — The JSR registry. (summary from the issue)
- [Bun 1.0.33: Windows support is close](https://bun.sh/blog/bun-v1.0.33#windows-support-is-close) — Bun's Windows port passes 93% of tests. (summary from the issue)
- [Bun](https://bun.sh/) — Bun's homepage. (summary from the issue)

### Articles and videos

- [unplugin-parcel-macros](https://github.com/devongovett/unplugin-parcel-macros?tab=readme-ov-file) — Use Parcel and Bun build-time macros with other bundlers. (summary from the issue)
- [Parcel macros](https://parceljs.org/features/macros/) — Parcel's documentation for macros. (summary from the issue)
- [A Beginner's Guide to Worker Threads in Node](https://betterstack.com/community/guides/scaling-nodejs/nodejs-workers-explained/) — Intro to running JavaScript in parallel with worker threads. (summary from the issue)
- [worker_threads docs](https://nodejs.org/api/worker_threads.html) — Node's worker threads reference. (summary from the issue)
- [Parsing Hacker News 'Who's Hiring' threads with OpenAI and Node](https://www.jbernier.com/p?id=hn-who-is-hiring-chatgpt) — Jeremy Bernier extracts structured data from HN hiring threads with OpenAI. (summary from the issue)
- [Comparing ECMAScript Modules with CommonJS](https://wanago.io/2024/03/18/ecmascript-modules-esm-commonjs/) — Marcin Wanago compares the two module systems. (summary from the issue)
- [Is Drizzle Really Better Than Prisma?](https://www.youtube.com/watch?v=cTu9-C2rd-0) — Kyle Cook weighs Drizzle against Prisma. (summary from the issue)
- [Server Actions in Fastify](https://hire.jonasgalvez.com.br/2024/mar/04/server-actions-in-fastify/) — Jonas Galvez implements server actions in Fastify. (summary from the issue)

### Code and tools

- [Eta 3.4](https://eta.js.org/) — Lightweight, fast EJS-like template engine with ERB-style syntax for Node, Deno and browsers. (summary from the issue)
- [Eta on GitHub](https://github.com/eta-dev/eta) — Source repository. (summary from the issue)
- [VineJS](https://vinejs.dev/docs/introduction) — Fast validation library for form and JSON data with runtime and static types. (summary from the issue)
- [VineJS vs Zod](https://vinejs.dev/docs/introduction#why-should-i-use-vinejs-over-zod) — VineJS's explanation of how it differs from Zod. (summary from the issue)
- [date-fns 3.6](https://date-fns.org/) — Date utility library with 100+ functions, still actively updated. (summary from the issue)
- [date-fns on GitHub](https://github.com/date-fns/date-fns) — Source repository. (summary from the issue)
- [date-fns getting started](https://date-fns.org/docs/Getting-Started) — date-fns docs. (summary from the issue)
- [Tempo](https://tempo.formkit.com/) — Date and time functions inspired by date-fns. (summary from the issue)

### Releases

- [Happy DOM 14.0](https://github.com/capricorn86/happy-dom) — Headless browser environment in JavaScript. (summary from the issue)
- [Nightwatch.js 3.5](https://github.com/nightwatchjs/nightwatch) — End-to-end test framework. (summary from the issue)
- [ExpressoTS 2.9](https://github.com/expressots/expressots) — TypeScript server framework. (summary from the issue)
- [RxDB 15.12](https://github.com/pubkey/rxdb/releases/tag/15.12.0) — Offline-first reactive database. (summary from the issue)
- [lmdb-js 3.0](https://github.com/kriszyp/lmdb-js) — Wrapper for the LMDB data store. (summary from the issue)
- [x-crawl 9.0](https://github.com/coder-hxl/x-crawl) — Flexible web crawler. (summary from the issue)
- [Undici 6.9](https://github.com/nodejs/undici/releases/tag/v6.9.0) — Node's HTTP/1.1 client release. (summary from the issue)
- [Javet 3.1](https://github.com/caoccao/Javet) — Embeds JavaScript in Java via V8. (summary from the issue)

## Packages and tools

- [Node.js](https://joyeecheung.github.io/blog/2024/03/18/require-esm-in-node-js/) — Runtime; experimental require(esm) lands. · area: runtime
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager used in the TypeScript Node setup guide. · area: build-tooling
- [express](https://www.npmjs.com/package/express) — Web framework, set up with TypeScript tooling. · area: web-frameworks
- [deployctl](https://deno.com/blog/deployctl) — CLI for Deno Deploy. · area: devops-infra
- [JSR](https://jsr.io/) — TypeScript-first package registry. · area: build-tooling
- [Bun](https://bun.sh/blog/bun-v1.0.33#windows-support-is-close) — Runtime; Windows support nearly ready. · area: runtime
- [unplugin-parcel-macros](https://github.com/devongovett/unplugin-parcel-macros?tab=readme-ov-file) — Build-time macros for other bundlers. · area: build-tooling
- [openai](https://www.npmjs.com/package/openai) — Used from Node to parse unstructured job posts. · area: ai-llm
- [drizzle-orm](https://www.npmjs.com/package/drizzle-orm) — TypeScript ORM compared with Prisma. · area: databases-orms
- [prisma](https://www.npmjs.com/package/prisma) — TypeScript ORM compared with Drizzle. · area: databases-orms
- [fastify](https://www.npmjs.com/package/fastify) — Web framework, extended with server actions. · area: web-frameworks
- [eta](https://github.com/eta-dev/eta) — Embedded JS template engine; 3.4 released. · area: web-frameworks
- [VineJS](https://vinejs.dev/docs/introduction) — Form and JSON validation with static types. · area: data-validation
- [zod](https://www.npmjs.com/package/zod) — Schema validation library VineJS compares itself to. · area: data-validation
- [date-fns](https://github.com/date-fns/date-fns) — Date utilities; 3.6 released. · area: utilities
- [Tempo](https://tempo.formkit.com/) — Date and time functions inspired by date-fns. · area: utilities
- [happy-dom](https://github.com/capricorn86/happy-dom) — Headless DOM for tests; 14.0 released. · area: testing
- [nightwatch](https://github.com/nightwatchjs/nightwatch) — End-to-end testing; 3.5 released. · area: testing
- [expressots](https://github.com/expressots/expressots) — TypeScript server framework; 2.9 released. · area: web-frameworks
- [rxdb](https://github.com/pubkey/rxdb/releases/tag/15.12.0) — Offline-first reactive database; 15.12 released. · area: databases-orms
- [lmdb](https://github.com/kriszyp/lmdb-js) — LMDB wrapper; 3.0 released. · area: databases-orms
- [x-crawl](https://github.com/coder-hxl/x-crawl) — Web crawler; 9.0 released. · area: http-networking
- [undici](https://github.com/nodejs/undici/releases/tag/v6.9.0) — HTTP/1.1 client; 6.9 released. · area: http-networking
- [Javet](https://github.com/caoccao/Javet) — JavaScript in Java via V8; 3.1 released. · area: runtime

## Worth learning next

- How `require(esm)` works and its limits (no top-level await in the required graph).
- When worker threads help and when a separate process or queue is the better choice.
- Comparing validators (VineJS, Zod, Valibot) on speed and type inference.

## Source

- Issue on the web: https://nodeweekly.com/issues/525
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18e57369a65fa1b1)
