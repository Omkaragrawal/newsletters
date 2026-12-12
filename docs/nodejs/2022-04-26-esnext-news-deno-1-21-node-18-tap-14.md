---
title: "ES.next News: Deno 1.21; Node.js 18; interview about Node.js 18; Parcel v2.5.0; faster class instantiation in V8; Test Anything Protocol (TAP) v14"
source: "ES.next News"
date: 2022-04-26
topic: nodejs
tags: [esnext-news, nodejs-releases, deno, v8, testing]
link: ""
gmail_thread: "180661ead62e78db"
---

## Summary

Node.js 18 is out with the Fetch API, the Web Streams API and a built-in test runner, plus a short video interview with its release lead and TSC chair. Deno 1.21 starts moving away from type checking before running code, Parcel 2.5.0 adds Web Extension manifest v3 support, V8 explains how it sped up class field initialisation, and TAP 14 is published after seven years.

## Key takeaways

- Node.js 18 highlights: global Fetch API, Web Streams API and a built-in test runner; it enters long-term support on 2022-10-25.
- Deno 1.21 adds `deno check` for type checking, a first step toward `deno run` no longer type-checking unless asked with `--check`.
- Deno 1.21 also handles uncaught exceptions browser-style via `error` events and `reportError()`, makes `deno fmt` and `deno lint` incremental, and adds BDD-style tests, mocking, snapshots and FakeTime to `deno test`.
- `Deno.run()` will be replaced by `Deno.spawn()`, `Deno.spawnSync()` and the low-level `Deno.spawnChild()`.
- Parcel 2.5.0 supports Web Extension manifest v3, `__dirname`/`__filename` in Node.js targets, and `in` checks on `process.env`.
- Since V8 9.7, initialising public fields, private fields and private methods in class instances is no longer much slower than plain property assignment.
- TAP 14 standardises existing practice: YAML diagnostic blocks must be valid YAML indented two spaces, subtests nest TAP streams, and pragmas set boolean switches for the harness.

## Links

- [Deno 1.21](https://deno.com/blog/v1.21) — Release post for Deno 1.21: `deno check`, browser-style error handling, editor and test-runner improvements and the new subprocess APIs. (summary from the issue)
- [Node.js 18 is now available!](https://nodejs.org/en/blog/announcements/v18-release-announce/) — The Node.js 18 announcement, highlighting fetch, Web Streams and the built-in test runner. (summary from the issue)
- [Beth Griggs & Michael Dawson talk about the Node.js 18 release](https://www.youtube.com/watch?v=RSGNzEOk6bA) — A 5½-minute video in which the release lead and TSC chair discuss Node 18's main features and how to help before LTS. (summary from the issue)
- [Parcel v2.5.0 release](https://github.com/parcel-bundler/parcel/releases/tag/v2.5.0) — Release notes for Parcel 2.5.0 with manifest v3 support, `__dirname`/`__filename` for Node targets and bug fixes. (summary from the issue)
- [Faster initialization of instances with new class features](https://v8.dev/blog/faster-class-features) — The V8 blog explains how class field and private method initialisation was made as fast as property assignment. (summary from the issue)
- [TAP version 14 specification](https://testanything.org/tap-version-14-specification.html) — The TAP 14 spec, adding subtests, pragmas and stricter YAML diagnostics to the text format test runners emit. (summary from the issue)
- [TAP 14 specification pull request](https://github.com/TestAnything/Specification/pull/25) — The PR where Isaac Z. Schlueter set the goal of small, uncontroversial changes that catalogue existing practice. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; v18 adds fetch, Web Streams and a built-in test runner. · area: runtime
- [Deno](https://deno.com/) — JavaScript/TypeScript runtime; 1.21 adds `deno check` and new subprocess APIs. · area: runtime
- [parcel](https://www.npmjs.com/package/parcel) — Bundler; 2.5.0 adds manifest v3 and Node.js target improvements. · area: build-tooling
- [V8](https://v8.dev/) — JavaScript engine; class field and private method initialisation is fast since 9.7. · area: runtime
- [tap](https://www.npmjs.com/package/tap) — node-tap test framework, one of the TAP producers the v14 spec builds on. · area: testing

## Worth learning next

- Move a project's HTTP calls to Node 18's built-in fetch and check undici-specific behaviours.
- Learn the TAP format, which `node --test` also outputs, to plug test results into CI reporters.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/180661ead62e78db)
