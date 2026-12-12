---
title: "Node Weekly #377: An array of important security releases"
source: "Node Weekly"
date: 2021-02-25
topic: nodejs
tags: [node-weekly, security-releases, http2, serialization, desktop-apps]
link: "https://nodeweekly.com/issues/377"
gmail_thread: "177da516b773b208"
---

## Summary

The February 2021 security releases patch every maintained Node line, including a critical HTTP/2 denial-of-service bug, and Tauri is presented as a Rust-based Electron alternative. The issue also introduces Nicholas Zakas's Env library, the JOSS serialization format, a contrarian "drop Express" post, and tutorials on protobufs, Socket.io, PDF.js and logging, plus tools such as tldts, cron-parser and Tree-sitter.

## Key takeaways

- Node 15.10.0, 14.16.0, 12.21.0 and 10.24.0 fix security issues including a critical HTTP/2 DoS; upgrade any service that exposes HTTP/2.
- Tauri builds cross-platform desktop apps with a web frontend and a Rust backend instead of bundling Chromium like Electron.
- Env reads environment variables with explicit required/optional handling to catch missing config early.
- JOSS serializes types JSON can't, such as ArrayBuffer, BigInt and regexes, in static and streaming modes.
- Protocol Buffers give a compact, language-neutral alternative to JSON for Node services.
- The Linux Foundation offers a free intro Node.js course on edX.

## Links

