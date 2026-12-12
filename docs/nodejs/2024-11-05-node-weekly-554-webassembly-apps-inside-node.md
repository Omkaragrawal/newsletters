---
title: "Node Weekly #554: Running WebAssembly apps inside Node.js"
source: "Node Weekly"
date: 2024-11-05
topic: nodejs
tags: [node-weekly, webassembly, security, supply-chain-security, docker, express]
link: "https://nodeweekly.com/issues/554"
gmail_thread: "192fd1496e8005a7"
---

## Summary

Sonar shows how an attacker can turn a file-write bug in a Node app into remote code execution even on a read-only file system, and Wasmer's JS SDK now supports Node and Bun so tools like Clang or Python can run inside Node. NPM Chart plots package download trends, Phylum reports another typosquatting campaign aimed at Puppeteer users, and RisingStack recaps Node 23. Articles cover an Eleventy resume, revamping an old Node project, Docker multi-stage builds, Passport.js for Express and deprecating REST APIs; tools include Faker 9.2, Yauzl, Edge.js, Fraction.js, The Lounge and pg-dump-parser.

## Key takeaways

- A file-write vulnerability can still lead to RCE in a hardened, read-only container, so input validation on file paths matters everywhere.
- Wasmer 5.0 adds an experimental V8 backend, and its JS SDK now runs WebAssembly apps in Node and Bun.
- Typosquatted packages targeting Puppeteer users show the need to double-check package names before installing.
- Multi-stage Docker builds keep Node images small; avoid copying dev dependencies and build tooling into the final stage.
- Yauzl (about 15 million weekly downloads) does safe, async ZIP extraction; Yazl creates ZIPs.
- ESLint 9.14 supports ES2025 import attributes and regexp modifiers, and OpenAI Node 4.71 adds predicted outputs.

## Links

