---
title: "Node Weekly #592: A big supply chain attack on the npm ecosystem"
source: "Node Weekly"
date: 2025-09-09
topic: nodejs
tags: [node-weekly, supply-chain-security, npm, cloudflare-workers, nodejs-releases]
link: "https://nodeweekly.com/issues/592"
gmail_thread: "1992f8e464ec6cd2"
---

## Summary

A phishing campaign against npm publishers compromised a prolific maintainer's account and pushed malicious versions of hugely popular packages such as chalk and debug, with DuckDB's npm account hit in the same wave. Cloudflare Workers now supports `node:http` client and server APIs, Vercel runs Express backends with zero config, and Node 20.19.5 follows 22.19.0. The issue also includes a UDP guide for Node, a viral site served from a $4 VPS, and tools like Mediabunny and sqs-consumer 13.

## Key takeaways

- The attack started with a phishing mail from a typosquatted npm domain; popular packages like chalk and debug briefly shipped malicious code, so check lockfiles for the affected versions.
- Sandboxing dependencies with LavaMoat policies limits what a compromised package can reach.
- Cloudflare Workers runs `node:http` servers and clients when Node.js compatibility is enabled.
- Node 22.19.0 unflagged Wasm modules, added `server.keepAliveTimeoutBuffer` and `NODE_USE_SYSTEM_CA`; 20.19.5 is a bug-fix and dependency-update release.
- `str.length` counts UTF-16 code units; `Intl.Segmenter` gives user-perceived character counts.
- sqs-consumer 13 handles SQS polling so you only write the message handler; github-script 8 supports Node 24.

## Links

