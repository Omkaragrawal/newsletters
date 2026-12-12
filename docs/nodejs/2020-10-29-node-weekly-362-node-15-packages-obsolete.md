---
title: "Node Weekly #362: 'Node.js 15 makes 7 of my packages obsolete. This is a good thing.'"
source: "Node Weekly"
date: 2020-10-29
topic: nodejs
tags: [node-weekly, npm, lts, testing, security]
link: "https://nodeweekly.com/issues/362"
gmail_thread: "175757aa7a84de43"
---

## Summary

npm gets a public roadmap and feedback process now that it is run as a GitHub project, and Node 14 officially becomes LTS with v14.15.0. Sindre Sorhus notes that Node 15's built-ins (promisified timers, `Promise.any`, `replaceAll`) make seven of his packages unnecessary. Next.js 10, Node 10.23.0 and npm 7.0.6 are also out, and tools include SpeedScope, JSDB 1.0, lockfile-lint and SuperTest 6.0.

## Key takeaways

- Node 14 is LTS from v14.15.0 and supported until at least April 2023.
- Node 15 makes small helper packages redundant: await-able timers, `Promise.any()` and `String.prototype.replaceAll()` are built in.
- npm now has a public roadmap repo and a new feedback process.
- Next.js 10 adds image optimisation, React 17 support, Analytics with Web Vitals and Next.js Commerce.
- node-sass is built on deprecated libsass and only gets maintenance; 5.0 adds Node 15 support.
- lockfile-lint checks npm and Yarn lockfiles for risky sources.

## Links

- [Introducing the Public npm Roadmap](https://github.blog/2020-10-22-introducing-the-npm-public-roadmap-and-a-new-feedback-process/) — GitHub publishes npm's roadmap and a new way to give feedback. (summary from the issue)
- [Node 14 Becomes LTS; v14.15.0 Released](https://nodejs.org/en/blog/release/v14.15.0/) — The release that moves Node 14 into Long Term Support. (summary from the issue)
- [Next.js 10 Released](https://nextjs.org/blog/next-10) — Image optimisation, React 17, Analytics and Commerce. (summary from the issue)
- [How Node 15 Made Some of Sindre's Packages Obsolete](https://twitter.com/sindresorhus/status/1320788906888089600) — Sindre Sorhus lists seven packages replaced by Node 15 built-ins. (summary from the issue)
- [Node v10.23.0 (LTS) Released](https://nodejs.org/en/blog/release/v10.23.0/) — Upgrades npm to 6.14.8 and N-API to v7. (summary from the issue)
- [npm v7.0.6](https://blog.npmjs.org/post/633157293589004288/release-v706) — More bug fixes and dependency updates. (summary from the issue)

### Tutorials

- [Running Node on iOS and iPadOS via iSH](https://2ality.com/2020/10/ish-node-ios.html) — Axel Rauschmayer gets Node running in the iSH Linux shell on iOS. (summary from the issue)
- [How to Use Sharp for Image Processing](https://trevorlasn.com/blog/sharp-high-performance-node-js-image-processing-library) — Introduction to Sharp, a fast libvips-based image resizing module. (summary from the issue)
- [A Quick Introduction to Elasticsearch for Node Developers](https://livecodestream.dev/post/2020-10-26-a-quick-introduction-to-elasticsearch-for-node-developers/) — Adding document search to a Node app with Elasticsearch. (summary from the issue)
- [We've all been there](https://twitter.com/catalinmpit/status/1318813696387371008) — A joke about losing a day debugging fine code when the Node version was the culprit. (summary from the issue)

### Code and Tools

- [SpeedScope](https://www.speedscope.app/) — Interactive web viewer for performance profiles in many formats. (summary from the issue)
- [JSDB 1.0](https://ar.al/2020/10/20/introducing-jsdb/) — In-memory Node database that persists to a JavaScript transaction log. (summary from the issue)
- [node-sass](https://github.com/sass/node-sass) — libsass bindings, maintenance only; 5.0 supports Node 15. (summary from the issue)
- [WebdriverIO 6.7](https://github.com/webdriverio/webdriverio) — Browser and mobile automation test framework on WebDriver and Appium. (summary from the issue)
- [mediasource](https://github.com/feross/mediasource) — Exposes the MediaSource API as a writable stream for media elements. (summary from the issue)
- [lockfile-lint](https://github.com/lirantal/lockfile-lint) — Lints lockfiles to catch security problems. (summary from the issue)
- [ProtoCat](https://github.com/grissius/protocat) — Minimal, type-safe gRPC framework. (summary from the issue)
- [SuperTest 6.0](https://github.com/visionmedia/supertest) — Fluent assertions against Node HTTP servers. (summary from the issue)
- [csprng](https://github.com/lukeed/csprng) — Isomorphic wrapper around secure random bytes. (summary from the issue)
- [Falcor](https://github.com/Netflix/falcor) — Netflix's library for efficient data fetching. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package manager; public roadmap and v7.0.6. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 14.15.0 starts LTS, 10.23.0 released. · area: runtime
- [next](https://nextjs.org/blog/next-10) — React framework; 10 adds image optimisation and React 17. · area: frontend-ui
- [sharp](https://www.npmjs.com/package/sharp) — High-performance image processing on libvips. · area: utilities
- [@elastic/elasticsearch](https://www.npmjs.com/package/@elastic/elasticsearch) — Elasticsearch client for Node. · area: databases-orms
- [speedscope](https://www.speedscope.app/) — Profile viewer. · area: observability
- [JSDB](https://ar.al/2020/10/20/introducing-jsdb/) — In-memory database with a JS transaction log; 1.0 released. · area: databases-orms
- [node-sass](https://github.com/sass/node-sass) — libsass bindings; 5.0 adds Node 15. · area: build-tooling
- [webdriverio](https://github.com/webdriverio/webdriverio) — Automation test framework; 6.7 released. · area: testing
- [mediasource](https://github.com/feross/mediasource) — MediaSource as a writable stream. · area: frontend-ui
- [lockfile-lint](https://github.com/lirantal/lockfile-lint) — Lockfile security linter. · area: security
- [protocat](https://github.com/grissius/protocat) — gRPC framework. · area: http-networking
- [supertest](https://github.com/visionmedia/supertest) — HTTP assertions; 6.0 released. · area: testing
- [csprng](https://github.com/lukeed/csprng) — Secure random bytes everywhere. · area: security
- [falcor](https://github.com/Netflix/falcor) — Efficient data fetching. · area: http-networking

## Worth learning next

- Planning LTS upgrades: moving services from Node 12 to 14.
- Lockfile hygiene and registry pinning to reduce supply-chain risk.

## Source

- Issue on the web: https://nodeweekly.com/issues/362
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/175757aa7a84de43)
