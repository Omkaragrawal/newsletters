---
title: "Node Weekly #588: An epic rundown of JavaScript engines and runtimes"
source: "Node Weekly"
date: 2025-07-29
topic: nodejs
tags: [node-weekly, javascript-runtimes, supply-chain-security, ipc, mcp]
link: "https://nodeweekly.com/issues/588"
gmail_thread: "19856ccc67c5083f"
---

## Summary

The lead is a long survey of the JavaScript runtimes and engines of the past decade, from Node.js to cloud platforms and obscure projects. The issue also covers the TypeScript 5.9 RC, Google's OSS Rebuild, the hijacking of the npm `is` package, a guide to Unix domain sockets for Node IPC, and tools such as AudioTee.js for macOS system audio and Transformers.js 3.7.

## Key takeaways

- Unix domain sockets give roughly 50% lower latency than TCP loopback for local Node.js IPC.
- The npm `is` package was hijacked via a phishing campaign using a typosquatted npm-themed domain; watch for maintainer phishing.
- Google's OSS Rebuild compares published packages against rebuilt upstream artifacts to catch tampering.
- TypeScript 5.9 RC is out with `import defer` and `--module node20`.
- Transformers.js 3.7 adds Voxtral, LFM2 and ModernBERT; rate-limiter-flexible 7.2 adds a Drizzle ORM store; MongoDB driver 6.18 and Axios 1.11 shipped.
- es-toolkit now claims full drop-in compatibility with Lodash.

## Links

