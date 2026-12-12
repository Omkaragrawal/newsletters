---
title: "Node Weekly #434: Node.js 18 released"
source: "Node Weekly"
date: 2022-04-21
topic: nodejs
tags: [node-weekly, nodejs-releases, node-18, npm, debugging]
link: "https://nodeweekly.com/issues/434"
gmail_thread: "1804d4a2c2db09fd"
---

## Summary

Node.js 18 shipped as the new Current release, due to become LTS in October and supported until 2025. The issue also has a roundup of popular Node frameworks in 2022, an argument against npm link with a safer alternative, and tools including chalk-animation, node-sqlite3 5.0.4 and Gaxios 5.0.

## Key takeaways

- Node.js 18 is out as Current, moves to LTS in October 2022 and is supported until 2025.
- npm link has pitfalls (global installs, mismatched dependencies); the link package, run through npx, is a safer way to test local packages.
- node-sqlite3 5.0.4 adds prebuilt binaries for musl and arm64 Linux, so Alpine and ARM installs no longer need a compile step.
- Google Auth Library for Node.js reached v8.0 and Gaxios 5.0 offers an Axios-style API on top of node-fetch.
- A Node framework roundup ranks back-end, full-stack and CMS frameworks by surveys and GitHub stars.

## Links

- [Node.js 18 (Current) Released](https://nodejs.org/en/blog/announcements/v18-release-announce/) — Release announcement for Node 18, which becomes LTS in October and is supported until 2025. (summary from the issue)
- [The Most Popular Node.js Frameworks in 2022](https://stackdiary.com/node-js-frameworks/) — List of popular back-end, full-stack and CMS frameworks based on surveys and GitHub stars. (summary from the issue)
- [Four Reasons to Avoid using npm link](https://hirok.io/posts/avoid-npm-link) — Explains the problems with npm link and offers the link package via npx as a safer option. (summary from the issue)

### Quick bytes

- [Node.js 18 Released (OpenJS Foundation)](https://openjsf.org/blog/2022/04/19/nodejs-18-released/) — Business-focused write-up of the Node 18 release. (summary from the issue)
- [JS Party: interview with Postgres.js creator Rasmus Porsager](https://changelog.com/jsparty/221) — Podcast episode with the creator of Postgres.js. (summary from the issue)

### Articles

- [Writing a Node App with ClojureScript and nbb](https://www.youtube.com/watch?v=_-G9EKaAyuI) — Video building a Node app in ClojureScript with the nbb scripting environment. (summary from the issue)
- [How to Debug Node.js Code Using Multiple Tools](https://kinsta.com/blog/node-debug/) — High-level overview of several ways to debug Node code. (summary from the issue)

### Code & Tools

- [chalk-animation](https://github.com/bokub/chalk-animation) — Rainbow, pulse and glitch animations for terminal text. (summary from the issue)
- [WebDAV 4.9](https://github.com/perry-mitchell/webdav-client) — TypeScript client for WebDAV file management over HTTP. (summary from the issue)
- [Gladys Assistant](https://gladysassistant.com/) — Privacy-first open-source home assistant that runs on Linux and Raspberry Pi and uses Node internally. (summary from the issue)
- [node-sqlite3 5.0.4](https://github.com/TryGhost/node-sqlite3) — Async SQLite3 bindings; this point release adds prebuilt musl and arm64 Linux binaries. (summary from the issue)
- [zx 6.1](https://github.com/google/zx) — New release of Google's JavaScript shell-scripting tool. (summary from the issue)
- [Google Auth Library for Node.js v8.0](https://github.com/googleapis/google-auth-library-nodejs) — Major release of Google's authentication library for Node. (summary from the issue)
- [Mineflayer 4.3](https://github.com/PrismarineJS/mineflayer) — High-level API for building Minecraft bots. (summary from the issue)
- [Gaxios 5.0](https://github.com/googleapis/gaxios) — HTTP library with an Axios-style interface built over node-fetch. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 18.0.0 released as Current. · area: runtime
- [link](https://www.npmjs.com/package/link) — Safer alternative to npm link for testing local packages. · area: build-tooling
- [postgres](https://www.npmjs.com/package/postgres) — Postgres.js client, whose author is interviewed. · area: databases-orms
- [nbb](https://www.npmjs.com/package/nbb) — ClojureScript scripting on Node. · area: runtime
- [chalk-animation](https://github.com/bokub/chalk-animation) — Animated terminal text. · area: cli-terminal
- [webdav](https://github.com/perry-mitchell/webdav-client) — WebDAV client in TypeScript; 4.9 released. · area: http-networking
- [Gladys Assistant](https://gladysassistant.com/) — Open-source home automation assistant built on Node. · area: utilities
- [sqlite3](https://github.com/TryGhost/node-sqlite3) — Async SQLite3 bindings; 5.0.4 adds musl and arm64 prebuilds. · area: databases-orms
- [zx](https://github.com/google/zx) — JavaScript shell scripting; 6.1 released. · area: cli-terminal
- [google-auth-library](https://github.com/googleapis/google-auth-library-nodejs) — Google auth for Node; 8.0 released. · area: security
- [mineflayer](https://github.com/PrismarineJS/mineflayer) — Minecraft bot API; 4.3 released. · area: utilities
- [gaxios](https://github.com/googleapis/gaxios) — Axios-style HTTP client over node-fetch; 5.0 released. · area: http-networking

## Worth learning next

- What Node 18 brings (fetch, test runner, Web Streams) and planning the upgrade once it hits LTS.
- Testing local packages with workspaces instead of npm link.

## Source

- Issue on the web: https://nodeweekly.com/issues/434
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1804d4a2c2db09fd)
