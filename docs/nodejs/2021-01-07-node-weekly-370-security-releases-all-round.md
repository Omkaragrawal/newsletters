---
title: "Node Weekly #370: Security releases all round"
source: "Node Weekly"
date: 2021-01-07
topic: nodejs
tags: [node-weekly, security-releases, native-addons, rust, npm]
link: "https://nodeweekly.com/issues/370"
gmail_thread: "176dded2620184e5"
---

## Summary

The first issue of 2021 leads with napi-rs, a small library for writing Node native addons in Rust, and the January 2021 security releases that patched a TLS bug and an HTTP request smuggling flaw across every supported release line. It also covers npm 7.2/7.3, N|Solid 4.4 with ARM64 support, and a batch of tools from Pino and Dynamoose to a RISC-V port of V8.

## Key takeaways

- Node 15.5.1, 14.15.4, 12.20.1 and 10.23.1 fix a TLS bug and an HTTP request header smuggling bug; upgrade every line you run.
- napi-rs is a lighter alternative to Neon for Rust addons and already supports recent Node versions and Apple Silicon.
- npm 7.3 adds getting and setting several values at once with `npm config`, and `npm rebuild` now accepts path arguments.
- N|Solid 4.4 adds ARM64 builds, a C++ API and an event profiler.
- Sharp gained AVIF output, so Node can now produce AVIF images directly.
- Dynamoose plays the role for DynamoDB that Mongoose plays for MongoDB.

## Links

