---
title: "Node Weekly #455: The Node testing framework we were sleeping on"
source: "Node Weekly"
date: 2022-09-22
topic: nodejs
tags: [node-weekly, testing, shell-scripting, aws-lambda, async-await]
link: "https://nodeweekly.com/issues/455"
gmail_thread: "183662160065b197"
---

## Summary

Dr. Axel Rauschmayer's new book on shell scripting with Node is out, free to read online. Pulumi shares its experience compiling Node apps into native binaries with pkg, Amplication reaches 1.0, and Japa from the AdonisJS team is presented as an overlooked testing framework. The issue also flags upcoming Node security releases, Lambda's Node 12 cutoff, systemd support in WSL and a debugging story about intermittently empty spawn output.

## Key takeaways

- "Shell Scripting with Node.js" covers Node, npm and shell scripting and can be read for free online.
- Pulumi used pkg to ship Node as executables, including compiling to V8 bytecode, and documents the problems they hit.
- Security releases for Node 14.x, 16.x and 18.x were announced for the following days.
- AWS Lambda stops allowing updates to Node 12.x functions after December 14, 2022; existing functions keep running.
- WSL now supports systemd, so Node apps can be run as systemd services on Windows.
- Avoid mixing `.then()` chains with async/await in the same function; it makes control flow and error handling harder to follow.

## Links

### Featured

