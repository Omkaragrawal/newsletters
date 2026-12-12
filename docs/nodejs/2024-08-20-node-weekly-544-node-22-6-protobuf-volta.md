---
title: "Node Weekly #544: Node 22.6, Protobuf-ES 2.0, and Volta 2.0"
source: "Node Weekly"
date: 2024-08-20
topic: nodejs
tags: [node-weekly, nodejs-releases, typescript, security-releases, memory-leaks, protobuf]
link: "https://nodeweekly.com/issues/544"
gmail_thread: "1916ffe16dbae401"
---

## Summary

Node automated its security release process and doubled the number of security releases, and Node v22.6.0 adds `--experimental-strip-types` for running TypeScript plus experimental network inspection. Puppeteer 23 gains first-class Firefox support, Bun works on `node:cluster`, and Phylum estimates around 70% of recent npm packages are spam. Articles cover V8 memory leaks, Postgres via PGlite inside Node-RED, the native test runner, SAML SSO with Entra ID and debugging in Docker, and tools include LogTape, Volta 2.0, EICRUD and Protobuf-ES 2.0.

## Key takeaways

- Node 22.6.0 adds `--experimental-strip-types` (run TypeScript by stripping annotations) and experimental network inspection in DevTools.
- Automating the security release process let Node ship twice as many security releases; unsupported experimental features are being re-evaluated with the Next 10 group.
- Puppeteer 23 officially supports Firefox as well as Chrome.
- Phylum estimates about 70% of recently published npm packages are spam aimed at gaming a protocol that rewards open source contributions.
- Common JavaScript memory leaks in V8 runtimes include forgotten timers, closures, global references and event listeners.
- Protobuf-ES 2.0 is a fully compliant Protocol Buffers implementation for JavaScript and TypeScript.

## Links