- [Tauri: A New(ish) Framework for Building Desktop Apps with a Web Frontend](https://tauri.studio/en/) — Site for Tauri, a Rust-based, still-maturing alternative to Electron for desktop apps built with web tech (summary from the issue)
- [The February 2021 Security Releases Are Here](https://nodejs.org/en/blog/vulnerability/february-2021-security-releases/) — Node.js security advisory covering all maintained lines, including a critical HTTP/2 denial-of-service issue (summary from the issue)
- [Node v15.10.0](https://nodejs.org/en/blog/release/v15.10.0/) — Release notes for the Current line's security release (summary from the issue)
- [Node v14.16.0](https://nodejs.org/en/blog/release/v14.16.0/) — Release notes for the v14 LTS security release (summary from the issue)
- [Node v12.21.0](https://nodejs.org/en/blog/release/v12.21.0/) — Release notes for the v12 LTS security release (summary from the issue)
- [Node v10.24.0](https://nodejs.org/en/blog/release/v10.24.0/) — Release notes for the v10 security release (summary from the issue)
- [Introducing Env: A Better Way to Read Environment Variables](https://humanwhocodes.com/blog/2021/02/introducing-env-javascript-environment-variables/) — Nicholas Zakas introduces Env, a library for reading environment variables more safely (summary from the issue)

### Quick bits

- [Linux Foundation offers free Node.js class](https://www.zdnet.com/article/linux-foundation-offers-free-node-js-class/) — News of a free edX-based introduction to Node.js course (summary from the issue)
- [JOSS (JS Open Serialization Scheme)](https://github.com/wynntee/joss) — A serialization format that handles ArrayBuffer, BigInt, regexes and other types JSON can't, with static and streaming modes (summary from the issue)
- [JOSS blog post](https://www.wynntee.com/pages/serialization/index.html) — The author's write-up on the design of JOSS (summary from the issue)
- ['Why you should drop Express.js in 2021'](https://dev.to/romainlanz/why-you-should-drop-expressjs-in-2021-711) — An opinion piece arguing teams should move off Express, which the newsletter disagreed with but found thought-provoking (summary from the issue)

### Tutorials and stories

- [Working with Protobufs in Node](https://thecodebarbarian.com/working-with-protobufs-in-node-js.html) — Overview of Protocol Buffers as a compact, language-neutral format and how to use them from Node (summary from the issue)
- [Building a Real-Time Webapp with Node and Socket.io](https://blog.risingstack.com/real-time-node-js-webapp-socket-io/) — First part of a series on syncing data in real time without services like Pusher or Firebase (summary from the issue)
- [Building Your First AWS Lambda Function in VS Code](https://www.youtube.com/watch?v=DA3hlLxTl-8) — A short screencast building a first Lambda function from VS Code (summary from the issue)
- [One Developer's Contribution to Node.js Core](https://nestedquotes.ca/articles/nodejs-core-contribution/) — Jarrod Connolly describes how a change landed in Node core and the resources that helped (summary from the issue)
- [How to Extract Data From PDFs with PDF.js](https://writingjavascript.com/how-to-extract-pdf-data-with-pdfjs) — Pulling text and data out of PDF files using PDF.js (summary from the issue)
- [A Few Node.js Logging Best Practices](https://blog.logrocket.com/node-js-logging-best-practices/) — Practical tips for logging in Node applications (summary from the issue)
- [How to Use Vue.js Environment Modes with a Node.js Mock Data Layer](https://www.digitalocean.com/community/tutorials/how-to-use-vue-js-environment-modes-with-a-node-js-mock-data-layer) — Combines Vue environment modes with a Node mock data backend (summary from the issue)

### Code and tools

- [tldts: Library to Work with Complex Domain Names, Subdomains and URIs](https://github.com/remusao/tldts#readme) — Fast extraction of hostnames, domains and public suffixes from URLs, with Unicode support and TypeScript types (summary from the issue)
- [cron-parser: Node Library for Parsing `cron` Rules](https://github.com/harrisiirak/cron-parser) — Parses cron expressions for recurring schedules (summary from the issue)
- [Hexo 5.4: A Node-Powered Blog Framework](https://hexo.io/news/2021/02/21/hexo-5-4-0-released/) — Release notes for Hexo 5.4, the Node-based blog framework (summary from the issue)
- [PKCS11js: A Node Implementation of the PKCS#11 2.3 Interface](https://github.com/PeculiarVentures/pkcs11js) — Node bindings for PKCS#11, used to talk to hardware security modules and smart cards (summary from the issue)
- [Tree-Sitter: A Parser Generator Tool and Incremental Parsing Library](https://tree-sitter.github.io/tree-sitter/) — An incremental parser generator that builds and updates syntax trees, with Node bindings (summary from the issue)
- [Raw Node.js Release Data](https://github.com/chicoxyzzy/node-releases#readme) — A dataset of Node release versions, architectures, dates and LTS status (summary from the issue)
- [ZWS: A URL Shortener Based on Invisible Spaces](https://github.com/zws-im/zws) — A tongue-in-cheek URL shortener that encodes links as invisible characters (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; February 2021 security releases 15.10.0, 14.16.0, 12.21.0 and 10.24.0 fix a critical HTTP/2 DoS. · area: runtime
- [Tauri](https://tauri.studio/en/) — Rust-based framework for desktop apps with a web frontend. · area: frontend-ui
- [@humanwhocodes/env](https://humanwhocodes.com/blog/2021/02/introducing-env-javascript-environment-variables/) — Safer environment variable reading. · area: utilities
- [JOSS](https://github.com/wynntee/joss) — JS Open Serialization Scheme for types JSON lacks. · area: utilities
- [express](https://www.npmjs.com/package/express) — Web framework debated in the drop-Express opinion piece. · area: web-frameworks
- [protobufjs](https://www.npmjs.com/package/protobufjs) — Protocol Buffers for JavaScript. · area: utilities
- [socket.io](https://www.npmjs.com/package/socket.io) — Real-time bidirectional communication library. · area: http-networking
- [pdfjs-dist](https://www.npmjs.com/package/pdfjs-dist) — PDF.js distribution for parsing PDFs. · area: utilities
- [tldts](https://github.com/remusao/tldts#readme) — Domain, subdomain and public suffix parsing. · area: http-networking
- [cron-parser](https://github.com/harrisiirak/cron-parser) — Cron expression parser. · area: utilities
- [hexo](https://hexo.io/) — Node blog framework; 5.4 released. · area: build-tooling
- [pkcs11js](https://github.com/PeculiarVentures/pkcs11js) — PKCS#11 interface for hardware crypto devices. · area: security
- [tree-sitter](https://github.com/tree-sitter/node-tree-sitter) — Incremental parsing library with Node bindings. · area: build-tooling
- [node-releases](https://github.com/chicoxyzzy/node-releases#readme) — Raw Node release data. · area: utilities
- [zws](https://github.com/zws-im/zws) — URL shortener using zero-width spaces. · area: utilities

## Worth learning next

- HTTP/2 in Node: when to enable it, and how stream limits relate to DoS bugs.
- Protobuf versus JSON for internal service messages, including schema evolution.
- Real-time updates with Socket.io scaled across instances through a Redis adapter.

## Source

- Issue on the web: https://nodeweekly.com/issues/377
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/177da516b773b208)
