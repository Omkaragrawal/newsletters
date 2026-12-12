---
title: "Node Weekly #561: Unflagged TypeScript support is just around the corner"
source: "Node Weekly"
date: 2025-01-07
topic: nodejs
tags: [node-weekly, typescript, type-stripping, nodejs-releases, cli-tools]
link: "https://nodeweekly.com/issues/561"
gmail_thread: "1944212273b66a86"
---

## Summary

The first issue of 2025 leads with Node 23.6 running `.ts` files directly without a flag, building on the type-stripping work that began in v22.6. It also covers a Node take on the 1 Billion Row Challenge, the project's plan to issue a CVE for end-of-life Node versions, Node 23.5, and a long list of tool releases including zx 8.3, Release It 18, Prisma 6.1 and Commander 13.

## Key takeaways

- Node 23.6 (and nightlies) will run TypeScript files out of the box by stripping types; it is not a full TypeScript compiler, so type checking still needs `tsc`.
- The Node project plans to publish a CVE that flags EOL lines (Node 16 and older) as unsupported, so security scanners will start reporting them.
- Node 16 still gets around 11 million downloads a month more than a year after EOL.
- Node 23.5 makes the WebCrypto Ed25519 and X25519 algorithms stable and restores on-thread loader hooks.
- zx 8.3 lets you `for await` over a process's output and improves piping; Prisma 6.1 makes tracing generally available; Commander 13 is out.
- sqs-consumer 11.3 (from the BBC) reduces an SQS worker to a single async message handler.

## Links

### Featured

