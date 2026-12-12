---
title: "ES.next News: ESLint v8.0.0; Immutable.js 4.0.0; nvm 0.39.0; Retool; Microbundle 0.14.0; Rollup tutorial; sorting arrays"
source: "ES.next News"
date: 2021-10-12
topic: nodejs
tags: [esnext-news, javascript, eslint, bundlers, nvm, tooling-releases]
link: ""
gmail_thread: "17c74a4bb77446f8"
---

## Summary

A release-heavy issue: ESLint 8.0.0 with better ES2022 support, Immutable.js 4.0.0 with better type definitions, nvm 0.39.0 with npm 8 support, and Microbundle 0.14.0 with Module Workers. It closes with a getting-started guide to Rollup and a short tip on sorting arrays by nested properties.

## Key takeaways

- ESLint 8.0.0 improves support for ES2022 syntax, can automatically fix unused `eslint-disable` directives, and adds new rule options.
- Immutable.js 4.0.0 has better TypeScript and Flow types, makes every collection iterable and adds `.toJSON()`.
- nvm 0.39.0 supports npm 8 and improves Windows support (for example under WSL or Git Bash).
- Microbundle 0.14.0 can bundle Module Workers.
- Sorting by a nested property is a comparator that reads the nested value, for example `arr.sort((a, b) => a.user.age - b.user.age)`.

## Links

- [ESLint v8.0.0 released](https://eslint.org/blog/2021/10/eslint-v8.0.0-released) — The ESLint 8 release post: ES2022 support, auto-fixing unused disable directives and new rule options. (summary from the issue)
- [Immutable.js 4.0.0 release](https://github.com/immutable-js/immutable-js/releases/tag/v4.0.0) — Release notes for Immutable.js 4 with improved type definitions, iterable collections and `.toJSON()`. (summary from the issue)
- [nvm 0.39.0 release](https://github.com/nvm-sh/nvm/releases/tag/v0.39.0) — Release notes for the Node version manager, adding npm 8 support and better Windows support. (summary from the issue)
- [Microbundle 0.14.0 release](https://github.com/developit/microbundle/releases/tag/v0.14.0) — Release notes for the bundler for tiny modules, adding support for Module Workers. (summary from the issue)
- [The ultimate guide to getting started with the Rollup.js JavaScript bundler](https://blog.openreplay.com/the-ultimate-guide-to-getting-started-with-the-rollup-js-javascript-bundler) — Craig Buckler's tutorial on setting up and using Rollup. (summary from the issue)
- [Sorting JavaScript arrays by nested properties](https://elijahmanor.com/byte/js-array-sort-nest) — Elijah Manor's short tip on sorting arrays of objects by a nested property. (summary from the issue)

## Packages and tools

- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 8.0.0 adds ES2022 support and auto-fixing of unused disable directives. · area: build-tooling
- [immutable](https://github.com/immutable-js/immutable-js) — Immutable persistent collections; 4.0.0 improves types and makes collections iterable. · area: utilities
- [nvm](https://github.com/nvm-sh/nvm) — Node.js version manager; 0.39.0 supports npm 8 and improves Windows support. · area: cli-terminal
- [microbundle](https://github.com/developit/microbundle) — Zero-config bundler for small libraries; 0.14.0 supports Module Workers. · area: build-tooling
- [rollup](https://www.npmjs.com/package/rollup) — ES module bundler covered by a getting-started tutorial. · area: build-tooling

## Worth learning next

- Read the ESLint 8 migration guide before upgrading shared configs.
- Use `--report-unused-disable-directives` in CI to keep lint suppressions clean.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17c74a4bb77446f8)
