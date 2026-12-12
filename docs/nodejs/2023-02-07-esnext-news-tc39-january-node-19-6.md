---
title: "ES.next News: TC39 meeting January; Node v19.6.0; Vite 4.1.0; Go-like channels in JS; performance-optimizing ESLint"
source: "ES.next News"
date: 2023-02-07
topic: nodejs
tags: [esnext-news, tc39, nodejs-releases, vite, eslint]
link: ""
gmail_thread: "1862c3b2d55857b6"
---

## Summary

The January 2023 TC39 meeting moved "change Array by copy" and symbols as WeakMap keys to stage 4 and split iterator helpers into sync and async proposals. The issue also covers Node 19.6.0 (chained ESM loaders, `fs.statfs()`), Vite 4.1.0, Go-style channels built from promises, and a deep look at what makes ESLint slow.

## Key takeaways

- Stage 4: Change Array by copy (`toSorted()`, `toReversed()` and friends) and Symbols as WeakMap keys; Stage 3: `ArrayBuffer.prototype.transfer` and sync iterator helpers.
- Import assertions were demoted from stage 3 to stage 2; async context and prototype-pollution mitigation entered stage 1.
- Node 19.6.0 lets ESM loaders apply to the loaders that follow them (for example a TypeScript loader loading another loader written in TypeScript) and adds `fs.statfs()` for file-system info.
- Vite 4.1.0 adds an experimental option to skip the SSR transform, a reproducible manifest, `BROWSER`/`BROWSER_ARGS` in env files and clearing the console with "C".
- Go-like channels can be modelled in about ten lines with promises that are resolved from outside.
- ESLint's selector engine and AST conversion leave large time savings on the table; a linter in JS could reach sub-second runs.

## Links

- [Updates from the TC39 meeting in January 2023](https://dev.to/hemanth/updates-from-the-94th-tc39-meeting-48mb) — Hemanth's list of stage changes from the 94th TC39 meeting, from stage 4 down to stage 1. (summary from the issue)
- [Node v19.6.0 (Current)](https://nodejs.org/en/blog/release/v19.6.0/) — Node release notes with chained ESM loaders and the new `fs.statfs()` API. (summary from the issue)
- [Vite 4.1.0 changelog](https://github.com/vitejs/vite/blob/main/packages/vite/CHANGELOG.md#410-2023-02-02) — Vite changelog entry for 4.1.0 with the SSR-transform skip option, reproducible manifest and env-file browser settings. (summary from the issue)
- [Go-like channel in 10 lines of JavaScript](https://pedrocattori.dev/blog/go-like-channels-in-10-lines-of-javascript) — Pedro Cattori shows how remotely resolved promises let concurrent async functions coordinate like Go channels. (summary from the issue)
- [Speeding up the JavaScript ecosystem – ESLint](https://marvinh.dev/blog/speeding-up-javascript-ecosystem-part-3/) — Part three of Marvin Hagemeister's series, profiling ESLint's selector engine and AST conversion for speedups. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 19.6.0 chains ESM loaders and adds fs.statfs(). · area: runtime
- [vite](https://www.npmjs.com/package/vite) — Frontend dev server and build tool; 4.1.0 adds an SSR-transform skip option and reproducible manifest. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter, profiled for performance hot spots. · area: build-tooling
- [ts-node](https://www.npmjs.com/package/ts-node) — TypeScript execution for Node, used as an example ESM loader. · area: build-tooling

## Worth learning next

- Use the new non-mutating array methods (`toSorted`, `with`) in Node 20+ code.
- How Node ESM loader hooks work, for TypeScript or mocking.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1862c3b2d55857b6)
