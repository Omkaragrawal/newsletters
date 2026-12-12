---
title: "Node Weekly #620: Node moves toward Temporal by default"
source: "Node Weekly"
date: 2026-04-16
topic: nodejs
tags: [node-weekly, temporal-api, nodejs-releases, npm-security, webassembly, aws-lambda]
link: "https://nodeweekly.com/issues/620"
gmail_thread: "19d97177207a510d"
---

## Summary

A pull request to enable the Temporal API by default in Node is in progress, following V8 14.4 enabling it and Temporal reaching stage 4, with Node 26 as the target. Node 24.15.0 LTS makes `require(esm)` and the module compile cache stable and adds `--max-heap-size`. The rest of the issue covers OWASP's npm security cheat sheet, nested promises, a minimal C-to-WASM-to-Node pipeline, lessons from a Rust runtime for TypeScript, and tools such as Pompelmi (ClamAV scanning), officeParser and Micro-ML.

## Key takeaways

- Temporal is moving to on-by-default in Node, aimed at Node 26, now that V8 14.4 ships it and the proposal is stage 4.
- Node 24.15.0 LTS marks `require(esm)` and the module compile cache stable, and adds `--max-heap-size` plus OpenSSL 4.0 build support.
- OWASP's npm security cheat sheet now covers disabling lifecycle scripts, typosquatting, trusted publishing and dependency confusion; a good checklist for CI.
- Pompelmi 1.0 scans uploads with ClamAV from Node without a daemon by spawning ClamAV when needed.
- On AWS Lambda, reused MySQL/MariaDB connections can leave transactions open, growing InnoDB's history list until the database stalls.
- GitHub is previewing native stacked PRs for splitting a large change into dependent pull requests.

## Links

### Top stories