- [A Major Supply Chain Attack Hits the npm Ecosystem](https://socket.dev/blog/npm-author-qix-compromised-in-major-supply-chain-attack) — Socket's account of how phishing compromised a major npm author and packages like chalk and debug. (summary from the issue)
- [npm phishing email targets developers with typosquatted domain](https://socket.dev/blog/npm-phishing-email-targets-developers-with-typosquatted-domain) — The phishing technique used against maintainers. (summary from the issue)
- [DuckDB npm account compromised](https://socket.dev/blog/duckdb-npm-account-compromised-in-continuing-supply-chain-attack) — The same campaign also hit DuckDB's npm packages. (summary from the issue)
- [DuckDB Node security advisory GHSA-w62p-hx95-gf2c](https://github.com/duckdb/duckdb-node/security/advisories/GHSA-w62p-hx95-gf2c) — DuckDB's advisory for the malicious versions. (summary from the issue)
- [chalk issue #656](https://github.com/chalk/chalk/issues/656) — The chalk repo issue tracking the compromised release. (summary from the issue)
- [npm debug and chalk packages compromised](https://www.aikido.dev/blog/npm-debug-and-chalk-packages-compromised) — Aikido's analysis of the malicious code in debug and chalk. (summary from the issue)
- [Running the qix malware](https://github.com/naugtur/running-qix-malware) — A demonstration of the malware running under LavaMoat's dependency sandboxing. (summary from the issue)
- [LavaMoat](https://github.com/LavaMoat/LavaMoat) — Tooling that sandboxes dependencies so they only get capabilities allowed by policy. (summary from the issue)
- [LavaMoat policy guide](https://lavamoat.github.io/guides/policy/) — How LavaMoat policies define what each package may access. (summary from the issue)
- [Bringing Node HTTP Servers to Cloudflare Workers](https://blog.cloudflare.com/bringing-node-js-http-servers-to-cloudflare-workers/) — Workers now supports `node:http` client and server APIs with Node compatibility enabled. (summary from the issue)
- [Run Express.js on Cloudflare Workers](https://jross.me/run-express-js-on-cloudflare-workers/) — The earlier write-up on Express support in local dev tooling. (summary from the issue)
- [Cloudflare Workers Node.js compatibility](https://developers.cloudflare.com/workers/runtime-apis/nodejs/) — Docs for the Node APIs available in Workers. (summary from the issue)

### In brief

- [Zero-configuration Express backends on Vercel](https://vercel.com/changelog/zero-configuration-express-backends) — Vercel now deploys Express apps without configuration. (summary from the issue)
- [Vercel Functions support graceful shutdown](https://vercel.com/changelog/vercel-functions-now-support-graceful-shutdown) — Node-based functions get 500ms to clean up before termination. (summary from the issue)
- [NodeBook](https://www.thenodebook.com/) — An in-progress book on Node internals, including V8 and the event loop. (summary from the issue)
- [NodeBook: V8 engine intro](https://www.thenodebook.com/node-arch/v8-engine-intro) — The book's chapter introducing V8. (summary from the issue)
- [NodeBook: event loop intro](https://www.thenodebook.com/node-arch/event-loop-intro) — The book's chapter introducing the event loop. (summary from the issue)
- [Node.js lives in a paradox](https://x.com/satanacchio/status/1965072308789514255) — Marco Ippolito on developers feeling Node moves both too fast and too slow. (summary from the issue)

### Releases

- [Node.js v20.19.5 (LTS) Released](https://nodejs.org/en/blog/release/v20.19.5) — A quiet bug-fix release with many dependency updates. (summary from the issue)
- [Node.js v22.19.0](https://nodejs.org/en/blog/release/v22.19.0) — Unflags Wasm modules and adds `server.keepAliveTimeoutBuffer` and `NODE_USE_SYSTEM_CA`. (summary from the issue)

### Articles and videos

- [Getting Accurate Text Lengths with Intl.Segmenter](https://blog.sangeeth.dev/posts/accurate-text-lengths-with-intl-segmenter-api/) — Why `str.length` misleads and how `Intl.Segmenter` counts characters properly. (summary from the issue)
- [Handling 500 Million Clicks with a $4 VPS](https://www.youtube.com/watch?v=nk3Ti0tCGvA) — Behind the scenes of a viral Node-backed site on a tiny server. (summary from the issue)
- [Why I Ditched Docker for Podman](https://codesmash.dev/why-i-ditched-docker-for-podman-and-you-should-too) — The author's reasons for switching container tooling. (summary from the issue)
- [UDP in Node.js: A Technical Guide](https://nodevibe.substack.com/p/udp-in-nodejs-deep-technical-guide) — A deep guide to using UDP sockets in Node. (summary from the issue)

### Code and tools

- [Mediabunny](https://mediabunny.dev/) — Dependency-free toolkit for reading, writing and converting media such as MP4 and MP3 without FFmpeg. (summary from the issue)
- [Mediabunny supported formats](https://mediabunny.dev/guide/supported-formats-and-codecs) — The containers and codecs the toolkit handles. (summary from the issue)
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — BBC's library for SQS apps without boilerplate, now at 13.0. (summary from the issue)
- [github-script](https://github.com/actions/github-script) — Write JavaScript in Actions workflows that calls the GitHub API; 8.0 supports Node 24. (summary from the issue)
- [serverless-http](https://github.com/dougmoscrop/serverless-http) — Runs Express or Koa on AWS Lambda, now at 4.0. (summary from the issue)
- [express-openapi-validator](https://github.com/cdimascio/express-openapi-validator) — Validates Express requests and responses against an OpenAPI 3 spec, now at 5.6. (summary from the issue)
- [Prisma 6.15 release](https://github.com/prisma/prisma/releases/tag/6.15.0) — ORM release adding AI safety guardrails. (summary from the issue)
- [Tinypool](https://github.com/tinylibs/tinypool) — Minimal worker thread pool, now at 2.0. (summary from the issue)
- [Sidequest](https://github.com/sidequestjs/sidequest) — Background job processor, now at 1.7. (summary from the issue)
- [MongoDB Node.js Driver 6.19 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.19.0) — Latest official MongoDB driver. (summary from the issue)
- [Electron](https://github.com/electron/electron) — Desktop app framework, now at 38.0. (summary from the issue)
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Rate limiting for Express, now at 8.1. (summary from the issue)
- [Fastify 5.6 release](https://github.com/fastify/fastify/releases/tag/v5.6.0) — New minor of the web framework. (summary from the issue)
- [JSPyBridge](https://github.com/extremeheat/JSPyBridge) — Run Python from Node or Node from Python, now at 1.2.5. (summary from the issue)
- [NodeBB 4.5 release](https://github.com/NodeBB/NodeBB/releases/tag/v4.5.0) — Node-powered forum software. (summary from the issue)
- [ESLint v9.35.0 released](https://eslint.org/blog/2025/09/eslint-v9.35.0-released/) — The latest ESLint minor. (summary from the issue)

### Elsewhere in the ecosystem

- [Why do browsers throttle JavaScript timers?](https://nolanlawson.com/2025/08/31/why-do-browsers-throttle-javascript-timers/) — Nolan Lawson on timer throttling and ways to run code as soon as possible. (summary from the issue)
- [Andromeda](https://tryandromeda.dev/) — A new Rust JavaScript runtime with GPU-accelerated graphics on the Nova engine. (summary from the issue)
- [Upcoming JavaScript and React conferences for 2025](https://thoughtbot.com/blog/upcoming-javascript-and-react-conferences-for-2025) — Thoughtbot's list of conferences for the rest of the year. (summary from the issue)
- [Intl Playground](https://intlin.site/) — See how `Intl.DateTimeFormat` options render. (summary from the issue)
- [Fresh and Vite](https://deno.com/blog/fresh-and-vite) — Deno's Fresh 2.0 beta can run as a Vite plugin. (summary from the issue)
- [LidAngleSensor](https://github.com/samhenrigold/LidAngleSensor) — Reads the MacBook lid angle sensor programmatically. (summary from the issue)

## Packages and tools

- [chalk](https://www.npmjs.com/package/chalk) — Terminal styling package briefly published with malware in the attack. · area: security
- [debug](https://www.npmjs.com/package/debug) — Debug logging package also compromised in the attack. · area: security
- [LavaMoat](https://github.com/LavaMoat/LavaMoat) — Dependency sandboxing with per-package policies. · area: security
- [Cloudflare Workers](https://developers.cloudflare.com/workers/runtime-apis/nodejs/) — Edge runtime that now supports node:http servers. · area: devops-infra
- [Node.js](https://nodejs.org/) — Runtime; 20.19.5 and 22.19.0 released. · area: runtime
- [Mediabunny](https://github.com/Vanilagy/mediabunny) — Media reading, writing and conversion in pure JS. · area: utilities
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — Amazon SQS consumer framework; 13.0 released. · area: messaging-queues
- [github-script](https://github.com/actions/github-script) — Scripting the GitHub API in Actions; 8.0 supports Node 24. · area: devops-infra
- [serverless-http](https://github.com/dougmoscrop/serverless-http) — Express/Koa on AWS Lambda; 4.0 released. · area: devops-infra
- [express-openapi-validator](https://github.com/cdimascio/express-openapi-validator) — OpenAPI request/response validation for Express; 5.6 released. · area: data-validation
- [Prisma](https://github.com/prisma/prisma) — TypeScript ORM; 6.15 adds AI safety guardrails. · area: databases-orms
- [tinypool](https://github.com/tinylibs/tinypool) — Minimal worker thread pool; 2.0 released. · area: runtime
- [Sidequest](https://github.com/sidequestjs/sidequest) — Background job processor; 1.7 released. · area: messaging-queues
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 6.19 released. · area: databases-orms
- [Electron](https://github.com/electron/electron) — Desktop app framework; 38.0 released. · area: frontend-ui
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Express rate limiting; 8.1 released. · area: security
- [fastify](https://github.com/fastify/fastify) — Web framework; 5.6 released. · area: web-frameworks
- [JSPyBridge](https://github.com/extremeheat/JSPyBridge) — Node and Python interop bridge; 1.2.5 released. · area: runtime
- [NodeBB](https://github.com/NodeBB/NodeBB) — Forum software on Node; 4.5 released. · area: web-frameworks
- [ESLint](https://eslint.org/) — Linter; 9.35.0 released. · area: build-tooling
- [Andromeda](https://tryandromeda.dev/) — Rust-based JS runtime on the Nova engine. · area: runtime
- [Fresh](https://fresh.deno.dev/) — Deno web framework; 2.0 beta runs as a Vite plugin. · area: web-frameworks

## Worth learning next

- Incident response for a compromised dependency: finding affected versions in lockfiles, pinning and cooldown policies.
- Running Node HTTP services on edge runtimes and what Node compatibility layers still miss.
- Queue consumers on SQS with backpressure, visibility timeouts and graceful shutdown.

## Source

- Issue on the web: https://nodeweekly.com/issues/592
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1992f8e464ec6cd2)
