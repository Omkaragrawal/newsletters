---
title: "ES.next News: Node.js 16.9.0; ES Module Shims 1.0.0; Rome written in Rust; run third-party scripts in web workers; TC39 meeting"
source: "ES.next News"
date: 2021-09-28
topic: nodejs
tags: [esnext-news, javascript, nodejs-releases, corepack, import-maps, tc39]
link: ""
gmail_thread: "17c2c8b8e07f0d64"
---

## Summary

The first issue after the summer break leads with Node.js 16.9.0, which adds Corepack and upgrades V8 to 9.3. It also covers the 1.0 release of the ES Module Shims import-maps polyfill, the Rome toolchain's decision to rewrite in Rust, Partytown for running third-party scripts in a web worker, and a recap of the August 2021 TC39 meeting.

## Key takeaways

- Node.js 16.9.0 ships Corepack, which lets a project pin its package manager (Yarn or pnpm) through the `packageManager` field in package.json.
- The V8 9.3 upgrade in Node 16.9.0 brings `Object.hasOwn()` and the error `cause` option (`new Error(msg, { cause })`).
- ES Module Shims reached 1.0.0, a polyfill that makes import maps work in browsers that lack them.
- Rome, the all-in-one JavaScript toolchain, announced it will be rewritten in Rust.
- Partytown moves third-party scripts such as analytics into a web worker to keep the main thread free.

## Links

- [Node.js 16.9.0](https://nodejs.org/en/blog/release/v16.9.0/) — Release notes for Node 16.9.0 with Corepack, V8 9.3 (`Object.hasOwn`, error cause) and other changes. (summary from the issue)
- [ES Module Shims changelog](https://github.com/guybedford/es-module-shims/blob/main/CHANGELOG.md) — The changelog for the 1.0.0 release of Guy Bedford's import-maps polyfill. (summary from the issue)
- [Rome will be written in Rust](https://rome.tools/blog/2021/09/21/rome-will-be-rewritten-in-rust) — The Rome team announces that its JavaScript tool suite will move from TypeScript to Rust. (summary from the issue)
- [Introducing Partytown: run third-party scripts from a web worker](https://dev.to/adamdbradley/introducing-partytown-run-third-party-scripts-from-a-web-worker-2cnp) — Adam Bradley introduces a library that runs third-party scripts in a web worker instead of on the main thread. (summary from the issue)
- [Updates from the 85th meeting of TC39](https://dev.to/hemanth/updates-from-the-85th-meeting-of-tc39-2kep) — Hemanth's summary of proposal progress at the August 2021 TC39 meeting. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 16.9.0 adds Corepack and V8 9.3 with `Object.hasOwn` and error cause. · area: runtime
- [corepack](https://www.npmjs.com/package/corepack) — Bridge that installs and runs the package manager a project declares in package.json; bundled with Node 16.9.0. · area: build-tooling
- [es-module-shims](https://github.com/guybedford/es-module-shims) — Polyfill for import maps and newer module features; 1.0.0 released. · area: build-tooling
- [Rome](https://rome.tools/) — All-in-one JavaScript toolchain (linter, formatter, bundler) to be rewritten in Rust. · area: build-tooling
- [Partytown](https://dev.to/adamdbradley/introducing-partytown-run-third-party-scripts-from-a-web-worker-2cnp) — Library (npm scope builder.io) that relocates third-party scripts into a web worker. · area: frontend-ui

## Worth learning next

- Pin the package manager of your Node.js projects with Corepack and the `packageManager` field.
- Use the error `cause` option to keep the original error when rethrowing in services.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17c2c8b8e07f0d64)
