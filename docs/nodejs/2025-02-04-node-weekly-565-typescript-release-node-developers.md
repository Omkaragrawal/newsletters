---
title: "Node Weekly #565: A TypeScript release targeted at Node developers"
source: "Node Weekly"
date: 2025-02-04
topic: nodejs
tags: [node-weekly, typescript, type-stripping, data-validation, testing, opentelemetry]
link: "https://nodeweekly.com/issues/565"
gmail_thread: "194d1a488d906ae8"
---

## Summary

TypeScript 5.8 beta is aimed squarely at Node: `require()` of ES modules under `nodenext`, a stable `--module node18`, and `--erasableSyntaxOnly` for code that Node's type stripping can run. The issue also introduces Mentoss for mocking `fetch`, the Standard Schema interface shared by Zod, Valibot and ArkType, and Node 23.7. Code and tools include parse-duration 2.0, Vercel's Node File Trace, docxtemplater and many releases.

## Key takeaways

- TypeScript 5.8's `--erasableSyntaxOnly` errors on syntax (enums, namespaces, parameter properties) that Node's type stripping can't erase.
- TypeScript 5.8 supports `require()` of ESM in `--module nodenext` and adds a stable `--module node18`.
- Standard Schema gives validation libraries a common interface, so tools can accept Zod, Valibot or ArkType schemas interchangeably.
- Node 23.7 allows glob patterns in the `exclude` option of glob functions and errors on unsupported TypeScript features.
- `npx is-my-node-vulnerable` checks whether your Node version has known security issues.
- Mentoss mocks the global `fetch()` in browsers and server runtimes, in the spirit of Nock and MSW.

## Links

### Featured