- [Node.js Now Supports TypeScript By Default](https://www.totaltypescript.com/typescript-is-coming-to-node-23) — Matt Pocock explains how Node 23.6 runs `.ts` files directly, building on the experimental type stripping added in v22.6 (summary from the issue)
- [Tackling the '1 Billion Row Challenge' with Node](https://jackyef.com/posts/1brc-nodejs-learnings) — Jacky Efendi shares what he learned optimizing the 1BRC data-aggregation task in Node (summary from the issue)

### In brief

- [Upcoming CVE for end-of-life Node.js versions](https://nodejs.org/en/blog/vulnerability/upcoming-cve-for-eol-versions) — The project plans an official CVE to mark EOL versions such as Node 16 and earlier as unmaintained and possibly insecure (summary from the issue)
- [Ryan Dahl on Deno 2 at GOTO Chicago 2024](https://www.youtube.com/watch?v=Ak-FYSpW-rA) — Talk by Node's creator on how Deno differs from Node, with live demos (summary from the issue)
- [Announcing Deno 2](https://deno.com/blog/v2.0) — The Deno 2.0 announcement linked alongside the talk (summary from the issue)
- [Node v23.5.0 (Current) Released](https://nodejs.org/en/blog/release/v23.5.0) — Release that stabilizes WebCrypto Ed25519 and X25519 and restores on-thread hooks (summary from the issue)

### Articles

- [Introducing @smoores/epub](https://smoores.dev/post/announcing_smoores_epub/) — Shane Friedman presents a library for reading and writing EPUB e-book files (summary from the issue)
- [Build Your Own Site Speed Testing Tool with Puppeteer](https://calendar.perfplanet.com/2024/build-your-own-site-speed-testing-tool-with-puppeteer/) — Henry Price builds a small site-performance tester on top of Puppeteer (summary from the issue)
- [A Gentle Introduction to Using a Vector Database](https://stevekinney.net/writing/using-a-vector-database) — Steve Kinney introduces vector databases; written with Bun but applicable to Node (summary from the issue)
- [From Scratch to Server: Creating and Hosting a Node App with SVR.JS](https://svrjs.org/blog/from-scratch-to-server-creating-and-hosting-a-node-js-app-with-svr-js) — Tutorial on building and hosting an app with SVR.JS, a configurable HTTP/2 web server (summary from the issue)
- [Shallow Clones vs Structured Clones](https://philna.sh/blog/2024/12/30/shallow-clones-versus-structured-clones/) — Phil Nash compares shallow copying with `structuredClone()` for JavaScript data (summary from the issue)

### Code and tools

- [zx 8.3 release](https://github.com/google/zx/releases/tag/8.3.0) — Google's shell-scripting tool adds `for await` over process output and piping improvements (summary from the issue)
- [zx docs](https://google.github.io/zx/) — Documentation site for zx (summary from the issue)
- [Release It](https://github.com/release-it/release-it) — Lars Kappert's CLI for automating version bumps, tags, releases and changelogs, now at v18 (summary from the issue)
- [MicroDiff](https://github.com/AsyncBanana/microdiff) — Dependency-free library that returns the differences between two objects or arrays, now at 1.5 (summary from the issue)
- [MicroDiff explainer](https://byteofdev.com/posts/microdiff/) — A 2022 write-up on how MicroDiff works (summary from the issue)
- [jsesc](https://github.com/mathiasbynens/jsesc) — Mathias Bynens's library that turns values, including Maps, Sets and BigInts, into ASCII-safe strings (summary from the issue)
- [CSV Parse](https://csv.js.org/parse/) — Adaltas's CSV parser built on Node transform streams (summary from the issue)
- [CSV project examples](https://csv.js.org/project/examples/) — Example usage for the CSV suite (summary from the issue)
- [node-datachannel](https://github.com/murat-dogan/node-datachannel) — Node bindings for the C++ libdatachannel WebRTC and WebSocket library (summary from the issue)
- [Schemalint](https://github.com/kristiandupont/schemalint) — Linter for Postgres schemas covering naming conventions, row-level security and required columns, with custom rules (summary from the issue)
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — The BBC's library for building Amazon SQS apps by writing just an async message handler, now 11.3 (summary from the issue)

### Quick releases

- [node-html-parser](https://github.com/taoqf/node-html-parser) — Fast HTML parser with a simplified DOM and basic querying, now 7.0 (summary from the issue)
- [node-libcurl](https://github.com/JCMais/node-libcurl) — libcurl bindings, 4.1 adds prebuilt binaries for Node 22 and Electron 31-33 (summary from the issue)
- [Node Serialport](https://github.com/serialport/node-serialport) — Cross-platform serial port access, now 13.0 (summary from the issue)
- [Prisma 6.1 release](https://github.com/prisma/prisma/releases/tag/6.1.0) — ORM release with tracing now generally available (summary from the issue)
- [Mercurius](https://github.com/mercurius-js/mercurius) — GraphQL server and gateway for Fastify, now 16.0 (summary from the issue)
- [Discordeno](https://github.com/discordeno/discordeno) — Discord API library for Node, Deno and Bun, now 21.0 (summary from the issue)
- [Ts.ED](https://tsed.dev/) — TypeScript framework on top of Express, now 8.4 (summary from the issue)
- [express-rate-limit 7.5 release](https://github.com/express-rate-limit/express-rate-limit/releases/tag/v7.5.0) — Basic rate-limiting middleware for Express (summary from the issue)
- [ignore](https://github.com/kaelzhang/node-ignore) — Parses and applies `.gitignore` rules, now 7.0 (summary from the issue)
- [Commander.js 13.0 release](https://github.com/tj/commander.js/releases/tag/v13.0.0) — New major of the CLI-building framework (summary from the issue)
- [Strapi](https://github.com/strapi/strapi) — Headless CMS built on Node, now 5.6 (summary from the issue)
- [Undici](https://github.com/nodejs/undici) — Node's HTTP/1.1 client, now 7.2 (summary from the issue)
- [Pino](https://github.com/pinojs/pino) — Fast JSON logger, now 9.6 (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 23.6 runs TypeScript without a flag and 23.5 stabilizes Ed25519/X25519 in WebCrypto. · area: runtime
- [TypeScript](https://www.npmjs.com/package/typescript) — Typed superset of JavaScript that Node can now run via type stripping. · area: build-tooling
- [Deno](https://deno.com/) — Alternative JavaScript runtime; Deno 2 covered in a Ryan Dahl talk. · area: runtime
- [@smoores/epub](https://www.npmjs.com/package/@smoores/epub) — Reads and writes EPUB files. · area: utilities
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation, used to build a speed tester. · area: testing
- [SVR.JS](https://svrjs.org/) — Configurable HTTP/2 web server written in Node. · area: http-networking
- [zx](https://github.com/google/zx) — Shell scripting with JavaScript; 8.3 adds async iteration over output. · area: cli-terminal
- [chalk](https://github.com/chalk/chalk) — Terminal string styling, used by zx. · area: cli-terminal
- [release-it](https://github.com/release-it/release-it) — Automates versioning and publishing; v18. · area: build-tooling
- [microdiff](https://github.com/AsyncBanana/microdiff) — Object and array diffing without dependencies; 1.5. · area: utilities
- [jsesc](https://github.com/mathiasbynens/jsesc) — ASCII-safe string representation of any value. · area: utilities
- [csv-parse](https://csv.js.org/parse/) — Stream-based CSV parser. · area: utilities
- [node-datachannel](https://github.com/murat-dogan/node-datachannel) — WebRTC data channels and WebSockets via libdatachannel. · area: http-networking
- [schemalint](https://github.com/kristiandupont/schemalint) — Lints Postgres schemas against rules. · area: databases-orms
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — Amazon SQS consumer framework; 11.3. · area: messaging-queues
- [node-html-parser](https://github.com/taoqf/node-html-parser) — Fast HTML parser; 7.0. · area: utilities
- [node-libcurl](https://github.com/JCMais/node-libcurl) — libcurl bindings; 4.1 adds Node 22 prebuilds. · area: http-networking
- [serialport](https://github.com/serialport/node-serialport) — Serial port access; 13.0. · area: utilities
- [prisma](https://github.com/prisma/prisma) — ORM; 6.1 makes tracing GA. · area: databases-orms
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL for Fastify; 16.0. · area: web-frameworks
- [discordeno](https://github.com/discordeno/discordeno) — Discord API library; 21.0. · area: utilities
- [Ts.ED](https://tsed.dev/) — TypeScript framework on Express; 8.4. · area: web-frameworks
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Rate limiting for Express; 7.5. · area: security
- [ignore](https://github.com/kaelzhang/node-ignore) — .gitignore rule matching; 7.0. · area: utilities
- [commander](https://github.com/tj/commander.js) — CLI framework; 13.0. · area: cli-terminal
- [strapi](https://github.com/strapi/strapi) — Headless CMS; 5.6. · area: web-frameworks
- [undici](https://github.com/nodejs/undici) — HTTP client; 7.2. · area: http-networking
- [pino](https://github.com/pinojs/pino) — JSON logger; 9.6. · area: observability

## Worth learning next

- What Node's type stripping supports and what it rejects (enums, namespaces, parameter properties) before relying on it in production.
- Plan upgrades off EOL Node lines before scanners start flagging the new CVE.
- Stream-based processing patterns from the 1BRC write-up for large file aggregation.

## Source

- Issue on the web: https://nodeweekly.com/issues/561
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1944212273b66a86)
