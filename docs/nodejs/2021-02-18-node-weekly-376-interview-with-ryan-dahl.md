---
title: "Node Weekly #376: An interview with Ryan Dahl"
source: "Node Weekly"
date: 2021-02-18
topic: nodejs
tags: [node-weekly, supply-chain-security, nodejs-releases, v8, http-client]
link: "https://nodeweekly.com/issues/376"
gmail_thread: "177b65c49fa6f492"
---

## Summary

Following the dependency-confusion attacks, Isaac Z. Schlueter gives advice for avoiding npm substitution attacks, and Evrone interviews Ryan Dahl about Deno, Rust and Vim. Node 15.9.0 adds `fsPromises.watch()` and `perf_hooks.createHistogram()`, WebdriverIO v7 moves to TypeScript, and V8 explains how it made method calls faster; tools include Metascraper, json-schema-to-ts, Commander 7.1 and SVGO 2.0.

## Key takeaways

- To avoid substitution attacks, use scoped package names for internal code, point scopes at your private registry, and commit lockfiles.
- Node 15.9.0 adds `fsPromises.watch()` (an async iterator of changes) and `perf_hooks.createHistogram()`, plus a libuv upgrade.
- Matteo Collina recommends Undici as the low-level HTTP client for Node.
- The deprecated `request` package still had about 25 million weekly downloads.
- V8 removed the arguments adaptor frame, making calls with mismatched argument counts much cheaper.
- json-schema-to-ts infers TypeScript types from JSON Schemas, so one schema can drive both validation and types.

## Links

- [Avoiding npm Substitution Attacks](https://github.blog/2021-02-12-avoiding-npm-substitution-attacks/) — Isaac Z. Schlueter's tips for reducing exposure to supply chain substitution when managing npm dependencies (summary from the issue)
- [An Interview with Ryan Dahl, the Creator of Node.js and Deno](https://evrone.com/ryan-dahl-interview) — Evrone talks with Ryan Dahl about Deno's challenges and a preference for Rust and Vim (summary from the issue)
- [WebdriverIO v7 Released](https://webdriver.io/blog/2021/02/09/webdriverio-v7-released/) — The browser and mobile automation framework is rewritten in TypeScript with better Lighthouse and compiler integration (summary from the issue)
- [WebdriverIO v7 release video](https://www.youtube.com/watch?v=4yoFCOHCDN0) — Video walkthrough of the v7 release (summary from the issue)
- [Node v15.9.0 (Current) Released](https://nodejs.org/en/blog/release/v15.9.0/) — Release notes: libuv upgrade, `fsPromises.watch()` and `perf_hooks.createHistogram()` (summary from the issue)
- [PR: fsPromises.watch()](https://github.com/nodejs/node/pull/37179) — The pull request adding a promise-based file watcher (summary from the issue)
- [PR: perf_hooks.createHistogram()](https://github.com/nodejs/node/pull/37155) — The pull request adding user-created histograms to perf_hooks (summary from the issue)

### Quick bits

- [Matteo Collina on using Undici](https://twitter.com/matteocollina/status/1361360635095826444) — Matteo Collina says Undici is ready to be your low-level HTTP client now (summary from the issue)
- [C++ API for N|Solid](https://nodesource.com/blog/c++-api-to-nsolid) — NodeSource introduces a C++ API for its N|Solid distribution (summary from the issue)
- [request on npm](https://www.npmjs.com/package/request) — The deprecated `request` package still pulls about 25 million downloads a week (summary from the issue)

### Tutorials and stories

- [Serverless TypeScript: A Complete Setup for AWS SAM Lambdas](https://evilmartians.com/chronicles/serverless-typescript-a-complete-setup-for-aws-sam-lambda) — A TypeScript Lambda workflow with AWS SAM covering testing, debugging and shared dependency layers (summary from the issue)
- ["Computer! Tea, Earl Grey, Hot": Offline Voice Recognition with Node](https://medium.com/picovoice/computer-tea-earl-grey-hot-offline-voice-on-nodejs-cb587fd3f5e8) — Offline wake-word detection in Node with the Porcupine engine (summary from the issue)
- [V8's Route to Faster JavaScript Method Calls](https://v8.dev/blog/adaptor-frame) — A deep technical post on V8 work that speeds up function and method calls in Node and browsers (summary from the issue)
- [How to Install an npm Module from a GitHub Branch](https://davidwalsh.name/how-to-install-a-npm-module-from-github-branch) — A quick tip on installing a package straight from a GitHub branch (summary from the issue)
- [How to Create a Hybrid NPM Module for ESM and CommonJS](https://www.sensedeep.com/blog/posts/2021/how-to-create-single-source-npm-module.html) — Building one module source that ships for both ESM and CommonJS consumers (summary from the issue)

### Code and tools

- [Metascraper: A Library to Scrape Metadata from Web Content](https://metascraper.js.org/) — Extracts author, title, description and images from URLs using Open Graph, JSON-LD and HTML metadata (summary from the issue)
- [JSON Schema to TS: Infer TypeScript Types From JSON Schemas](https://github.com/ThomasAribart/json-schema-to-ts) — Derives TypeScript types directly from JSON Schema definitions (summary from the issue)
- [How to Use WebSockets With Your Vue.js Projects](https://masteringjs.io/tutorials/vue/vue-websocket) — Two examples of a Vue frontend talking to a Node backend over WebSockets (summary from the issue)
- [A Node.js Driver for `youtube-dl`](https://www.npmjs.com/package/youtube-dl) — Node wrapper for downloading videos through youtube-dl (summary from the issue)
- [Commander 7.1: Node Command-Line Interfaces Made Easy](https://github.com/tj/commander.js) — The long-standing batteries-included library for building Node CLIs (summary from the issue)
- [SVGO 2.0: A Node-Based SVG Optimizer](https://github.com/svg/svgo) — Strips junk from SVG files; 2.0 shrinks the package a lot and changes the API (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 15.9.0 adds fsPromises.watch and perf_hooks.createHistogram and upgrades libuv. · area: runtime
- [WebdriverIO](https://webdriver.io/blog/2021/02/09/webdriverio-v7-released/) — Browser and mobile automation; v7 rewritten in TypeScript. · area: testing
- [undici](https://www.npmjs.com/package/undici) — Fast HTTP/1.1 client for Node recommended as the low-level client. · area: http-networking
- [N|Solid](https://nodesource.com/blog/c++-api-to-nsolid) — NodeSource's Node distribution, now with a C++ API. · area: observability
- [request](https://www.npmjs.com/package/request) — Deprecated HTTP client still heavily downloaded. · area: http-networking
- [metascraper](https://github.com/microlinkhq/metascraper) — Scrapes metadata from web pages. · area: utilities
- [json-schema-to-ts](https://github.com/ThomasAribart/json-schema-to-ts) — Infers TypeScript types from JSON Schema. · area: data-validation
- [youtube-dl](https://www.npmjs.com/package/youtube-dl) — Node driver for youtube-dl. · area: utilities
- [commander](https://github.com/tj/commander.js) — CLI framework; 7.1 released. · area: cli-terminal
- [svgo](https://github.com/svg/svgo) — SVG optimizer; 2.0 with smaller package and API changes. · area: build-tooling

## Worth learning next

- Undici's pooling and pipelining versus the core `http` module for service-to-service calls.
- Scoped packages and private registry configuration as a defence against dependency confusion.
- Publishing a dual ESM/CommonJS package with the `exports` field.

## Source

- Issue on the web: https://nodeweekly.com/issues/376
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/177b65c49fa6f492)
