---
title: "Node Weekly #579: What the Node.js team has been discussing lately"
source: "Node Weekly"
date: 2025-05-27
topic: nodejs
tags: [node-weekly, collab-summit, typescript-go, nodejs-releases, supply-chain-security, express]
link: "https://nodeweekly.com/issues/579"
gmail_thread: "19712be294c80977"
---

## Summary

Joyee Cheung and Chengzhong Wu report on April's Node.js Collaboration Summit in Paris, which covered the CI security incident, Async Context, single executable apps, Undici, loader hooks and DevTools. The TSC declined to endorse a feature bounty program, and TypeScript's Go-based native compiler is now available as a preview. Node 24.1 and 22.16 shipped, Glitch is ending app hosting, and the tools section has a long run of majors including Multer 2, Commander 14, Octokit 5 and Slonik 48.

## Key takeaways

- Node 22.16.0 LTS supports a `node.config.json` file for configuration.
- TypeScript native previews (the Go port, promised as about 10x faster) can now be installed and tried.
- Astro 5.8 and Angular 20 drop Node 18 support, following its end of life.
- Multer 2.0, the multipart upload middleware for Express, is a new major; check its changes before upgrading.
- Google's Gen AI SDK v1 gives Node access to Gemini and Vertex AI, with CommonJS support from 1.1.
- Socket found about 60 malicious npm packages that exfiltrate host and network data through post-install scripts.

## Links

### Featured

