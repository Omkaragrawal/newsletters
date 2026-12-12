---
title: "Node Weekly #550: All aboard the (high speed) Express train"
source: "Node Weekly"
date: 2024-10-01
topic: nodejs
tags: [node-weekly, express, typescript, single-executable, local-llms, caching]
link: "https://nodeweekly.com/issues/550"
gmail_thread: "192490f7cece5209"
---

## Summary

Ultimate Express reimplements the Express API on top of µWebSockets for higher speed, and Jiti 2.0 brings runtime TypeScript and ESM support with JSX/TSX imports and Node global hooks. Articles cover building single executable apps with Node, a frequently updated minifier benchmark, an HTML parser edge case, a tcpdump hunt that found a Node IPv6 bug, and whether Deno 2 will replace Node. Tools include Gitify, Superdiff, gradient-string 3, node-llama-cpp v3 for local LLMs, Cacheable and Simple Git, plus releases of Redbird, Mongoose, Prisma and AdonisJS.

## Key takeaways

- Ultimate Express is an API-compatible Express reimplementation on µWebSockets; faster, but it depends on C++ code.
- Jiti 2.0 runs TypeScript and ESM at runtime, now with JSX/TSX imports and Node global hook registration.
- Node's single executable applications are still experimental and rougher than Deno's or Bun's equivalents, but they work for shipping apps to machines without Node.
- The minification benchmarks compare esbuild, Babel, Bun, SWC, Uglify and others on speed and output size.
- node-llama-cpp v3 runs LLMs locally from one npm package, even inside Electron, instead of running Ollama and calling it over HTTP.
- Cacheable bundles cache-manager and cacheable-request for general and RFC-compliant HTTP caching.

## Links