- [Node.js Doubles Security Releases with Newly Automated Process](https://socket.dev/blog/node-js-doubles-security-releases-with-newly-automated-process) — Socket on how automating the security release process doubled Node's release count and on re-evaluating unsupported experimental features. (summary from the issue)
- [Node v22.6.0 (Current) Released](https://nodejs.org/en/blog/release/v22.6.0) — Adds type stripping via `--experimental-strip-types` and experimental network inspection. (summary from the issue)
- [Puppeteer Adds Official Support for Firefox](https://hacks.mozilla.org/2024/08/puppeteer-support-for-firefox/) — Mozilla Hacks on Puppeteer 23's first-class Firefox support. (summary from the issue)

### In brief

- [Bun node:cluster support](https://x.com/bunjavascript/status/1825075013877457002) — The Bun team shows strong throughput from its in-progress `node:cluster` support. (summary from the issue)
- [Bun v1.1.23](https://bun.sh/blog/bun-v1.1.23) — More Node compatibility, TextEncoderStream and TextDecoderStream, Float16Array and speedups. (summary from the issue)
- [The Great npm Garbage Patch](https://blog.phylum.io/the-great-npm-garbage-patch/) — Phylum estimates about 70% of recent npm packages are spam published to game a contribution-rewards protocol. (summary from the issue)

### Articles

- [Common Causes of Memory Leaks in JavaScript](https://www.trevorlasn.com/blog/common-causes-of-memory-leaks-in-javascript) — Basic leak examples for V8 runtimes such as Node and Deno. (summary from the issue)
- [Running Postgres inside Node-RED via WASM and PGlite](https://conoroneill.net/2024/08/18/running-postgres-inside-node-red-via-wasm-and-pglite/) — Conor O'Neill runs Postgres compiled to WebAssembly inside the Node-RED low-code environment. (summary from the issue)
- [Advanced Use Cases of Node's Native Test Runner](https://blog.appsignal.com/2024/08/07/advanced-use-cases-of-the-nodejs-native-test-runner.html) — AppSignal goes beyond basics with Node's built-in test runner. (summary from the issue)
- [Implementing SAML SSO in Node with Microsoft Entra ID](https://www.sheshbabu.com/posts/implementing-saml-authentication-in-node-js/) — Adding SAML single sign-on with Entra ID to a Node app. (summary from the issue)
- [How to Debug a Node.js App in a Docker Container](https://blog.risingstack.com/how-to-debug-a-node-js-app-in-a-docker-container/) — RisingStack on attaching a debugger to Node running in Docker. (summary from the issue)

### Code and tools

- [LogTape](https://github.com/dahlia/logtape) — A zero-dependency logging library for Node, Deno, Bun, edge functions and browsers. (summary from the issue)
- [Volta 2.0](https://volta.sh/) — Rust-powered tool for installing and switching Node, TypeScript, Yarn and other JS tools across OSes. (summary from the issue)
- [Volta GitHub repo](https://github.com/volta-cli/volta) — Source for Volta. (summary from the issue)
- [EICRUD](https://eicrud.com/) — A NestJS-based CRUD and authorization framework that can now generate OpenAPI schemas. (summary from the issue)
- [EICRUD OpenAPI schema recipe](https://docs.eicrud.com/recipes/OpenAPI-schema/) — Docs for generating OpenAPI schemas so clients can be built elsewhere. (summary from the issue)
- [EICRUD GitHub repo](https://github.com/eicrud/eicrud) — Source for EICRUD. (summary from the issue)
- [Protobuf-ES 2.0 Now Generally Available](https://buf.build/blog/protobuf-es-v2) — Buf's fully compliant Protobuf implementation for JavaScript and TypeScript reaches 2.0. (summary from the issue)
- [Protocol Buffers](https://protobuf.dev/) — Google's language-neutral format for serializing structured data. (summary from the issue)
- [Cheerio 1.0](https://cheerio.js.org/blog/cheerio-1.0) — The HTML and XML parsing and manipulation library reaches 1.0. (summary from the issue)
- [OpenAI Fetch 3.0](https://github.com/dexaai/openai-fetch) — A minimal fetch-based OpenAI client, now with structured outputs. (summary from the issue)
- [eta 3.5](https://github.com/eta-dev/eta) — Embedded JS template engine for Node, Deno and browsers. (summary from the issue)
- [Create Node CLI 2.0](https://github.com/ahmadawais/create-node-cli) — Scaffolds new Node CLI apps. (summary from the issue)
- [ExpressoTS 2.16](https://github.com/expressots/expressots) — TypeScript framework for server-side apps. (summary from the issue)
- [express-validator 7.2](https://github.com/express-validator/express-validator) — Express middleware wrapping validator.js. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v22.6.0) — Runtime; 22.6.0 adds --experimental-strip-types and network inspection. · area: runtime
- [puppeteer](https://pptr.dev/) — Browser automation; v23 adds official Firefox support. · area: testing
- [Bun](https://bun.sh/blog/bun-v1.1.23) — Runtime; 1.1.23 adds web streams encoders and Float16Array, with node:cluster in progress. · area: runtime
- [Node-RED](https://nodered.org/) — Low-code flow tool used with PGlite. · area: devops-infra
- [@logtape/logtape](https://github.com/dahlia/logtape) — Zero-dependency cross-runtime logger. · area: observability
- [Volta](https://github.com/volta-cli/volta) — JS toolchain manager; 2.0 released. · area: devops-infra
- [eicrud](https://github.com/eicrud/eicrud) — NestJS CRUD and authorization framework; adds OpenAPI generation. · area: web-frameworks
- [@bufbuild/protobuf](https://buf.build/blog/protobuf-es-v2) — Protobuf-ES; 2.0 generally available. · area: utilities
- [cheerio](https://cheerio.js.org/blog/cheerio-1.0) — HTML/XML parsing; 1.0 released. · area: utilities
- [openai-fetch](https://github.com/dexaai/openai-fetch) — Minimal OpenAI client; 3.0 adds structured outputs. · area: ai-llm
- [eta](https://github.com/eta-dev/eta) — Template engine; 3.5 released. · area: web-frameworks
- [create-node-cli](https://github.com/ahmadawais/create-node-cli) — CLI app scaffolder; 2.0 released. · area: cli-terminal
- [expressots](https://github.com/expressots/expressots) — TypeScript server framework; 2.16 released. · area: web-frameworks
- [express-validator](https://github.com/express-validator/express-validator) — Validation middleware; 7.2 released. · area: data-validation
- [validator](https://github.com/validatorjs/validator.js) — String validation library behind express-validator. · area: data-validation

## Worth learning next

- Hunting memory leaks in a Node service with heap snapshots and `--inspect`.
- Using Protobuf (and gRPC) between Node services instead of JSON.
- SAML versus OIDC for enterprise SSO in a Node backend.

## Source

- Issue on the web: https://nodeweekly.com/issues/544
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1916ffe16dbae401)
