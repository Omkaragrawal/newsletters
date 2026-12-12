---
title: "Node Weekly #413: A proposal to make npm safer?"
source: "Node Weekly"
date: 2021-11-11
topic: nodejs
tags: [node-weekly, npm-install-scripts, node-red, load-testing, job-scheduling]
link: "https://nodeweekly.com/issues/413"
gmail_thread: "17d1021efa1b48da"
---

## Summary

An npm RFC proposes making install scripts opt-in after recent compromised packages, and Node 17.1.0 adds JSON import assertions and a promise_hook module. The issue also covers Node-RED's growing role in industrial IoT, the Bree 7.0 job scheduler, load testing with Artillery and faster TypeScript monorepo builds with esbuild.

## Key takeaways

- An npm RFC would make install scripts opt-in, since they let any dependency run arbitrary commands on install.
- Node 17.1.0 adds JSON import assertions and a `promise_hook` module exposing V8's PromiseHook API.
- V8 9.7 adds `findLast` and `findLastIndex` to Arrays and TypedArrays.
- OpenJS Node.js certification exams moved from Node 14 to Node 16.
- Artillery simulates traffic spikes to load test Node APIs; esbuild can cut TypeScript monorepo build times sharply.
- Bree 7.0 schedules jobs with cron, dates or human-friendly intervals; depp finds unused and duplicate dependencies fast.

## Links

### Top stories

- [Node-RED in Industrial IoT: A Growing Standard](https://docs.umh.app/docs/concepts/node-red-in-industrial-iot/) — How the low-code Node-RED tool is gaining ground in industrial IoT. (summary from the issue)
- [Bree 7.0](https://jobscheduler.net/) — Job scheduler for Node with cron, date and human-friendly timing, built to run Forward Email. (summary from the issue)
- [Bree GitHub repo](https://github.com/breejs/bree) — Source for Bree. (summary from the issue)

### Quick bits

- [V8 release v9.7](https://v8.dev/blog/v8-release-97) — A minor V8 release adding findLast and findLastIndex. (summary from the issue)
- [OpenJS Node.js certification update to Node 16](https://openjsf.org/blog/2021/11/09/openjs-node-js-certification-version-update-node-js-14-to-node-js-16/) — The certification exams now follow Node 16 instead of Node 14. (summary from the issue)

### Articles and news

- [Proposal: Make npm's Install Scripts Opt In](https://github.com/npm/rfcs/pull/488) — RFC to make install scripts opt-in after recent compromised-package incidents. (summary from the issue)
- [Node v17.1.0 (Current) Released](https://nodejs.org/en/blog/release/v17.1.0/) — Adds JSON import assertions and a promise_hook module for V8's PromiseHook API. (summary from the issue)
- [Import assertions proposal](https://github.com/tc39/proposal-import-assertions) — The TC39 proposal behind JSON import assertions. (summary from the issue)
- [PR: promise_hook module](https://github.com/nodejs/node/pull/39283) — The Node pull request adding the promise_hook module. (summary from the issue)
- [A Guide to Load Testing Node APIs with Artillery](https://blog.appsignal.com/2021/11/10/a-guide-to-load-testing-nodejs-apis-with-artillery.html) — Using Artillery to simulate traffic spikes against an API. (summary from the issue)
- [How To Work with Files Using Streams in Node](https://www.digitalocean.com/community/tutorials/how-to-work-with-files-using-streams-in-node-js) — Beginner's guide to handling files efficiently with streams. (summary from the issue)
- [How to Speed Up Your TypeScript Monorepo with esbuild](https://mmazzarolo.com/blog/2021-11-06-speed-up-your-typescript-monorepo-with-esbuild/) — Compiling TypeScript with esbuild to shorten build times. (summary from the issue)
- [sudo rm -rf / === npm install](https://ghuntley.com/sudo-rm-rf/) — Geoffrey Huntley argues npm install scripts are as risky as pasting random shell commands. (summary from the issue)

### Code and tools

- [Depp](https://github.com/CryogenicPlanet/depp) — Go-based CLI that finds unused and duplicate dependencies in JS and TS projects. (summary from the issue)
- [JestTestGen](https://github.com/egm0121/jest-test-gen) — Generates Jest test files for existing code with mocked imports and stubs. (summary from the issue)
- [Slonik v25](https://github.com/gajus/slonik) — Postgres client that cuts boilerplate, guards against unsafe queries and helps debugging. (summary from the issue)
- [blake-hash](https://github.com/Brooooooklyn/blake-hash) — Rust-based Node bindings for the BLAKE3 hash function. (summary from the issue)
- [BLAKE3](https://github.com/BLAKE3-team/BLAKE3) — The reference BLAKE3 hash implementation. (summary from the issue)
- [BLAKE (hash function)](https://en.wikipedia.org/wiki/BLAKE_%28hash_function%29) — Wikipedia background on the BLAKE family of hashes. (summary from the issue)
- [randoma 2.0](https://github.com/sindresorhus/randoma) — User-friendly pseudorandom number generator. (summary from the issue)
- [node-fetch 3.1](https://github.com/node-fetch/node-fetch) — Lightweight Fetch API for Node, version 3.1. (summary from the issue)

## Packages and tools

- [node-red](https://www.npmjs.com/package/node-red) — Low-code flow tool used in industrial IoT. · area: utilities
- [bree](https://github.com/breejs/bree) — Job scheduler; 7.0. · area: messaging-queues
- [V8](https://v8.dev/) — Engine; 9.7 adds findLast and findLastIndex. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package manager; RFC to make install scripts opt-in. · area: security
- [Node.js](https://nodejs.org/) — Runtime; 17.1.0 adds JSON import assertions and promise_hook. · area: runtime
- [artillery](https://www.npmjs.com/package/artillery) — Load testing tool. · area: testing
- [esbuild](https://www.npmjs.com/package/esbuild) — Fast TypeScript and JS compiler. · area: build-tooling
- [depp](https://github.com/CryogenicPlanet/depp) — Unused and duplicate dependency finder. · area: build-tooling
- [jest-test-gen](https://github.com/egm0121/jest-test-gen) — Jest test file generator. · area: testing
- [slonik](https://github.com/gajus/slonik) — Postgres client; v25. · area: databases-orms
- [blake-hash](https://github.com/Brooooooklyn/blake-hash) — BLAKE3 bindings in Rust. · area: security
- [randoma](https://github.com/sindresorhus/randoma) — Seeded random number generator; 2.0. · area: utilities
- [node-fetch](https://github.com/node-fetch/node-fetch) — Fetch for Node; 3.1. · area: http-networking

## Worth learning next

- npm's ignore-scripts setting and allowlisting the packages that need install scripts.
- Load testing methodology: ramp-up phases, percentiles and realistic scenarios.

## Source

- Issue on the web: https://nodeweekly.com/issues/413
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17d1021efa1b48da)
