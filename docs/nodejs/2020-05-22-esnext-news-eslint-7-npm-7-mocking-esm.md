---
title: "ES.next News: ESLint v7.0.0; npm v7; mocking ES modules; zero-configuration bundler; Snowpack"
source: "ES.next News"
date: 2020-05-22
topic: nodejs
tags: [esnext-news, eslint, npm, es-modules, testing, build-tooling]
link: ""
gmail_thread: "1723c864fc48b0c2"
---

## Summary

A special catch-up edition with ESLint 7.0.0, the start of npm's blog series introducing npm v7, and a post on adding ES module support to the Testdouble.js mocking library. It also links Microbundle, a zero-configuration bundler for small modules, and an audio session on Snowpack and a future without bundling.

## Key takeaways

- ESLint 7.0.0 is released as a new major version; check the migration notes for breaking changes.
- npm began a blog series introducing npm v7, the next major version of the CLI.
- Mocking native ES modules is harder than mocking CommonJS; Testdouble.js added ESM support, and the post explains how.
- Microbundle bundles small libraries with zero configuration, built on Rollup.
- Snowpack's author discussed the idea of developing without a bundler in a 62-minute audio session.

## Links

- [ESLint v7.0.0 released](https://eslint.org/blog/2020/05/eslint-v7.0.0-released) — The ESLint 7.0.0 release announcement. (summary from the issue)
- [npm v7 series – introduction](https://blog.npmjs.org/post/617484925547986944/npm-v7-series-introduction) — The first post in npm's series introducing the v7 CLI. (summary from the issue)
- [Mock all you want: supporting ES modules in the Testdouble.js mocking library](https://dev.to/giltayar/mock-all-you-want-supporting-es-modules-in-the-testdouble-js-mocking-library-3gh1) — Gil Tayar explains how Testdouble.js gained support for mocking ES modules. (summary from the issue)
- [Microbundle](https://github.com/developit/microbundle) — Repo for a zero-configuration bundler for tiny modules, powered by Rollup. (summary from the issue)
- [Snowpack and our bundle less future](https://www.pscp.tv/w/1rmGPAYvWyyJN) — A 62-minute live audio session with Snowpack's Fred K. Schott on building without bundlers. (summary from the issue)

## Packages and tools

- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 7.0.0 released. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager; v7 introduced in a blog series. · area: build-tooling
- [testdouble](https://www.npmjs.com/package/testdouble) — Mocking library for tests, now able to mock ES modules. · area: testing
- [microbundle](https://github.com/developit/microbundle) — Zero-config bundler for small libraries, built on Rollup. · area: build-tooling
- [snowpack](https://github.com/pikapkg/snowpack) — Build tool for developing without bundling, discussed in the audio session. · area: build-tooling

## Worth learning next

- Loader-based ESM mocking in Node.js test suites.
- Using Microbundle to publish a small Node.js utility package.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1723c864fc48b0c2)