- [The Many, Many, Many JavaScript Runtimes of the Last Decade](https://buttondown.com/whatever_jamie/archive/the-many-many-many-javascript-runtimes-of-the-last-decade/) — A long survey of JavaScript engines and runtimes, from Node to cloud platforms and lesser-known options. (summary from the issue)

### In brief

- [Announcing TypeScript 5.9 RC](https://devblogs.microsoft.com/typescript/announcing-typescript-5-9-rc/) — Release candidate with `import defer` and `--module node20`, final due days later. (summary from the issue)
- [Introducing OSS Rebuild](https://security.googleblog.com/2025/07/introducing-oss-rebuild-open-source.html) — Google's early-stage effort to verify open source packages against their upstream sources. (summary from the issue)
- [npm is package hijacked](https://socket.dev/blog/npm-is-package-hijacked-in-expanding-supply-chain-attack) — The `is` package was hijacked as part of an ongoing npm attack wave. (summary from the issue)
- [npm phishing email targets developers](https://socket.dev/blog/npm-phishing-email-targets-developers-with-typosquatted-domain) — The related phishing campaign that stole maintainer logins via a typosquatted domain. (summary from the issue)

### Articles and videos

- [The Node Developer's Guide to Unix Domain Sockets](https://nodevibe.substack.com/p/the-nodejs-developers-guide-to-unix) — Using Unix domain sockets for Node IPC, with about half the latency of TCP loopback. (summary from the issue)
- [The Creator of Bun on Building Bun and Node.js Compatibility](https://www.youtube.com/watch?v=VGjJWXFYyQo) — Half-hour interview with Jarred Sumner on making Bun a drop-in Node replacement. (summary from the issue)
- [How to Build Node.js MCP Servers that Expose Data Resources to LLMs](https://snyk.io/articles/how-to-build-node-js-mcp-servers-that-expose-data-resources-to-llms/) — Walkthrough of exposing data resources to LLMs through a Node MCP server. (summary from the issue)
- [The Multi-Repository TypeScript Problem](https://www.carrick.tools/blog/the-multi-repository-typescript-problem) — How to keep types consistent across services that live in separate repos. (summary from the issue)
- [Logical Assignment Operators in JavaScript](https://allthingssmitty.com/2025/07/28/logical-assignment-operators-in-javascript-small-syntax-big-wins/) — How `||=`, `&&=` and `??=` shorten common code. (summary from the issue)

### Code and tools

- [AudioTee.js: macOS System Audio Capture for Node.js](https://stronglytyped.uk/articles/audioteejs-macos-system-audio-capture-nodejs) — A library wrapping a bundled Swift binary that streams macOS system audio as PCM chunks. (summary from the issue)
- [Transformers.js 3.7 release](https://github.com/huggingface/transformers.js/releases/tag/3.7.0) — Adds Voxtral, LFM2 and ModernBERT for running models in browsers or Node. (summary from the issue)
- [Transformers.js Node tutorial](https://huggingface.co/docs/transformers.js/tutorials/node) — Guide to using Transformers.js server-side in Node. (summary from the issue)
- [match-sorter](https://github.com/kentcdodds/match-sorter) — Filters and sorts arrays with a deterministic best-match algorithm, now at 8.1. (summary from the issue)
- [Inquirer.js](https://github.com/SBoudrias/Inquirer.js) — Interactive terminal prompts, now at 12.9. (summary from the issue)
- [Node File Trace](https://github.com/vercel/nft) — Works out which files an app needs at runtime, now at 0.30. (summary from the issue)
- [MongoDB Node.js Driver 6.18 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.18.0) — New release of the official MongoDB driver. (summary from the issue)
- [rate-limiter-flexible](https://github.com/animir/node-rate-limiter-flexible) — Atomic counters and rate limiting; 7.2 adds Drizzle ORM support. (summary from the issue)
- [rate-limiter-flexible Drizzle wiki](https://github.com/animir/node-rate-limiter-flexible/wiki/Drizzle) — How to use the Drizzle-backed limiter store. (summary from the issue)
- [Ghost 6.0 RC](https://github.com/TryGhost/Ghost/releases/tag/v6.0.0-rc.0) — Release candidate for the next major of the Ghost publishing platform. (summary from the issue)
- [@google-cloud/bigtable](https://github.com/googleapis/nodejs-bigtable) — Node client for Google Cloud Bigtable, now at 6.2. (summary from the issue)
- [Axios 1.11 release](https://github.com/axios/axios/releases/tag/v1.11.0) — New release of the promise-based HTTP client. (summary from the issue)
- [tiff](https://github.com/image-js/tiff) — Pure JavaScript TIFF decoder, now at 7.1. (summary from the issue)
- [ESLint v9.32.0 released](https://eslint.org/blog/2025/07/eslint-v9.32.0-released/) — The latest ESLint minor release. (summary from the issue)

### Elsewhere in the ecosystem

- [An email-controlled Game Boy emulator](https://postmarkapp.com/blog/how-a-developer-built-an-email-controlled-game-boy-emulator-with-postmark-because-why-not) — A Game Boy Advance emulator driven through email using Node and Postmark. (summary from the issue)
- [PostmarkGBA write-up](https://dev.to/rensieeee/postmarkgba-a-working-gba-emulator-running-through-postmark-oj2) — The developer's own post with more detail and code. (summary from the issue)
- [es-toolkit](https://es-toolkit.dev/) — Utility library that now claims to be a fully compatible Lodash drop-in. (summary from the issue)
- [State of HTML 2025 survey](https://survey.devographics.com/en-US/survey/state-of-html/2025) — An open survey on HTML usage. (summary from the issue)
- [Tabs vs spaces: the war is over](https://xn--gckvb8fzb.com/tabs-vs-spaces-the-war-is-over/) — Argues most languages have settled on spaces. (summary from the issue)

## Packages and tools

- [TypeScript](https://www.npmjs.com/package/typescript) — Typed JavaScript; 5.9 RC with import defer and --module node20. · area: build-tooling
- [OSS Rebuild](https://security.googleblog.com/2025/07/introducing-oss-rebuild-open-source.html) — Google project that rebuilds packages to verify their published artifacts. · area: security
- [is](https://www.npmjs.com/package/is) — Type-checking utility package that was hijacked in a supply-chain attack. · area: security
- [Bun](https://bun.sh/) — JavaScript runtime aiming to be a drop-in Node replacement. · area: runtime
- [AudioTee.js](https://github.com/makeusabrew/audioteejs) — Captures macOS system audio as PCM chunks from Node. · area: utilities
- [Transformers.js](https://github.com/huggingface/transformers.js) — Runs pretrained ML models in JS; 3.7 adds Voxtral, LFM2 and ModernBERT. · area: ai-llm
- [match-sorter](https://github.com/kentcdodds/match-sorter) — Deterministic best-match filtering and sorting; 8.1 released. · area: utilities
- [Inquirer.js](https://github.com/SBoudrias/Inquirer.js) — Interactive CLI prompts; 12.9 released. · area: cli-terminal
- [@vercel/nft](https://github.com/vercel/nft) — Node File Trace, finds files an app needs; 0.30 released. · area: build-tooling
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 6.18 released. · area: databases-orms
- [rate-limiter-flexible](https://github.com/animir/node-rate-limiter-flexible) — Rate limiting and counters; 7.2 adds a Drizzle store. · area: security
- [Ghost](https://github.com/TryGhost/Ghost) — Node publishing platform; 6.0 RC. · area: web-frameworks
- [@google-cloud/bigtable](https://github.com/googleapis/nodejs-bigtable) — Google Cloud Bigtable client; 6.2 released. · area: databases-orms
- [axios](https://github.com/axios/axios) — Promise-based HTTP client; 1.11 released. · area: http-networking
- [tiff](https://github.com/image-js/tiff) — Pure JS TIFF decoder; 7.1 released. · area: utilities
- [ESLint](https://eslint.org/) — JavaScript linter; 9.32.0 released. · area: build-tooling
- [Postmark](https://postmarkapp.com/) — Email delivery service used to drive a Game Boy emulator. · area: messaging-queues
- [es-toolkit](https://es-toolkit.dev/) — Modern utility library, now a full Lodash drop-in. · area: utilities

## Worth learning next

- Unix domain sockets vs TCP for sidecar and local service-to-service communication.
- Building a Node MCP server that exposes internal data safely to LLM clients.
- Sharing types across repos (published type packages, OpenAPI codegen) in a microservice setup.

## Source

- Issue on the web: https://nodeweekly.com/issues/588
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19856ccc67c5083f)
