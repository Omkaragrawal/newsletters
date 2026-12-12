---
title: "Node Weekly #439: TypeScript 4.7 supports ES modules in Node.js"
source: "Node Weekly"
date: 2022-05-26
topic: nodejs
tags: [node-weekly, typescript, es-modules, serverless, github-actions]
link: "https://nodeweekly.com/issues/439"
gmail_thread: "1810160f03efd4f7"
---

## Summary

TypeScript 4.7 shipped proper ES module support for Node.js, though its reliance on file extensions remains debated. Payload CMS went fully open source under MIT, DigitalOcean launched a Functions service with first-class Node support, and GitHub Actions can now run on a Node 16 runtime as Node 12 and 17 support winds down.

## Key takeaways

- TypeScript 4.7 adds Node ESM support (module settings node16/nodenext) and expects explicit file extensions in relative imports.
- Node 17 reached end of life in early June 2022; move to Node 16 or 18. AWS SDK for JavaScript v3 is dropping Node 12.x support.
- GitHub Actions can now run JavaScript actions on Node 16.
- Payload, a Node headless CMS, is now MIT licensed; DigitalOcean Functions offers serverless Node.
- Keyv gives one promise-based key-value API over memory, Redis, SQLite or Mongo; env-schema validates environment variables with Ajv and dotenv.
- Electron 19 moves to Chromium 102, V8 10.2 and Node 16.14.2; Got 12.1 adds a manual success check for responses.

## Links

- [TypeScript 4.7 Released](https://devblogs.microsoft.com/typescript/announcing-typescript-4-7/) — Release adding ES module support for Node, with debate over its file extension rules. (summary from the issue)
- [Payload, a Node-Based Headless CMS, Now Fully Open Source](https://payloadcms.com/blog/open-source) — Payload moves to the MIT license. (summary from the issue)
- [DigitalOcean Releases New Functions Service](https://www.digitalocean.com/blog/introducing-digitalocean-functions-serverless-computing) — DigitalOcean launches serverless functions with first-class Node support. (summary from the issue)

### Quick bytes

- [Actions can now run in a Node.js 16 runtime](https://github.blog/changelog/2022-05-20-actions-can-now-run-in-a-node-js-16-runtime/) — GitHub Actions supports a Node 16 runtime for actions. (summary from the issue)
- [End of support for Node.js 12.x in the AWS SDK for JavaScript v3](https://aws.amazon.com/blogs/developer/announcing-the-end-of-support-for-node-js-12-x-in-the-aws-sdk-for-javascript-v3/) — AWS announces the end of Node 12 support in SDK v3. (summary from the issue)
- [Node.js 17 goes end of life next week](https://twitter.com/trott/status/1529593378190393344) — Reminder to move from Node 17 to 16 or 18. (summary from the issue)
- [npm 8.11.0](https://github.com/npm/cli/releases/tag/v8.11.0) — Release notes for npm 8.11.0. (summary from the issue)
- [New version of the Cloud Logging library for Node.js](https://cloud.google.com/blog/products/devops-sre/get-more-insights-with-the-new-version-of-the-nodejs-library) — Google Cloud's updated logging library for Node. (summary from the issue)

### Articles

- [Avoiding Puppeteer Antipatterns](https://serpapi.com/blog/puppeteer-antipatterns/) — List of Puppeteer practices to avoid. (summary from the issue)
- [Making a Podcast Transcription Server in Node](https://medium.com/picovoice/making-a-podcast-transcription-server-with-express-js-e73861f10660) — Express server that transcribes podcasts with the Leopard speech-to-text engine so audio becomes searchable. (summary from the issue)

### Code & Tools

- [better-logging](https://github.com/Olian04/better-logging) — Drop-in replacement for console methods that adds timestamps and coloured tags. (summary from the issue)
- [Keyv](https://github.com/jaredwray/keyv) — Promise-based key-value store with memory, Redis, SQLite, Mongo and other backends. (summary from the issue)
- [CSV Parse](https://csv.js.org/parse/) — CSV parser built on Node transform streams, part of the csv suite. (summary from the issue)
- [Electron 19.0.0 Released](https://www.electronjs.org/blog/electron-19-0) — Electron 19 with Chromium 102, V8 10.2 and Node 16.14.2. (summary from the issue)
- [Got 12.1](https://github.com/sindresorhus/got) — HTTP request library; adds a way to manually check if a response succeeded. (summary from the issue)
- [Fontkit](https://github.com/foliojs/fontkit) — Font engine for Node and browsers with glyph mapping and subsetting, used by PDFKit. (summary from the issue)
- [postgres-pool 6.0](https://github.com/postgres-pool/postgres-pool) — Connection pool implementation for pg. (summary from the issue)
- [env-schema 5.0](https://github.com/fastify/env-schema) — Validates environment variables using Ajv and dotenv. (summary from the issue)
- [mock-os](https://github.com/lfortin/node-mock-os) — Testing module for mocking Node's os built-in. (summary from the issue)

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — Typed JavaScript; 4.7 adds Node ESM support. · area: build-tooling
- [payload](https://payloadcms.com/blog/open-source) — Node headless CMS, now MIT licensed. · area: web-frameworks
- [DigitalOcean Functions](https://www.digitalocean.com/blog/introducing-digitalocean-functions-serverless-computing) — Serverless functions service with Node support. · area: devops-infra
- [npm](https://github.com/npm/cli/releases/tag/v8.11.0) — Package manager; 8.11.0 released. · area: build-tooling
- [@google-cloud/logging](https://www.npmjs.com/package/@google-cloud/logging) — Google Cloud Logging library for Node; new version. · area: observability
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Browser automation; antipatterns covered. · area: testing
- [better-logging](https://github.com/Olian04/better-logging) — Enhanced console logging. · area: observability
- [keyv](https://github.com/jaredwray/keyv) — Multi-backend key-value store. · area: databases-orms
- [csv-parse](https://csv.js.org/parse/) — Stream-based CSV parser. · area: utilities
- [Electron](https://www.electronjs.org/) — Desktop framework; 19.0.0 released. · area: frontend-ui
- [got](https://github.com/sindresorhus/got) — HTTP client; 12.1 released. · area: http-networking
- [fontkit](https://github.com/foliojs/fontkit) — Font engine. · area: utilities
- [postgres-pool](https://github.com/postgres-pool/postgres-pool) — Connection pool for pg; 6.0 released. · area: databases-orms
- [env-schema](https://github.com/fastify/env-schema) — Environment variable validation; 5.0 released. · area: data-validation
- [mock-os](https://github.com/lfortin/node-mock-os) — Mock for the os module. · area: testing

## Worth learning next

- Migrating a TypeScript Node project to ESM with module nodenext and .js import extensions.
- Validating config at startup with a schema (env-schema, zod) instead of reading process.env ad hoc.

## Source

- Issue on the web: https://nodeweekly.com/issues/439
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1810160f03efd4f7)
