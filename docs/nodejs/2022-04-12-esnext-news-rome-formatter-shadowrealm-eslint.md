---
title: "ES.next News: Formatter for JS & TS; `ShadowRealm` – a better `eval()`; shim for Import Maps; ESLint rules for async code"
source: "ES.next News"
date: 2022-04-12
topic: nodejs
tags: [esnext-news, rome, shadowrealm, import-maps, eslint]
link: ""
gmail_thread: "1801dea27266bb72"
---

## Summary

Rome releases its formatter for JavaScript and TypeScript, written in Rust, close to Prettier's style and tolerant of syntax errors. The issue also explains the ShadowRealm proposal as a better `eval()`, how ES Module Shims became a production Import Maps polyfill, and 14 ESLint rules that catch mistakes in asynchronous code.

## Key takeaways

- Rome Formatter mimics Prettier's output, keeps working on code with syntax errors, and was 9-12 times faster than Prettier in Rome's tests; CSS, HTML and JSON support is planned.
- A `ShadowRealm` instance has its own global scope; code evaluated in it can change only that realm's globals, not the real ones.
- Import maps were supported for about 70% of users at the time and Firefox had started implementing them; ES Module Shims polyfills them for the rest.
- Useful core ESLint rules for async code include `no-async-promise-executor`, `no-await-in-loop`, `no-promise-executor-return`, `require-atomic-updates` and `prefer-promise-reject-errors`.
- For TypeScript, `@typescript-eslint/no-floating-promises` and `no-misused-promises` catch unhandled or misused promises; eslint-plugin-node adds callback and sync-call rules.

## Links

- [Rome Formatter release](https://rome.tools/blog/2022/04/05/rome-formatter-release) — Rome announces its Rust-based formatter for JS and TS that follows Prettier's style, handles invalid code and runs much faster. (summary from the issue)
- [ShadowRealms – an ECMAScript proposal for a better eval()](https://2ality.com/2022/04/shadow-realms.html) — A 2ality explanation of the ShadowRealm class for evaluating code in an isolated global scope. (summary from the issue)
- [How ES Module Shims became a production Import Maps polyfill](https://guybedford.com/es-module-shims-production-import-maps) — Guy Bedford covers the polyfill's architecture, how its polyfill mode came about, benchmarks and future plans. (summary from the issue)
- [14 ESLint rules to help you write asynchronous code in JavaScript](https://maximorlov.com/linting-rules-for-asynchronous-code-in-javascript/) — Maxim Orlov explains core, Node and typescript-eslint rules that catch common async bugs. (summary from the issue)

## Packages and tools

- [Rome](https://rome.tools/) — Rust-based toolchain for web code; its new formatter targets JavaScript and TypeScript. · area: build-tooling
- [es-module-shims](https://www.npmjs.com/package/es-module-shims) — Polyfill for import maps and newer module features in browsers that lack them. · area: frontend-ui
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter with core rules for async code. · area: build-tooling
- [@typescript-eslint/eslint-plugin](https://www.npmjs.com/package/@typescript-eslint/eslint-plugin) — ESLint rules for TypeScript, including no-floating-promises and no-misused-promises. · area: build-tooling
- [eslint-plugin-node](https://www.npmjs.com/package/eslint-plugin-node) — ESLint rules for Node.js, such as handle-callback-err and no-sync. · area: build-tooling
- [prettier](https://www.npmjs.com/package/prettier) — Code formatter whose style Rome Formatter mimics. · area: build-tooling

## Worth learning next

- Turn on `no-floating-promises` and `no-misused-promises` in a TypeScript backend to catch unhandled rejections.
- Watch how Rome (later Biome) compares with Prettier and ESLint for speed in large repos.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1801dea27266bb72)
