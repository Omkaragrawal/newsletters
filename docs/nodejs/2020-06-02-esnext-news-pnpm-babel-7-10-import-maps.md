---
title: "ES.next News: Package manager pnpm; Babel 7.10.0; import maps; Promise combinators; date strings"
source: "ES.next News"
date: 2020-06-02
topic: nodejs
tags: [esnext-news, pnpm, babel, import-maps, promises, dates-and-time]
link: ""
gmail_thread: "172752c0a965caa8"
---

## Summary

The disk-space-efficient package manager pnpm reached v5.0.2, and Babel 7.10.0 added class fields to preset-env, `#private in` checks and better React tree-shaking. The issue also links the WICG import maps proposal, an article on Promise combinators, and a guide to turning date strings into human-readable formats.

## Key takeaways

- pnpm saves disk space by keeping one copy of each package version in a shared store and linking it into projects; v5.0.2 is the latest release.
- Babel 7.10.0 includes class fields in preset-env, supports `#private in obj` brand checks and improves tree-shaking for React code.
- Import maps let a page control how bare import specifiers like `"lodash"` resolve to URLs, without a bundler.
- JavaScript's Promise combinators (`Promise.all`, `allSettled`, `race`, and the proposed `any`) each handle groups of promises differently, especially on failure.
- Date strings can be formatted for people with built-in APIs such as `toLocaleDateString` and Intl.

## Links

- [pnpm v5.0.2 release](https://github.com/pnpm/pnpm/releases/tag/v5.0.2) — Release notes for the disk-space-efficient package manager. (summary from the issue)
- [Babel 7.10.0](https://babeljs.io/blog/2020/05/25/7.10.0) — Babel release post covering class fields in preset-env, `#private in` checks and better React tree-shaking. (summary from the issue)
- [Import maps](https://github.com/WICG/import-maps) — The WICG proposal for controlling how JavaScript imports resolve. (summary from the issue)
- [JavaScript: Promise combinators](https://blog.tildeloop.com/posts/javascript-promise-combinators) — An article explaining the different Promise combinator methods. (summary from the issue)
- [How to convert a date string into a human-readable format](https://css-tricks.com/how-to-convert-a-date-string-into-a-human-readable-format/) — A CSS-Tricks guide by Sarah Drasner to formatting date strings for display. (summary from the issue)

## Packages and tools

- [pnpm](https://github.com/pnpm/pnpm) — Disk-space-efficient package manager; v5.0.2 released. · area: build-tooling
- [Babel](https://babeljs.io/) — JavaScript compiler; 7.10.0 adds class fields to preset-env, `#private in` and better React tree-shaking. · area: build-tooling

## Worth learning next

- When to use `Promise.allSettled` instead of `Promise.all` for batch jobs that should not fail fast.
- pnpm's content-addressable store and strict node_modules layout.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/172752c0a965caa8)
