---
title: "ES.next News: Logical assignment operators; Yarn 2.2; ESLint roadmap; Temporal API"
source: "ES.next News"
date: 2020-09-01
topic: nodejs
tags: [esnext-news, javascript, tc39-proposals, yarn, eslint, temporal]
link: ""
gmail_thread: "17449d83db5710ed"
---

## Summary

The first issue after the summer break explains JavaScript's new logical assignment operators and introduces the Temporal date-time proposal, then at stage 2. It also covers the Yarn 2.2 release and ESLint publishing a public roadmap.

## Key takeaways

- Logical assignment operators `x ||= y`, `x &&= y` and `x ??= y` combine a logical operator with assignment and only assign when needed.
- `??=` assigns only when the left side is `null` or `undefined`, which is handy for defaults that must keep `0` or `''`.
- Temporal is a proposed replacement for `Date` (stage 2 at the time) with clearer types for dates, times and time zones.
- Yarn 2.2 focuses on deduplication and on being faster and lighter.
- ESLint now publishes a public roadmap of planned work.

## Links

- [Logical assignment operators in JavaScript](https://dev.to/hemanth/logical-assignment-operators-in-javascript-inh) — Explains how `||=`, `&&=` and `??=` work and how they differ from plain assignment. (summary from the issue)
- [Yarn 2.2: deduping, faster, lighter](https://dev.to/arcanis/yarn-2-2-dedupe-faster-lighter-ha5) — Release post for Yarn 2.2 covering a dedupe command and performance and size improvements. (summary from the issue)
- [Announcing ESLint's public roadmap](https://eslint.org/blog/2020/08/eslint-public-roadmap) — The ESLint team announces a public roadmap showing what it plans to work on. (summary from the issue)
- [Temporal – date & time in JavaScript today!](https://dev.to/romulocintra/temporal-date-time-in-javascript-today-23cb) — Introduces the upcoming Temporal date-time API, at stage 2 at the time, and how to try it. (summary from the issue)

## Packages and tools

- [yarn](https://www.npmjs.com/package/yarn) — Package manager; 2.2 adds deduping and is faster and lighter. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; now has a public roadmap. · area: build-tooling

## Worth learning next

- Replace verbose default-value patterns with `??=` where `0` and empty strings are valid values.
- Follow the Temporal proposal and its polyfill as a future alternative to Moment.js and `Date`.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17449d83db5710ed)