- [µExpress / Ultimate Express](https://github.com/dimdenGD/ultimate-express) — An API-compatible Express reimplementation on µWebSockets with an optimized router. (summary from the issue)
- [Ultimate Express test results](https://github.com/dimdenGD/ultimate-express?tab=readme-ov-file#test-results) — Compatibility and benchmark results in the README. (summary from the issue)
- [Jiti 2.0](https://github.com/unjs/jiti) — Runtime TypeScript and ESM support for Node, now with JSX/TSX imports and global hooks. (summary from the issue)
- [Building Standalone Executables with Node.js](https://codesnip.sh/posts/building-standalone-nodejs-executables) — Tony Pujals on using Node's experimental single executable support. (summary from the issue)
- [Single executable applications docs](https://nodejs.org/api/single-executable-applications.html) — Node's documentation for the experimental feature. (summary from the issue)
- [JavaScript Minification Benchmarks](https://github.com/privatenumber/minification-benchmarks) — Regularly updated speed and output comparisons of JS minifiers. (summary from the issue)
- [An Interesting HTML Parser Conundrum](https://dbushell.com/2024/10/01/html-parser-conundrum/) — How content that looks like HTML but isn't can break a document. (summary from the issue)
- [How `tcpdump` Led Us to a Bug in Node's IPv6 Handling](https://www.checklyhq.com/blog/how-a-tcpdump-led-us-to-a-bug-in-nodes-ipv6-handli/) — Checkly traces a network issue down to a Node IPv6 bug using tcpdump. (summary from the issue)
- [Will Deno 2.0 Replace Node.js?](https://www.youtube.com/watch?v=pjtQLQ4X4Tw) — Kyle Cook's video on Deno 2 versus Node. (summary from the issue)

### Code and tools

- [Gitify](https://www.gitify.io/) — GitHub notifications in the menu bar on macOS, Windows and Linux, built with Electron, Node and React. (summary from the issue)
- [Gitify GitHub repo](https://github.com/gitify-app/gitify) — Gitify's open source code. (summary from the issue)
- [Superdiff 2.0](https://github.com/DoneDeal0/superdiff) — Compares two arrays or objects and returns a diff. (summary from the issue)
- [gradient-string 3.0](https://github.com/bokub/gradient-string) — Color gradients in terminal output, rewritten in TypeScript as a pure ES module. (summary from the issue)
- [gradient-string 3.0 release](https://github.com/bokub/gradient-string/releases/tag/3.0.0) — Release notes for v3. (summary from the issue)
- [node-llama-cpp v3](https://node-llama-cpp.withcat.ai/blog/v3) — Run LLMs locally from a single npm package, including in Electron apps. (summary from the issue)
- [Ollama](https://ollama.com/) — The local LLM server that node-llama-cpp offers an alternative to. (summary from the issue)
- [Cacheable](https://github.com/jaredwray/cacheable) — A suite of caching packages, including a generic cache and RFC-compliant HTTP request caching. (summary from the issue)
- [cache-manager](https://github.com/jaredwray/cacheable/tree/main/packages/cache-manager) — The generic caching module in the suite. (summary from the issue)
- [cacheable-request](https://github.com/jaredwray/cacheable/tree/main/packages/cacheable-request) — Wraps native HTTP requests with RFC-compliant caching. (summary from the issue)
- [exiftool-vendored 28.3](https://github.com/photostructure/exiftool-vendored.js) — Fast, cross-platform ExifTool access for reading image metadata. (summary from the issue)
- [Simple Git 3.27](https://github.com/steveukx/git-js) — Run `git` commands from Node by wrapping the standard Git client. (summary from the issue)

### Releases

- [Redbird 1.0](https://github.com/OptimalBits/redbird) — A reverse proxy for Node reaches 1.0. (summary from the issue)
- [Mongoose 8.7](https://github.com/Automattic/mongoose) — MongoDB object modeling library. (summary from the issue)
- [fdir 6.4](https://github.com/thecodrr/fdir/releases/tag/v6.4.0) — Directory crawler and globbing library. (summary from the issue)
- [Prisma 5.20](https://github.com/prisma/prisma/releases/tag/5.20.0) — ORM for Node and TypeScript. (summary from the issue)
- [ArangoJS 9.1](https://github.com/arangodb/arangojs) — ArangoDB driver. (summary from the issue)
- [AdonisJS v6.14.0](https://github.com/adonisjs/core/releases/tag/v6.14.0) — TypeScript-first web framework release. (summary from the issue)
- [Soap 1.1.5](https://github.com/vpulim/node-soap) — SOAP client and server library. (summary from the issue)

## Packages and tools

- [ultimate-express](https://github.com/dimdenGD/ultimate-express) — Faster Express-compatible framework on µWebSockets. · area: web-frameworks
- [jiti](https://github.com/unjs/jiti) — Runtime TypeScript and ESM loader; 2.0 released. · area: build-tooling
- [Node.js](https://nodejs.org/api/single-executable-applications.html) — Runtime; experimental single executable applications. · area: runtime
- [esbuild](https://www.npmjs.com/package/esbuild) — One of the minifiers benchmarked. · area: build-tooling
- [Gitify](https://github.com/gitify-app/gitify) — GitHub notifications menu bar app. · area: utilities
- [@donedeal0/superdiff](https://github.com/DoneDeal0/superdiff) — Object and array diffing; 2.0 released. · area: utilities
- [gradient-string](https://github.com/bokub/gradient-string) — Terminal color gradients; 3.0 is TypeScript and ESM-only. · area: cli-terminal
- [node-llama-cpp](https://node-llama-cpp.withcat.ai/blog/v3) — Local LLMs from Node; v3 released. · area: ai-llm
- [Ollama](https://ollama.com/) — Local LLM server. · area: ai-llm
- [cache-manager](https://github.com/jaredwray/cacheable/tree/main/packages/cache-manager) — Generic caching module. · area: utilities
- [cacheable-request](https://github.com/jaredwray/cacheable/tree/main/packages/cacheable-request) — RFC-compliant HTTP caching. · area: http-networking
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js) — ExifTool access; 28.3 released. · area: utilities
- [simple-git](https://github.com/steveukx/git-js) — Git from Node; 3.27 released. · area: cli-terminal
- [redbird](https://github.com/OptimalBits/redbird) — Reverse proxy; 1.0 released. · area: http-networking
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.7 released. · area: databases-orms
- [fdir](https://github.com/thecodrr/fdir/releases/tag/v6.4.0) — Directory crawler; 6.4 released. · area: utilities
- [prisma](https://github.com/prisma/prisma/releases/tag/5.20.0) — ORM; 5.20 released. · area: databases-orms
- [arangojs](https://github.com/arangodb/arangojs) — ArangoDB driver; 9.1 released. · area: databases-orms
- [@adonisjs/core](https://github.com/adonisjs/core/releases/tag/v6.14.0) — Web framework; 6.14.0 released. · area: web-frameworks
- [soap](https://github.com/vpulim/node-soap) — SOAP library; 1.1.5 released. · area: http-networking

## Worth learning next

- Packaging a Node CLI or service as a single executable with SEA and postject.
- Running local models from Node (node-llama-cpp versus Ollama's HTTP API) for private LLM features.
- HTTP caching semantics (Cache-Control, ETag) when caching upstream calls in a backend.

## Source

- Issue on the web: https://nodeweekly.com/issues/550
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/192490f7cece5209)
