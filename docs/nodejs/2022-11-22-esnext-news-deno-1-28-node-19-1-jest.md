---
title: "ES.next News: Deno 1.28; Node v19.1.0; ESLint v8.28.0; Jest; Lerna"
source: "ES.next News"
date: 2022-11-22
topic: nodejs
tags: [esnext-news, deno, nodejs-releases, jest, testing, monorepos]
link: ""
gmail_thread: "1849fb1834cf12fd"
---

## Summary

Deno 1.28 makes npm compatibility stable, so Deno apps can import npm packages such as Prisma, Mongoose and React. The issue also covers Node.js 19.1.0 with test-runner function mocking, ESLint 8.28.0, a post explaining why Jest breaks `instanceof`, and a talk on Lerna under Nrwl's stewardship.

## Key takeaways

- Deno 1.28 stabilises npm support, opening up over 1.3 million npm modules, including data libraries like Prisma, Mongoose and MySQL drivers.
- Node.js 19.1.0 adds function mocking to the built-in test runner and recursive `fs.watch()` on Linux.
- ESLint 8.28.0 adds `ignoreClassFieldInitialValues` to `no-magic-numbers`.
- Jest runs tests inside `node:vm` contexts, so objects created in one realm can fail `instanceof` checks against classes from another; the post gives workarounds.
- Nrwl now maintains Lerna and the talk covers recent updates and plans.

## Links

- [Deno 1.28: stable support for npm](https://deno.com/blog/v1.28) — Release post announcing stable npm compatibility in Deno, letting apps use npm data and frontend libraries. (summary from the issue)
- [Node v19.1.0 (Current)](https://nodejs.org/en/blog/release/v19.1.0/) — Release notes highlighting test-runner function mocking and recursive `fs.watch()` on Linux. (summary from the issue)
- [ESLint v8.28.0 released](https://eslint.org/blog/2022/11/eslint-v8.28.0-released/) — Release post whose highlight is the new `ignoreClassFieldInitialValues` option for `no-magic-numbers`. (summary from the issue)
- [Learn why Jest breaks the instanceof operator](https://backend.cafe/should-you-use-jest-as-a-testing-library) — Manuel Spigolon explains how Jest's use of `node:vm` breaks `instanceof`, how it might be fixed and what to do today. (summary from the issue)
- [Lerna Reborn (video)](https://www.youtube.com/watch?v=CNdDv2MsBuw) — A 25-minute talk by James Henry on what Nrwl has changed in Lerna since taking it over and what is planned next. (summary from the issue)

## Packages and tools

- [Deno](https://deno.com/) — JavaScript/TypeScript runtime; 1.28 stabilises npm compatibility. · area: runtime
- [prisma](https://www.npmjs.com/package/prisma) — ORM named as now usable from Deno via npm. · area: databases-orms
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM named as now usable from Deno via npm. · area: databases-orms
- [mysql](https://www.npmjs.com/package/mysql) — MySQL driver named as now usable from Deno via npm. · area: databases-orms
- [react](https://www.npmjs.com/package/react) — UI library named as now usable from Deno via npm. · area: frontend-ui
- [vue](https://www.npmjs.com/package/vue) — UI framework named as now usable from Deno via npm. · area: frontend-ui
- [Node.js](https://nodejs.org/) — Runtime; 19.1.0 adds test-runner function mocking and recursive fs.watch on Linux. · area: runtime
- [eslint](https://github.com/eslint/eslint) — JavaScript linter; 8.28.0 adds ignoreClassFieldInitialValues to no-magic-numbers. · area: build-tooling
- [jest](https://www.npmjs.com/package/jest) — Test framework whose node:vm sandboxing breaks instanceof across realms. · area: testing
- [lerna](https://github.com/lerna/lerna) — Monorepo tool now maintained by Nrwl. · area: build-tooling

## Worth learning next

- Understand JavaScript realms and `node:vm` contexts, and why `instanceof` fails across them.
- Try `mock.fn()` in Node's built-in test runner as a replacement for simple Jest mocks.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1849fb1834cf12fd)