- [A Report From April's Node.js Collaboration Summit](https://nodejs.org/en/blog/events/collab-summit-2025-paris) — Summit notes on the CI incident, Async Context, SEA, Undici, loader hooks and DevTools (summary from the issue)
- [March 2025 CI incident](https://nodejs.org/en/blog/vulnerability/march-2025-ci-incident) — The security incident discussed at the summit (summary from the issue)
- [Async Context proposal](https://github.com/tc39/proposal-async-context) — TC39 proposal for propagating context across async operations (summary from the issue)
- [Single executable applications docs](https://nodejs.org/api/single-executable-applications.html) — Node's docs on compiling apps into executables (summary from the issue)
- [Node.js TSC Declines to Endorse Feature Bounty Program](https://socket.dev/blog/node-js-tsc-declines-to-endorse-feature-bounty-program) — Why the TSC said no to formal feature bounties for now (summary from the issue)
- [Announcing TypeScript Native Previews](https://devblogs.microsoft.com/typescript/announcing-typescript-native-previews/) — The Go-based TypeScript compiler is available to try (summary from the issue)
- [A 10x Faster TypeScript](https://devblogs.microsoft.com/typescript/typescript-native-port/) — The earlier announcement of the native port (summary from the issue)

### In brief

- [Changes are coming to Glitch](https://blog.glitch.com/post/changes-are-coming-to-glitch/) — Glitch is shutting down app hosting (summary from the issue)
- [The end of Glitch](https://keith.is/blog/the-end-of-glitch-even-though-they-say-it-isnt/) — Keith Kurson's take on the change (summary from the issue)
- [Astro 5.8](https://astro.build/blog/astro-580/) — Drops support for Node versions before 18.20.8 (summary from the issue)
- [Node.js Next 10 survey](https://linuxfoundation.research.net/r/2025nodenext10) — Reminder that the survey closes soon (summary from the issue)
- [Node v24.1.0 (Current)](https://nodejs.org/en/blog/release/v24.1.0) — The latest Current release (summary from the issue)
- [Node v22.16.0 (LTS)](https://nodejs.org/en/blog/release/v22.16.0) — LTS release adding node.config.json support (summary from the issue)
- [Becoming a V8 committer](https://blog.seokho.dev/development/2025/05/10/Became-V8-Committer.html) — Seokho Song on his path to V8 committer (summary from the issue)

### Articles

- [Six Ways Slack, Notion, and VS Code Improved Electron App Performance](https://palette.dev/blog/improving-performance-of-electron-apps) — Amila Welihinda's guide to Electron performance (summary from the issue)
- [Styling Console Text in Node.js](https://2ality.com/2025/05/ansi-escape-sequences-nodejs.html) — Axel Rauschmayer covers ANSI escape sequences and styling options (summary from the issue)
- [Unpacking Node.js Memory: From Raw Bytes to Usable Data](https://www.banjocode.com/post/node/memory-management) — Anton Ödman introduces ArrayBuffer, TypedArray and Buffer (summary from the issue)
- [How the at() Method Makes Array Indexing Easier](https://allthingssmitty.com/2025/05/19/how-javascript-at-method-makes-array-indexing-easier/) — Matt Smith on `at()` (summary from the issue)

### Code and tools

- [Google Gen AI SDK for TypeScript and JavaScript](https://github.com/googleapis/js-genai) — v1 SDK for Gemini and Vertex AI from Node (summary from the issue)
- [Gemini API docs](https://ai.google.dev/gemini-api/docs#javascript) — JavaScript docs for Gemini (summary from the issue)
- [Astra](https://github.com/astracompiler/cli) — JavaScript-to-EXE compiler, Windows only for now (summary from the issue)
- [Defuddle](https://github.com/kepano/defuddle) — Extracts main content from web pages (summary from the issue)
- [Mozilla Readability](https://github.com/mozilla/readability) — The similar long-standing content extractor (summary from the issue)
- [Defuddle demo](https://kepano.github.io/defuddle/) — Online demo of Defuddle (summary from the issue)
- [express-generator-typescript](https://github.com/seanpmaxwell/express-generator-typescript) — Generates TypeScript Express apps, now on Express 5 (summary from the issue)
- [Express Slow Down](https://github.com/express-rate-limit/express-slow-down) — Slows responses instead of blocking; 2.1 (summary from the issue)
- [exiftool-vendored 30.0 release](https://github.com/photostructure/exiftool-vendored.js/releases/tag/30.0.0) — ExifTool wrapper major (summary from the issue)
- [oauth2-mock-server](https://github.com/axa-group/oauth2-mock-server) — OAuth 2 mock server for development and tests; 8.0 (summary from the issue)
- [Slonik v48 release](https://github.com/gajus/slonik/releases/tag/slonik%4048.0.0) — Type-safe Postgres client major (summary from the issue)
- [node-pg-migrate](https://github.com/salsita/node-pg-migrate) — Postgres migrations; 8.0 (summary from the issue)
- [octokit.js](https://github.com/octokit/octokit.js) — GitHub SDK; 5.0 (summary from the issue)
- [image-type](https://github.com/sindresorhus/image-type) — Detects image type from a Buffer; 6.0 (summary from the issue)
- [Multer](https://github.com/expressjs/multer) — multipart/form-data middleware; 2.0 (summary from the issue)
- [Faker](https://github.com/faker-js/faker) — Fake data generator; 9.8 (summary from the issue)
- [file-type 21.0 release](https://github.com/sindresorhus/file-type/releases/tag/v21.0.0) — File type detection major (summary from the issue)
- [Mineflayer](https://github.com/PrismarineJS/mineflayer) — Minecraft bots; 4.29 (summary from the issue)
- [Undici 7.10 release](https://github.com/nodejs/undici/releases/tag/v7.10.0) — Node's HTTP client release (summary from the issue)
- [Commander.js 14.0 release](https://github.com/tj/commander.js/releases/tag/v14.0.0) — CLI framework major (summary from the issue)
- [FoalTS](https://foalts.org/) — Full-featured Node framework; 4.6 (summary from the issue)
- [ESLint v9.27.0 released](https://eslint.org/blog/2025/05/eslint-v9.27.0-released/) — ESLint point release (summary from the issue)

### Elsewhere in JavaScript

- [A history of JavaScript](https://deno.com/blog/history-of-javascript) — Deno's timeline for JavaScript's 30th birthday (summary from the issue)
- [Reports of Deno's Demise Have Been Greatly Exaggerated](https://deno.com/blog/greatly-exaggerated) — Ryan Dahl responds to claims Deno is declining (summary from the issue)
- [ESLint v9.0.0 retrospective](https://eslint.org/blog/2025/05/eslint-v9.0.0-retrospective/) — Nicholas C. Zakas on the bumpy v9 transition (summary from the issue)
- [60 malicious npm packages leak network and host data](https://socket.dev/blog/60-malicious-npm-packages-leak-network-and-host-data) — Post-install scripts exfiltrating data (summary from the issue)
- [We tested 7 languages under extreme load](https://medium.com/@codeperfect/we-tested-7-languages-under-extreme-load-and-only-one-didnt-crash-it-wasn-t-what-we-expected-67f84c79dc34) — A stress test in which Node did well but eventually failed under memory pressure (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 24.1 and 22.16 (node.config.json). · area: runtime
- [TypeScript native preview](https://devblogs.microsoft.com/typescript/announcing-typescript-native-previews/) — Go-based TypeScript compiler preview. · area: build-tooling
- [Astro](https://astro.build/) — Web framework; 5.8 drops old Node 18. · area: frontend-ui
- [Electron](https://www.npmjs.com/package/electron) — Desktop app framework. · area: frontend-ui
- [@google/genai](https://github.com/googleapis/js-genai) — Gemini and Vertex AI SDK; v1. · area: ai-llm
- [Astra](https://github.com/astracompiler/cli) — JS-to-EXE compiler for Windows. · area: build-tooling
- [defuddle](https://github.com/kepano/defuddle) — Main content extractor. · area: utilities
- [@mozilla/readability](https://github.com/mozilla/readability) — Readable content extraction. · area: utilities
- [express-generator-typescript](https://github.com/seanpmaxwell/express-generator-typescript) — TypeScript Express scaffolder. · area: web-frameworks
- [express-slow-down](https://github.com/express-rate-limit/express-slow-down) — Response slowing middleware; 2.1. · area: security
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js) — ExifTool wrapper; 30.0. · area: utilities
- [oauth2-mock-server](https://github.com/axa-group/oauth2-mock-server) — OAuth 2 mock server; 8.0. · area: testing
- [slonik](https://github.com/gajus/slonik) — Type-safe Postgres client; 48. · area: databases-orms
- [node-pg-migrate](https://github.com/salsita/node-pg-migrate) — Postgres migrations; 8.0. · area: databases-orms
- [octokit](https://github.com/octokit/octokit.js) — GitHub SDK; 5.0. · area: utilities
- [image-type](https://github.com/sindresorhus/image-type) — Image type detection; 6.0. · area: utilities
- [multer](https://github.com/expressjs/multer) — Multipart upload middleware; 2.0. · area: web-frameworks
- [@faker-js/faker](https://github.com/faker-js/faker) — Fake data; 9.8. · area: testing
- [file-type](https://github.com/sindresorhus/file-type) — File type detection; 21.0. · area: utilities
- [mineflayer](https://github.com/PrismarineJS/mineflayer) — Minecraft bots; 4.29. · area: utilities
- [undici](https://github.com/nodejs/undici) — HTTP client; 7.10. · area: http-networking
- [commander](https://github.com/tj/commander.js) — CLI framework; 14.0. · area: cli-terminal
- [FoalTS](https://foalts.org/) — Node web framework; 4.6. · area: web-frameworks
- [eslint](https://eslint.org/) — Linter; 9.27. · area: build-tooling

## Worth learning next

- Async Context and how it relates to AsyncLocalStorage today.
- Benchmark the TypeScript native preview (tsgo) on a large codebase.
- Hardening against malicious post-install scripts (ignore-scripts, allowlists).

## Source

- Issue on the web: https://nodeweekly.com/issues/579
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19712be294c80977)
