---
title: "Node Weekly #361: Node 15 released - what you need to know"
source: "Node Weekly"
date: 2020-10-22
topic: nodejs
tags: [node-weekly, nodejs-releases, unhandled-rejections, npm, rust]
link: "https://nodeweekly.com/issues/361"
gmail_thread: "175511785cd7680f"
---

## Summary

Node 15 arrives as the new feature-first line with V8 8.6, npm 7, experimental QUIC, AbortController and, most notably, unhandled promise rejections that now crash the process by default. The issue reminds readers that odd-numbered releases never become LTS, so production should stay on Node 14. It also covers NodeConf Remote, a new OpenJS services course, an upcoming heap-snapshot flag and tools such as Slonik, Nightwatch.js 1.5 and essentia.js.

## Key takeaways

- In Node 15 an unhandled rejection throws by default; `--unhandled-rejections=warn` restores the old behaviour.
- Node 15 ships V8 8.6, npm 7, experimental QUIC, AbortController for cancelling promise APIs and N-API 7.
- Node 15.0.1 quickly fixed a `crypto.randomFillSync` bug and moved to npm 7.0.3.
- Odd-numbered majors never become LTS; stay on Node 14 for production.
- `--heapsnapshot-near-heap-limit` is coming, to capture heap snapshots before an out-of-memory crash.
- Slonik v23 moved from Flow to TypeScript; Neon lets you write native Node modules in Rust.

## Links

- [Node 15 Released](https://medium.com/@nodejs/node-js-v15-0-0-is-here-deb00750f278) — The Node.js announcement of v15 with V8 8.6, throw-on-unhandled-rejection, experimental QUIC and npm 7. (summary from the issue)
- [AbortController in Node 15](https://nodejs.org/docs/latest-v15.x/api/globals.html#globals_class_abortcontroller) — Docs for the global AbortController used to cancel promise-based APIs. (summary from the issue)
- [N-API docs](https://nodejs.org/api/n-api.html) — Reference for N-API, now at version 7, for native addon authors. (summary from the issue)
- [npm 7.0.0 announcement](https://github.blog/2020-10-13-presenting-v7-0-0-of-the-npm-cli/) — The npm 7 release bundled with Node 15. (summary from the issue)
- [Node v15.0.1 Released](https://nodejs.org/en/blog/release/v15.0.1/) — Fix release for a crypto.randomFillSync bug, with npm 7.0.3. (summary from the issue)
- [crypto.randomFillSync bug report](https://github.com/nodejs/node/issues/35722) — The issue that prompted 15.0.1. (summary from the issue)

### A note on Node version numbers

- [Node.js releases](https://nodejs.org/en/about/releases/) — Release schedule chart showing which lines become LTS. (summary from the issue)

### News

- [NodeConf Remote 2020](https://www.nodeconfremote.com/) — The former NodeConf EU, free and virtual on November 2-6. (summary from the issue)
- [npm 7.0.3](https://blog.npmjs.org/post/632522213803933696/release-v703) — Fixes peer dependency installation among other bugs. (summary from the issue)
- [Node.js Services Development training course](https://openjsf.org/announcement/2020/10/20/new-nodejs-training-course-provides-a-deep-dive-into-nodejs-services-development/) — OpenJS and Linux Foundation course on building services with Node. (summary from the issue)

### Tutorials

- [Testing Non-Exported Functions](https://www.samanthaming.com/journal/2-testing-non-exported-functions/) — Techniques for testing functions a module doesn't export. (summary from the issue)
- [The --heapsnapshot-near-heap-limit Flag Coming to Node](https://twitter.com/JoyeeCheung/status/1319002537563885568) — Joyee Cheung on a flag that snapshots the heap as it nears its limit. (summary from the issue)
- [Neon Enables Embedding Rust Code in Node.js Apps](https://www.infoq.com/news/2020/10/neon-node-rust-modules/) — InfoQ on Neon, a toolchain for native Node modules in Rust. (summary from the issue)
- [Streaming Data from Amazon QLDB to DynamoDB with Node](https://dev.to/aws-heroes/real-time-streaming-for-amazon-qldb-3c3c) — Walkthrough of streaming QLDB changes into DynamoDB. (summary from the issue)

### Code and Tools

- [Slonik](https://github.com/gajus/slonik) — Postgres client with types, logging and assertions, now TypeScript in v23. (summary from the issue)
- [Nightwatch.js 1.5](https://nightwatchjs.org/) — End-to-end testing in Node against W3C WebDriver. (summary from the issue)
- [essentia.js](https://mtg.github.io/essentia.js/) — Music and audio analysis library running C++ via WebAssembly. (summary from the issue)
- [JZZ](https://github.com/jazz-soft/JZZ) — MIDI library bringing the Web MIDI API to Node and browsers. (summary from the issue)
- [Project Fonos](https://github.com/fonoster/fonos) — Open source, Kubernetes-based alternative to Twilio for programmable voice. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 15.0 adds V8 8.6, throw-on-unhandled-rejection, QUIC, AbortController and npm 7, followed by 15.0.1. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package manager; 7.0.3 fixes peer dependency installs. · area: build-tooling
- [neon](https://www.infoq.com/news/2020/10/neon-node-rust-modules/) — Rust toolchain for native Node modules. · area: build-tooling
- [slonik](https://github.com/gajus/slonik) — Typed Postgres client; v23 moves to TypeScript. · area: databases-orms
- [nightwatch](https://github.com/nightwatchjs/nightwatch) — WebDriver end-to-end testing; 1.5 released. · area: testing
- [essentia.js](https://mtg.github.io/essentia.js/) — Audio analysis via WebAssembly. · area: utilities
- [jzz](https://github.com/jazz-soft/JZZ) — MIDI for Node and browsers. · area: utilities
- [fonos](https://github.com/fonoster/fonos) — Programmable voice platform. · area: devops-infra

## Worth learning next

- Auditing code for unhandled promise rejections before moving to Node 15+.
- AbortController and AbortSignal patterns for cancelling timers, fetches and streams.
- Diagnosing out-of-memory crashes with heap snapshots.

## Source

- Issue on the web: https://nodeweekly.com/issues/361
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/175511785cd7680f)