- [Shell Scripting with Node.js](https://exploringjs.com/nodejs-shell-scripting/) — Dr. Axel Rauschmayer's full book on Node, npm and shell scripting, for sale or free to read online. (summary from the issue)
- [Shell Scripting with Node.js: table of contents](https://exploringjs.com/nodejs-shell-scripting/toc.html) — The free online version of the book. (summary from the issue)
- [Real World Node.js Native Binary Compilation with pkg](https://www.pulumi.com/blog/nodejs-binaries-with-pkg/) — Pulumi's experience packaging Node apps into executables with pkg, including V8 bytecode compilation, and the problems they met. (summary from the issue)
- [Amplication 1.0](https://github.com/amplication/amplication) — The app generator reaches 1.0 and now generates front-end code alongside back-end apps, under an Apache licence with paid hosting. (summary from the issue)
- [Amplication homepage](https://amplication.com/) — The project's site. (summary from the issue)

### In brief

- [September 2022 Node.js security releases](https://nodejs.org/en/blog/vulnerability/september-2022-security-releases/) — Pre-announcement of new 14.x, 16.x and 18.x versions fixing several security issues. (summary from the issue)
- [Systemd support is now available in WSL](https://devblogs.microsoft.com/commandline/systemd-support-is-now-available-in-wsl/) — Microsoft adds systemd to WSL, giving another way to run Node apps on Windows. (summary from the issue)
- [Running your Node.js app with systemd](https://nodesource.com/blog/running-your-node-js-app-with-systemd-part-1/) — NodeSource's guide to running a Node app as a systemd service. (summary from the issue)

### Articles

- [Troubleshooting When a Child Process's Spawn Output Is (Sometimes) Empty](https://upstart.chrishic.com/node-js-troubleshooting-child-process-spawn-output-is-sometimes-empty/) — Tracks down an easily fixed bug that makes `child_process.spawn()` output intermittently empty. (summary from the issue)
- [How to Build AWS Lambdas with TypeScript](https://blog.appsignal.com/2022/09/21/how-to-build-aws-lambdas-with-typescript) — A guide to writing AWS Lambda functions in TypeScript. (summary from the issue)
- [Why You Shouldn't Mix Promise.then() with async/await Syntax](https://maximorlov.com/why-you-shouldnt-mix-promise-then-with-async-await/) — Argues against combining `.then()` chains and async/await in the same code. (summary from the issue)

### Code and tools

- [Japa](https://japa.dev/docs) — A testing framework from the AdonisJS team that needs no build tools and supports OpenAPI-driven endpoint tests, dataset-driven tests and a VS Code extension. (summary from the issue)
- [AdonisJS](https://adonisjs.com/) — The web framework whose team makes Japa. (summary from the issue)
- [js2xmlparser 5.0](https://github.com/michaelkourlas/node-js2xmlparser) — Converts JavaScript objects into XML, much like JSON serialisation. (summary from the issue)
- [DOCX 7.5](https://docx.js.org/) — Generates Word .docx files from Node or the browser; verbose to lay out but feature-rich. (summary from the issue)
- [DOCX CodePen example](https://codepen.io/dolanmiu/pen/RwNeObg) — A basic example of the library in use. (summary from the issue)
- [DOCX GitHub repo](https://github.com/dolanmiu/docx) — Source code for DOCX. (summary from the issue)
- [Cheatbeads](https://www.npmjs.com/package/@alleyio/cheatbeads) — Encodes text in a Morse-like notation that could be sent covertly to a vibrating device. (summary from the issue)

### Releases

- [article-parser 7.2.1](https://github.com/ndaidong/article-parser) — Extracts the main article text from a URL. (summary from the issue)
- [Quagga2 1.7.3](https://github.com/ericblade/quagga2) — Barcode scanner for Node and the browser. (summary from the issue)
- [Got 12.5](https://github.com/sindresorhus/got) — An HTTP request library. (summary from the issue)
- [lmdb-js 2.6](https://github.com/kriszyp/lmdb-js) — A data store wrapper for LMDB. (summary from the issue)
- [Nativefier 50.0](https://github.com/nativefier/nativefier) — Turns web pages into Electron desktop apps. (summary from the issue)
- [Discord.js 14.4](https://github.com/discordjs/discord.js) — Library for the Discord API. (summary from the issue)
- [Pino 8.6](https://github.com/pinojs/pino) — A JSON logger. (summary from the issue)
- [Electron 20.2](https://github.com/electron/electron/releases/tag/v20.2.0) — A point release of Electron. (summary from the issue)

## Packages and tools

- [pkg](https://www.pulumi.com/blog/nodejs-binaries-with-pkg/) — Compiles Node apps into native executables, optionally to V8 bytecode. · area: build-tooling
- [amplication](https://github.com/amplication/amplication) — Generates Node back ends and now front ends; 1.0 released. · area: web-frameworks
- [Node.js](https://nodejs.org/) — Runtime; security releases announced for 14.x, 16.x and 18.x. · area: runtime
- [WSL](https://devblogs.microsoft.com/commandline/systemd-support-is-now-available-in-wsl/) — Windows Subsystem for Linux, now with systemd support. · area: devops-infra
- [japa](https://japa.dev/docs) — Testing framework from the AdonisJS team. · area: testing
- [AdonisJS](https://adonisjs.com/) — Full-featured Node web framework. · area: web-frameworks
- [js2xmlparser](https://github.com/michaelkourlas/node-js2xmlparser) — Converts objects to XML; 5.0 released. · area: utilities
- [docx](https://github.com/dolanmiu/docx) — Generates Word documents; 7.5 released. · area: utilities
- [@alleyio/cheatbeads](https://www.npmjs.com/package/@alleyio/cheatbeads) — Encodes text into a Morse-like notation. · area: utilities
- [article-parser](https://github.com/ndaidong/article-parser) — Article extraction; 7.2.1 released. · area: utilities
- [quagga2](https://github.com/ericblade/quagga2) — Barcode scanning; 1.7.3 released. · area: utilities
- [got](https://github.com/sindresorhus/got) — HTTP client; 12.5 released. · area: http-networking
- [lmdb](https://github.com/kriszyp/lmdb-js) — LMDB key-value store bindings; 2.6 released. · area: databases-orms
- [nativefier](https://github.com/nativefier/nativefier) — Website-to-desktop-app wrapper; 50.0 released. · area: frontend-ui
- [discord.js](https://github.com/discordjs/discord.js) — Discord API library; 14.4 released. · area: utilities
- [pino](https://github.com/pinojs/pino) — JSON logger; 8.6 released. · area: observability
- [electron](https://github.com/electron/electron) — Desktop app framework; 20.2.0 released. · area: frontend-ui

## Worth learning next

- Packaging Node services as single executables (pkg, and later Node's own SEA support).
- Running Node services under systemd with restart policies and journald logging.

## Source

- Issue on the web: https://nodeweekly.com/issues/455
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/183662160065b197)