- [Node Moves to Enable Temporal By Default](https://github.com/nodejs/node/pull/61806) — Richard Lau's PR to turn on Temporal by default, following V8 14.4 and Temporal reaching stage 4, ahead of Node 26. (summary from the issue)
- [Node.js 24.15.0 (LTS) Released](https://nodejs.org/en/blog/release/v24.15.0) — LTS release making `require(esm)` and the module compile cache stable, with `--max-heap-size` and OpenSSL 4.0 build support. (summary from the issue)

### Articles

- [The OWASP NPM Security Best Practices Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/NPM_Security_Cheat_Sheet.html) — A maintained npm security checklist, recently extended with lifecycle scripts, typosquatting, trusted publishing and dependency confusion. (summary from the issue)
- [Uses for Nested Promises](https://blog.jcoglan.com/2026/03/23/uses-for-nested-promises/) — James Coglan revisits the 2013 Promises/A+ debate about monadic promises and changes his view after a real concurrency problem. (summary from the issue)
- [The Simplest C-to-WebAssembly-to-Node Pipeline](https://github.com/peterc/webassembly-simplest-demo) — Peter Cooper's minimal steps to compile a C function to WASM and call it from Node. (summary from the issue)
- [What We Learned Building a Rust Runtime for TypeScript](https://encore.dev/blog/rust-runtime) — Encore shares lessons from building a Rust-based runtime for TypeScript backends. (summary from the issue)
- [Build a Movie Watchlist with Node.js, TypeScript, and MongoDB](https://www.thepolyglotdeveloper.com/2026/04/build-movie-watchlist-nodejs-typescript-mongodb/) — Nic Raboy's tutorial building a small watchlist app on Node, TypeScript and MongoDB. (summary from the issue)

### Code and tools

- [Pompelmi 1.0](https://pompelmi.app/) — ClamAV wrapper for scanning file uploads from Node with no daemon, now at its first stable release. (summary from the issue)
- [Pompelmi repo](https://github.com/pompelmi/pompelmi) — Source code for Pompelmi. (summary from the issue)
- [Pompelmi 1.0.0 release](https://github.com/pompelmi/pompelmi/releases/tag/1.0.0) — Release notes for 1.0. (summary from the issue)
- [officeParser](https://officeparser.harshankur.com/) — Parses docx, pptx, xlsx, odt and other office formats. (summary from the issue)
- [officeParser repo](https://github.com/harshankur/officeParser) — Source code for officeParser. (summary from the issue)
- [Micro-ML](https://github.com/AdamPerlinski/micro-ml) — About 56KB WASM library for regression, smoothing, clustering, classification and forecasting without TensorFlow.js. (summary from the issue)
- [Audio](https://github.com/audiojs/audio) — High-level audio editing in Node (trim, loudness, fades, note and chord detection, filters) without ffmpeg. (summary from the issue)
- [x-win](https://github.com/miniben-90/x-win) — Reads open and active window details (position, size, icon, title, process and memory) on macOS, Linux and Windows. (summary from the issue)
- [terminal-image 4.3](https://github.com/sindresorhus/terminal-image) — Shows images in the terminal as ANSI blocks or at full resolution where supported. (summary from the issue)
- [Jazzer.js 4.0](https://github.com/CodeIntelligenceTesting/jazzer.js) — Coverage-guided in-process fuzzer for Node based on libFuzzer, now supporting pure ESM. (summary from the issue)
- [Chartbrew 5.0](https://github.com/chartbrew/chartbrew) — Live data dashboard app built on Node and React. (summary from the issue)
- [Happy DOM 20.9](https://github.com/capricorn86/happy-dom/wiki/) — Headless JavaScript implementation of a web browser, often used in tests. (summary from the issue)
- [Color Thief 3.0](https://lokeshdhakar.com/projects/color-thief/) — Extracts colour palettes from images. (summary from the issue)
- [node-mssql 12.3](https://github.com/tediousjs/node-mssql) — Microsoft SQL Server client. (summary from the issue)
- [GramIO 0.9](https://github.com/gramiojs/gramio) — Framework for the Telegram Bot API. (summary from the issue)

### Elsewhere in the ecosystem

- [FluidCAD](https://fluidcad.io/) — Parametric CAD in JavaScript with live updates as you code, built on OpenCascade.js. (summary from the issue)
- [windows95 in Electron](https://github.com/felixrieseberg/windows95) — Windows 95 in an Electron app; v5 adds a shared `Z:` folder, ISO mounting and clipboard sharing. (summary from the issue)
- [Orinoco: young generation garbage collection](https://v8.dev/blog/orinoco) — A ten-year-old V8 post on its parallel and concurrent garbage collector, now central to Node performance. (summary from the issue)
- [Git commands before reading code](https://piechowski.io/post/git-commands-before-reading-code/) — Ally Piechowski's git commands for getting oriented in large, multi-contributor repos. (summary from the issue)
- [The AWS Lambda 'Kiss of Death'](https://shatteredsilicon.net/the-aws-lambda-kiss-of-death/) — How connection reuse with MySQL or MariaDB on Lambda can leave transactions dangling until InnoDB's history list freezes the database. (summary from the issue)
- [Stacked PRs (gh-stack)](https://github.github.com/gh-stack/) — GitHub's private preview of native stacked pull requests. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v24.15.0) — Runtime; 24.15.0 LTS stabilises `require(esm)` and the compile cache and adds `--max-heap-size`. · area: runtime
- [Encore](https://encore.dev/blog/rust-runtime) — TypeScript backend framework with a Rust runtime. · area: web-frameworks
- [pompelmi](https://github.com/pompelmi/pompelmi) — ClamAV-based upload scanning for Node; 1.0 is stable. · area: security
- [officeparser](https://github.com/harshankur/officeParser) — Office document parser. · area: utilities
- [micro-ml](https://github.com/AdamPerlinski/micro-ml) — Small WASM machine learning toolkit. · area: ai-llm
- [audio](https://github.com/audiojs/audio) — High-level audio manipulation without ffmpeg. · area: utilities
- [x-win](https://github.com/miniben-90/x-win) — Cross-platform window inspection. · area: utilities
- [terminal-image](https://github.com/sindresorhus/terminal-image) — Images in the terminal; 4.3 released. · area: cli-terminal
- [jazzer.js](https://github.com/CodeIntelligenceTesting/jazzer.js) — Coverage-guided fuzzer; 4.0 supports pure ESM. · area: testing
- [Chartbrew](https://github.com/chartbrew/chartbrew) — Live data dashboards on Node and React; 5.0 released. · area: observability
- [happy-dom](https://github.com/capricorn86/happy-dom/wiki/) — Headless browser implementation for tests; 20.9 released. · area: testing
- [Color Thief](https://lokeshdhakar.com/projects/color-thief/) — Image colour palette extraction; 3.0 released. · area: utilities
- [mssql](https://github.com/tediousjs/node-mssql) — SQL Server client; 12.3 released. · area: databases-orms
- [GramIO](https://github.com/gramiojs/gramio) — Telegram Bot API framework; 0.9 released. · area: utilities
- [FluidCAD](https://fluidcad.io/) — Parametric CAD for JavaScript on OpenCascade.js. · area: utilities
- [windows95](https://github.com/felixrieseberg/windows95) — Windows 95 in Electron; 5.0 released. · area: utilities
- [gh-stack](https://github.github.com/gh-stack/) — GitHub stacked PRs preview. · area: devops-infra

## Worth learning next

- The Temporal API, ahead of Node 26 enabling it by default.
- Walk through the OWASP npm cheat sheet against your own CI and publishing setup.
- Connection handling for relational databases on AWS Lambda (RDS Proxy, transaction cleanup).

## Source

- Issue on the web: https://nodeweekly.com/issues/620
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d97177207a510d)
