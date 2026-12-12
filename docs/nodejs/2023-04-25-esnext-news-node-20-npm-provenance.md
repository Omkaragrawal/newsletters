---
title: "ES.next News: Node.js 20; npm package provenance; Vite 4.3; ESLint v8.39.0; event loop"
source: "ES.next News"
date: 2023-04-25
topic: nodejs
tags: [esnext-news, nodejs-releases, npm-provenance, supply-chain-security, event-loop]
link: ""
gmail_thread: "187b892ace996284"
---

## Summary

Node.js 20 is out with an experimental permission model, a stable test runner, V8 11.3 and a new single-executable workflow, and npm adds package provenance for packages built on GitHub Actions. The issue also covers Vite 4.3's dev-server speedups, ESLint 8.39's faster comment lookups and a guide to scheduling work in the event loop.

## Key takeaways

- Node.js 20 ships an experimental permission model to restrict resource access, custom ESM loader hooks nearing stable, a stable test runner and official ARM64 Windows support.
- V8 11.3 in Node 20 brings `toReversed()`, `toSorted()`, `toSpliced()`, `with()` and the RegExp `/v` flag; URL, `fetch()` and EventTarget got faster.
- Single executable apps in Node 20 are now built by injecting a blob that Node prepares from a JSON config, not the raw JS file.
- Publish with `npm publish --provenance` from GitHub Actions to attach verifiable data linking a package to its source repo and build.
- Vite 4.3 streamlined resolve logic and caches lookups for package.json, tsconfig files and resolved URLs; ESLint 8.39 cut lint time for eslint-plugin-jsdoc rules by 6-11%.
- Choosing between microtasks, macrotasks and render-timed callbacks decides when code runs in the event loop and can matter for performance.

## Links

- [Node.js 20 is now available](https://nodejs.org/en/blog/announcements/v20-release-announce) — The Node 20 announcement covering the permission model, loader hooks, V8 11.3, the stable test runner, performance work, SEA changes, ARM64 Windows and WASI. (summary from the issue)
- [Change Array by copy](https://2ality.com/2022/04/change-array-by-copy.html) — Axel Rauschmayer's explainer on the non-destructive array methods now in V8 11.3. (summary from the issue)
- [RegExp /v flag](https://2ality.com/2022/11/regexp-v-flag.html) — Explainer on the RegExp flag that makes character classes and class escapes more powerful. (summary from the issue)
- [Single executable applications docs](https://nodejs.org/api/single-executable-applications.html#single-executable-applications) — Node documentation for the new blob-based single-executable build steps. (summary from the issue)
- [Introducing npm package provenance](https://github.blog/2023-04-19-introducing-npm-package-provenance/) — GitHub announces provenance for npm packages built on GitHub Actions via the `--provenance` flag. (summary from the issue)
- [npm Registry Code Signing](https://socket.dev/blog/npm-provenance) — Bradley Meck Farias of Socket goes further into how npm provenance and signing work. (summary from the issue)
- [Vite 4.3 is out](https://vitejs.dev/blog/announcing-vite4-3.html) — Vite's release post on dev-server performance from streamlined resolution and smarter caching. (summary from the issue)
- [ESLint v8.39.0 released](https://eslint.org/blog/2023/04/eslint-v8.39.0-released/) — ESLint release with faster comment-search methods in SourceCode, following Marvin Hagemeister's profiling. (summary from the issue)
- [Picking the right tool for maneuvering JavaScript's event loop](https://www.macarthur.me/posts/navigating-the-event-loop) — Alex MacArthur compares the APIs for scheduling code at different points of an event-loop iteration. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 20 adds the permission model, stable test runner, V8 11.3 and ARM64 Windows support. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package manager; adds `--provenance` for publishing from GitHub Actions. · area: security
- [vite](https://www.npmjs.com/package/vite) — Frontend build tool; 4.3 speeds up the dev server. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — Linter; 8.39.0 speeds up comment-search methods. · area: build-tooling
- [eslint-plugin-jsdoc](https://www.npmjs.com/package/eslint-plugin-jsdoc) — JSDoc lint rules that run 6-11% faster with ESLint 8.39. · area: build-tooling

## Worth learning next

- Publish internal packages with npm provenance from GitHub Actions.
- Event loop phases in Node: process.nextTick, microtasks, setImmediate and timers.
- Trial the Node 20 permission model on a webhook worker.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/187b892ace996284)