- [Why Code Security Matters - Even in Hardened Environments](https://www.sonarsource.com/blog/why-code-security-matters-even-in-hardened-environments/) — Sonar shows a file-write bug in a Node app becoming remote code execution despite a read-only file system. (summary from the issue)
- [Wasmer Adds Node.js and Bun Support](https://wasmer.io/posts/wasmer-js-sdk-now-supports-node-and-bun) — Wasmer's JS SDK now runs in Node and Bun, letting you run tools like Clang or Python there. (summary from the issue)
- [Introducing Wasmer 5.0](https://wasmer.io/posts/introducing-wasmer-v5) — The Wasmer release with an experimental V8 backend. (summary from the issue)
- [NPM Chart](https://npm.chart.dev/) — Charts any package's download stats over time, exportable as SVG or PNG or shareable as a link. (summary from the issue)

### In brief

- [Typosquat campaign targeting Puppeteer users](https://blog.phylum.io/supply-chain-security-typosquat-campaign-targeting-puppeteer-users/) — Phylum on an ongoing campaign using look-alike package names to deliver malware. (summary from the issue)
- [Node.js 23 new features](https://blog.risingstack.com/nodejs-23/) — RisingStack's quick summary of what's new in Node 23. (summary from the issue)
- [VPS showdown November 2024](https://joshtronic.com/2024/11/03/vps-showdown-november-2024-digitalocean-vs-linode-vs-vultr/) — Josh Sherman benchmarks DigitalOcean, Linode and Vultr. (summary from the issue)

### Articles

- [Building My Resume in HTML with Eleventy](https://michaelengen.com/posts/my-eleventy-resume/) — Building a resume with the Eleventy static site generator. (summary from the issue)
- [Revamping a Five-Year Old Node.js Project](https://dongdongzhang.me/blog/post-revamping-a-five-year-old-nodejs-project/) — Rewriting a long-untouched but reliable Node app. (summary from the issue)
- [How to Build Smaller Container Images: Docker Multi-Stage Builds](https://labs.iximiuz.com/tutorials/docker-multi-stage-builds) — Ivan Velichko's multi-stage build tutorial, including what to avoid in a Node Dockerfile. (summary from the issue)
- [Securing Your Express REST API with Passport.js](https://docs.rapidapp.io/blog/securing-your-express-rest-api-with-passportjs) — A modern approach to securing an Express API with Passport. (summary from the issue)
- [Deprecating Node.js REST APIs in 6 Frameworks](https://zuplo.com/blog/2024/10/28/deprecate-node-rest-api) — How to mark REST endpoints as deprecated across six Node frameworks. (summary from the issue)

### Code and tools

- [Faker 9.2](https://fakerjs.dev/) — Generates fake names, addresses, dates, money and more; 9.2 adds pet names and roman numerals. (summary from the issue)
- [Faker browser console demo](https://fakerjs.dev/guide/usage.html#browser) — A guided demo using the DevTools console. (summary from the issue)
- [Faker GitHub repo](https://github.com/faker-js/faker) — Source for Faker. (summary from the issue)
- [Yauzl](https://github.com/thejoshwolfe/yauzl) — Safe, async ZIP extraction with about 15 million weekly downloads. (summary from the issue)
- [Yazl](https://github.com/thejoshwolfe/yazl) — The companion library for creating ZIP files. (summary from the issue)
- [Edge.js](https://github.com/agracio/edge-js) — Run .NET and Node code in-process and call between them on Windows, macOS and Linux. (summary from the issue)
- [Fraction.js](https://github.com/rawify/Fraction.js) — Exact rational number arithmetic to avoid floating-point errors. (summary from the issue)
- [The Lounge](https://github.com/thelounge/thelounge) — A self-hosted, Node-powered web IRC client. (summary from the issue)
- [pg-dump-parser](https://github.com/gajus/pg-dump-parser) — Parses Postgres dump files into arrays of schema objects for reference or version control. (summary from the issue)

### Releases

- [zx 8.2](https://github.com/google/zx/releases/tag/8.2.0) — Adds delayed piping and promisified streams. (summary from the issue)
- [ESLint v9.14.0](https://eslint.org/blog/2024/11/eslint-v9.14.0-released/) — Supports ES2025 import attributes and regexp modifiers. (summary from the issue)
- [node-llama-cpp 3.2](https://github.com/withcatai/node-llama-cpp) — Node bindings for running models locally with llama.cpp. (summary from the issue)
- [OpenAI Node 4.71.0](https://github.com/openai/openai-node/releases/tag/v4.71.0) — Adds support for predicted outputs. (summary from the issue)
- [OpenAI predicted outputs guide](https://platform.openai.com/docs/guides/latency-optimization#use-predicted-outputs) — OpenAI's docs on using predicted outputs to cut latency. (summary from the issue)
- [Happy DOM 15.9](https://github.com/capricorn86/happy-dom) — A browser implementation without a UI. (summary from the issue)
- [TestCafe 3.7](https://github.com/DevExpress/testcafe/releases/tag/v3.7.0) — End-to-end web testing framework. (summary from the issue)
- [Fastify 5.1](https://github.com/fastify/fastify) — Fast, low-overhead web framework. (summary from the issue)
- [Mongoose 8.8](https://github.com/Automattic/mongoose) — MongoDB object modeling library. (summary from the issue)
- [Strapi 5.2](https://github.com/strapi/strapi) — Node headless CMS. (summary from the issue)

## Packages and tools

- [@wasmer/sdk](https://wasmer.io/posts/wasmer-js-sdk-now-supports-node-and-bun) — Wasmer JS SDK; now supports Node and Bun. · area: runtime
- [NPM Chart](https://npm.chart.dev/) — npm download trend charts. · area: utilities
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Browser automation targeted by typosquats. · area: testing
- [@11ty/eleventy](https://www.11ty.dev/) — Static site generator. · area: frontend-ui
- [passport](https://www.npmjs.com/package/passport) — Authentication middleware for Express. · area: security
- [@faker-js/faker](https://github.com/faker-js/faker) — Fake data; 9.2 adds pet names and roman numerals. · area: testing
- [yauzl](https://github.com/thejoshwolfe/yauzl) — ZIP extraction. · area: utilities
- [yazl](https://github.com/thejoshwolfe/yazl) — ZIP creation. · area: utilities
- [edge-js](https://github.com/agracio/edge-js) — .NET and Node interop. · area: runtime
- [fraction.js](https://github.com/rawify/Fraction.js) — Rational number arithmetic. · area: utilities
- [thelounge](https://github.com/thelounge/thelounge) — Self-hosted web IRC client. · area: utilities
- [pg-dump-parser](https://github.com/gajus/pg-dump-parser) — Postgres dump parser. · area: databases-orms
- [zx](https://github.com/google/zx/releases/tag/8.2.0) — Shell scripting; 8.2 adds delayed piping. · area: cli-terminal
- [ESLint](https://eslint.org/blog/2024/11/eslint-v9.14.0-released/) — Linter; 9.14.0 adds import attributes support. · area: build-tooling
- [node-llama-cpp](https://github.com/withcatai/node-llama-cpp) — Local LLMs; 3.2 released. · area: ai-llm
- [openai](https://github.com/openai/openai-node/releases/tag/v4.71.0) — OpenAI client; 4.71.0 adds predicted outputs. · area: ai-llm
- [happy-dom](https://github.com/capricorn86/happy-dom) — Headless DOM; 15.9 released. · area: testing
- [testcafe](https://github.com/DevExpress/testcafe/releases/tag/v3.7.0) — E2E testing; 3.7 released. · area: testing
- [fastify](https://github.com/fastify/fastify) — Web framework; 5.1 released. · area: web-frameworks
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.8 released. · area: databases-orms
- [@strapi/strapi](https://github.com/strapi/strapi) — Headless CMS; 5.2 released. · area: web-frameworks

## Worth learning next

- Hardening Node containers: read-only file systems, non-root users and validating file paths from user input.
- Slimming Node Docker images with multi-stage builds and `npm ci --omit=dev`.
- Detecting typosquatted dependencies in CI (Socket, lockfile review).

## Source

- Issue on the web: https://nodeweekly.com/issues/554
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/192fd1496e8005a7)