- [napi-rs: A Minimal Library for Building Node Addons in Rust](https://napi.rs/) — Project site for napi-rs, a lightweight way to write Node native addons in Rust that works with recent Node versions and Apple Silicon (summary from the issue)
- [The January 2021 Node Security Releases](https://nodejs.org/en/blog/vulnerability/january-2021-security-releases/) — Node.js security advisory for 15.5.1, 14.15.4, 12.20.1 and 10.23.1, which fix a TLS issue and HTTP request header smuggling (summary from the issue)
- [Meow: A Straightforward CLI App Helper](https://github.com/sindresorhus/meow) — Repo for a helper that turns one options object describing flags and help text into parsed CLI input (summary from the issue)
- [npm 7.3.0 (and 7.2.0) Released](https://blog.npmjs.org/post/637875064602296320/release-v730) — npm blog post on the two releases, which add multi-value `npm config get/set` and path arguments for `npm rebuild` (summary from the issue)
- [N|Solid 4.4.0](https://nodesource.com/blog/arm64-support-C++-API-event-profiler-to-NSolid) — NodeSource announces N|Solid 4.4 with ARM64 support, a C++ API and a new event profiling tool (summary from the issue)

### Tutorials and stories

- [Experimenting Producing AVIF Images from Node](https://www.jameslmilner.com/post/node-avif/) — James Milner tries generating AVIF images in Node with Sharp, which had just added the format (summary from the issue)
- [The Four 'Creational' Design Patterns in Node.js You Should Know](https://catalins.tech/the-4-creational-design-patterns-in-nodejs-you-should-know) — Walks through Singleton, Factory, Builder and Prototype for creating objects in Node (summary from the issue)
- [Comparing Emilua to Node.js](https://emilua.gitlab.io/blog/post/comparing-emilua-to-nodejs/) — Introduces Emilua, a Node-like runtime for Lua, and how it differs from Node (summary from the issue)
- [How to Cache an API Endpoint with Redis in Node](https://www.youtube.com/watch?v=z80MUl2pGjs) — A rough screencast that adds a Redis cache in front of a Node API endpoint (summary from the issue)

### Code and tools

- [Pino 6.9.0: A Fast 'Very Low Overhead' JSON Logger](https://github.com/pinojs/pino) — Repo for the Pino JSON logger, with integration samples for Fastify, Express, Hapi, Koa and others (summary from the issue)
- [CandyMail: Node-Powered Email Automation System](https://saasbase.dev/candymail) — A self-hosted tool that sends activity-triggered email sequences, pitched as a cheap alternative to paid automation services (summary from the issue)
- [Dynamoose 2.5.0: A Modeling Tool for Amazon's DynamoDB](https://github.com/dynamoose/dynamoose) — Repo for a Mongoose-style modeling layer for DynamoDB (summary from the issue)
- [np 7.2.0: A Better `npm publish`](https://github.com/sindresorhus/np) — Interactive publishing tool that runs checks and tests and pushes commits and tags before publishing (summary from the issue)
- [Google Cloud Vision API Node.js Client v2.2.0](https://github.com/googleapis/nodejs-vision) — Google's Vision client gains text detection that returns a confidence score, next to face, landmark and OCR features (summary from the issue)
- [pigpio 3.3.0: Fast GPIO, PWM, Servo Control, and More on the Raspberry Pi](https://github.com/fivdi/pigpio) — Node wrapper around the pigpio C library for Raspberry Pi hardware control, supporting Node 10 to 15 (summary from the issue)
- [fkill-cli 6.1.0: A Cross-Platform Way to Kill Processes](https://github.com/sindresorhus/fkill-cli) — A command-line tool for killing processes on any OS (summary from the issue)
- [node-ble 1.4: A Pure Node.js Bluetooth Low Energy (BLE) Library](https://github.com/chrvadala/node-ble) — BLE library for Linux that talks to the Bluetooth stack over D-Bus (summary from the issue)
- [OpenMTP: An Advanced Android File Transfer Application for macOS](https://github.com/ganeshrvel/openmtp) — An Electron, React and Node app for moving files between a Mac and Android devices (summary from the issue)
- [A Port of Google's V8 Engine to RISC-V](https://github.com/v8-riscv/v8/wiki) — Wiki for an early minimum-viable port of V8 to RISC-V64 (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; January 2021 security releases 15.5.1, 14.15.4, 12.20.1 and 10.23.1 fix TLS and request smuggling bugs. · area: runtime
- [napi-rs](https://napi.rs/) — Library for building Node native addons in Rust. · area: runtime
- [meow](https://github.com/sindresorhus/meow) — CLI app helper for flags and help text. · area: cli-terminal
- [npm](https://www.npmjs.com/package/npm) — Package manager; 7.3 adds multi-value config get/set and path args for rebuild. · area: build-tooling
- [N|Solid](https://nodesource.com/blog/arm64-support-C++-API-event-profiler-to-NSolid) — NodeSource's enterprise Node runtime; 4.4 adds ARM64, a C++ API and an event profiler. · area: observability
- [sharp](https://www.npmjs.com/package/sharp) — Image processing library that now outputs AVIF. · area: utilities
- [Emilua](https://gitlab.com/emilua/emilua) — Node-like execution engine for Lua. · area: runtime
- [pino](https://github.com/pinojs/pino) — Low-overhead JSON logger; 6.9.0 released. · area: observability
- [CandyMail](https://github.com/bdcorps/candymail) — Node-based email automation for activity-triggered sequences. · area: utilities
- [dynamoose](https://github.com/dynamoose/dynamoose) — Modeling tool for DynamoDB; 2.5.0 released. · area: databases-orms
- [np](https://github.com/sindresorhus/np) — Safer interactive `npm publish`; 7.2.0 released. · area: build-tooling
- [@google-cloud/vision](https://github.com/googleapis/nodejs-vision) — Google Cloud Vision client; 2.2.0 adds confidence scores for text detection. · area: ai-llm
- [pigpio](https://github.com/fivdi/pigpio) — Raspberry Pi GPIO, PWM and servo control; 3.3.0 released. · area: utilities
- [fkill-cli](https://github.com/sindresorhus/fkill-cli) — Cross-platform process killer; 6.1.0 released. · area: cli-terminal
- [node-ble](https://github.com/chrvadala/node-ble) — Pure Node BLE library over D-Bus; 1.4 released. · area: utilities
- [OpenMTP](https://github.com/ganeshrvel/openmtp) — Android file transfer app for macOS built on Electron. · area: frontend-ui
- [V8 RISC-V port](https://github.com/v8-riscv/v8/wiki) — Early RISC-V64 port of the V8 engine. · area: runtime

## Worth learning next

- Build a small Node native addon in Rust with napi-rs and compare it to a pure JS version.
- How HTTP request smuggling works and how Node's parser and proxies defend against it.
- Structured JSON logging with Pino in an Express or Fastify service.

## Source

- Issue on the web: https://nodeweekly.com/issues/370
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/176dded2620184e5)