- [Announcing TypeScript 5.8 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-5-8-beta/) — Daniel Rosenwasser's Node-focused beta post covering require(esm), `--module node18` and `--erasableSyntaxOnly` (summary from the issue)
- [Introducing Mentoss: The fetch Mocker](https://humanwhocodes.com/blog/2025/01/introducing-mentoss-fetch-mocker/) — Nicholas C. Zakas presents a library for mocking global fetch calls (summary from the issue)
- [Standard Schema](https://standardschema.dev/) — A common interface for JS and TS schema libraries from the Zod, Valibot and ArkType authors (summary from the issue)
- [How We Share Secrets at a Fully-Remote Startup](https://mill.plainopen.com/how-we-share-secrets-at-a-fully-remote-startup) — Dmitry Sagalovskiy describes a Node-based approach to sharing secrets in a remote team (summary from the issue)
- [Node.js v23.7.0 (Current)](https://nodejs.org/en/blog/release/v23.7.0) — Bug fixes, glob patterns in `exclude`, and an error for unsupported TypeScript features (summary from the issue)
- [PR: glob patterns in exclude](https://github.com/nodejs/node/pull/56489) — The Node PR adding glob support to the exclude option (summary from the issue)
- [PR: error on unsupported TypeScript features](https://github.com/nodejs/node/pull/56610) — The Node PR that throws a clear error for TypeScript syntax type stripping can't handle (summary from the issue)
- [Differences between ESLint and TypeScript](https://eslint.org/blog/2025/01/differences-between-eslint-and-typescript/) — Josh Goldberg explains how the two tools' jobs differ (summary from the issue)
- [Publican](https://publican.dev/) — A new Node-powered static site generator (summary from the issue)
- [Meet Harmony](https://bit.dev/blog/meet-harmony-a-practical-solution-for-composability/) — Bit's minimal layer for composable architectures between monolith and microservices (summary from the issue)
- [The Modern Way to Write JavaScript Servers?](https://marvinh.dev/blog/modern-way-to-write-javascript-servers/) — Marvin Hagemeister on the cross-runtime `fetch`-handler server style and why bare Node needs a polyfill (summary from the issue)
- [Node polyfill gist](https://gist.github.com/marvinhagemeister/cc236ec97235ce0305ae9d48a24a607d) — The polyfill that makes the pattern work on Node (summary from the issue)
- [Keep Your Node Apps Secure with npx is-my-node-vulnerable](https://www.trevorlasn.com/blog/is-my-node-vulnerable) — Trevor Lasn shows how to check your Node version for known vulnerabilities (summary from the issue)
- [How to Use Node's fs in the Browser for Custom Playgrounds](https://typeconf.dev/blog/using-fs-in-browser) — Ivan Chebykin runs Node's fs API in a browser playground (summary from the issue)
- [Distributed Tracing in Node.js with OpenTelemetry](https://betterstack.com/community/guides/observability/opentelemetry-nodejs-tracing/) — Ayooluwa Isaiah's guide to adding tracing with OpenTelemetry (summary from the issue)

### Code and tools

- [parse-duration](https://github.com/jkroso/parse-duration) — Converts human durations to milliseconds; 2.0 adds units, locales and moves to ESM (summary from the issue)
- [Node File Trace (NFT)](https://github.com/vercel/nft) — Vercel's tool for working out which files an app needs to run (summary from the issue)
- [Feluda](https://github.com/anistark/feluda) — Rust tool that flags restrictive licenses in Node, Go and Rust dependencies (summary from the issue)
- [docxtemplater](https://docxtemplater.com/) — Generate Word and PowerPoint files from templates (summary from the issue)
- [docxtemplater GitHub repo](https://github.com/open-xml-templating/docxtemplater) — Source for the open-source core (summary from the issue)
- [http-status](https://github.com/adaltas/node-http-status) — Look up HTTP status codes by number or name (summary from the issue)
- [get-value](https://github.com/jonschlinkert/get-value) — Read nested values with property paths like `a.b.c`; 4.0 (summary from the issue)
- [OpenAI Node](https://github.com/openai/openai-node) — Official OpenAI SDK; 4.82 adds o3-mini support (summary from the issue)
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — BBC's SQS app library; 11.5 (summary from the issue)
- [exiftool-vendored 29.1 release](https://github.com/photostructure/exiftool-vendored.js/releases/tag/v29.1.0) — Cross-platform ExifTool access for media metadata (summary from the issue)
- [Wasp 0.16 release](https://github.com/wasp-lang/wasp/releases/tag/v0.16.0) — Rails-like framework on Node, React and Prisma (summary from the issue)
- [node-llama-cpp](https://github.com/withcatai/node-llama-cpp) — Local LLMs via llama.cpp; 3.5 (summary from the issue)
- [Neutralinojs 5.6 release notes](https://neutralino.js.org/docs/release-notes/framework/#v560) — Lightweight cross-platform desktop app framework (summary from the issue)
- [MongoDB Node.js Driver 6.13 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.13.0) — Latest official MongoDB driver (summary from the issue)
- [pnpm 10.2 release](https://github.com/pnpm/pnpm/releases/tag/v10.2.0) — Package manager point release (summary from the issue)
- [Prisma 6.3 release](https://github.com/prisma/prisma/releases/tag/6.3.0) — ORM release (summary from the issue)
- [pino-http](https://github.com/pinojs/pino-http) — Fast HTTP request logger; 10.4 (summary from the issue)

### Elsewhere in JavaScript

- [Deno vs Oracle: the JavaScript trademark](https://javascript.tm/) — Oracle filed a motion to dismiss, arguing JavaScript is not a generic term (summary from the issue)
- [JSR gets an open governance board](https://deno.com/blog/jsr-open-governance-board) — The JSR registry now has an independent board (summary from the issue)
- [Vercel acquires Tremor](https://vercel.com/blog/vercel-acquires-tremor) — Vercel buys the team behind the Tremor React chart components (summary from the issue)
- [SolidJS creator on web framework complexity](https://thenewstack.io/solidjs-creator-on-confronting-web-framework-complexity/) — Ryan Carniato names Angular and Vue as frameworks to watch in 2025 (summary from the issue)
- [Bun 1.2.2](https://bun.sh/blog/bun-v1.2.2) — Bun release with large cuts in idle memory use (summary from the issue)

## Packages and tools

- [TypeScript](https://www.npmjs.com/package/typescript) — 5.8 beta adds require(esm) under nodenext, --module node18 and --erasableSyntaxOnly. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 23.7 adds glob exclude patterns and clearer TypeScript errors. · area: runtime
- [mentoss](https://www.npmjs.com/package/mentoss) — fetch mocking library. · area: testing
- [Standard Schema](https://standardschema.dev/) — Shared interface spec for validation libraries. · area: data-validation
- [zod](https://zod.dev/) — Schema validation library backing Standard Schema. · area: data-validation
- [valibot](https://valibot.dev/) — Modular schema validation library. · area: data-validation
- [arktype](https://arktype.io/) — Runtime validation mirroring TypeScript types. · area: data-validation
- [eslint](https://eslint.org/) — JavaScript linter. · area: build-tooling
- [Publican](https://publican.dev/) — Node static site generator. · area: frontend-ui
- [is-my-node-vulnerable](https://www.npmjs.com/package/is-my-node-vulnerable) — Checks your Node version against known vulnerabilities. · area: security
- [@opentelemetry/api](https://www.npmjs.com/package/@opentelemetry/api) — Tracing and metrics SDK for Node. · area: observability
- [parse-duration](https://github.com/jkroso/parse-duration) — Human durations to milliseconds; 2.0. · area: utilities
- [@vercel/nft](https://github.com/vercel/nft) — Traces the files an app needs. · area: build-tooling
- [Feluda](https://github.com/anistark/feluda) — Dependency license analyzer. · area: security
- [docxtemplater](https://github.com/open-xml-templating/docxtemplater) — Template-based docx and pptx generation. · area: utilities
- [http-status](https://github.com/adaltas/node-http-status) — HTTP status code lookup. · area: http-networking
- [get-value](https://github.com/jonschlinkert/get-value) — Nested property access by path; 4.0. · area: utilities
- [openai](https://github.com/openai/openai-node) — OpenAI SDK; 4.82 adds o3-mini. · area: ai-llm
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — SQS consumer; 11.5. · area: messaging-queues
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js) — ExifTool wrapper; 29.1. · area: utilities
- [Wasp](https://wasp-lang.dev/) — Full-stack framework on React, Node and Prisma; 0.16. · area: web-frameworks
- [node-llama-cpp](https://github.com/withcatai/node-llama-cpp) — Local LLMs; 3.5. · area: ai-llm
- [Neutralinojs](https://neutralino.js.org/) — Lightweight desktop app framework; 5.6. · area: frontend-ui
- [mongodb](https://github.com/mongodb/node-mongodb-native) — MongoDB driver; 6.13. · area: databases-orms
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 10.2. · area: build-tooling
- [prisma](https://github.com/prisma/prisma) — ORM; 6.3. · area: databases-orms
- [pino-http](https://github.com/pinojs/pino-http) — HTTP logger for Pino; 10.4. · area: observability
- [JSR](https://jsr.io/) — JavaScript registry now under open governance. · area: build-tooling
- [Tremor](https://tremor.so/) — React chart and dashboard components. · area: frontend-ui
- [Bun](https://bun.sh/) — Runtime; 1.2.2 reduces idle memory. · area: runtime

## Worth learning next

- Turn on `--erasableSyntaxOnly` in a project to see what would block native type stripping.
- Standard Schema: write a function that accepts any compliant validator.
- OpenTelemetry auto-instrumentation for Node HTTP and database clients.

## Source

- Issue on the web: https://nodeweekly.com/issues/565
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/194d1a488d906ae8)
