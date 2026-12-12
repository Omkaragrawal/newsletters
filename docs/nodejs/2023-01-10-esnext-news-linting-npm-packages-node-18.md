---
title: "ES.next News: Linting npm packages; Node.js 18.13.0; ESLint 8.31.0; 2022 for pnpm"
source: "ES.next News"
date: 2023-01-10
topic: nodejs
tags: [esnext-news, javascript, nodejs-releases, npm, linting]
link: ""
gmail_thread: "1859c09285c8db8c"
---

## Summary

A short issue led by Publint, a linter that checks whether an npm package is published correctly. It also covers the Node.js 18.13.0 LTS release (File class, test-runner mocking), ESLint 8.31.0 and pnpm's review of its 2022.

## Key takeaways

- Run `npx publint` in a library project (or point it at a folder in node_modules) to catch packaging mistakes before publishing; there is also a web version at publint.dev.
- Node.js 18.13.0 LTS adds the `File` class (a Blob with `name` and `lastModified`) and mocking in the built-in test runner via `mock` or `t.mock`.
- Node 18.13.0 also lets single binaries pull in external dependencies written in JavaScript or WebAssembly, not only native code.
- ESLint 8.31.0 gives `no-underscore-dangle` two options, `allowInArrayDestructuring` and `allowInObjectDestructuring`; set them to false to check destructuring too.
- pnpm's 2022 highlights include a symlink-free hoisted node_modules, a side-effects cache, time-based resolution and listing dependency licenses.

## Links

- [Publint: linting npm packages](https://github.com/bluwy/publint) — The repo for a tool that lints how an npm library is packaged, usable online or from the command line. (summary from the issue)
- [Node.js 18.13.0 (LTS)](https://nodejs.org/en/blog/release/v18.13.0/) — Release notes for the LTS update adding the `File` class, mocking in the test runner and support for JS/Wasm external dependencies in binaries. (summary from the issue)
- [ESLint 8.31.0 released](https://eslint.org/blog/2022/12/eslint-v8.31.0-released/) — ESLint release post; the main change is two new destructuring options for `no-underscore-dangle`. (summary from the issue)
- [The year 2022 for pnpm](https://pnpm.io/blog/2022/12/30/yearly-update) — pnpm's yearly review with usage numbers and the year's main features, such as the side-effects cache and time-based resolution. (summary from the issue)

## Packages and tools

- [publint](https://github.com/bluwy/publint) — Linter that checks an npm package's publish setup (exports, files, fields). · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 18.13.0 LTS adds the File class and test-runner mocking. · area: runtime
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 8.31.0 adds destructuring options to no-underscore-dangle. · area: build-tooling
- [pnpm](https://pnpm.io/) — Package manager; 2022 brought a hoisted node_modules mode, side-effects cache and license listing. · area: build-tooling

## Worth learning next

- Add publint to the publish step of internal Node.js packages.
- Try the node:test mocking API as a lighter alternative to Jest mocks.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1859c09285c8db8c)
