---
title: "ES.next News: TC39 meeting in March; new Node.js features; Locale-aware sorting; built-in test runner for Node.js; supply chain security"
source: "ES.next News"
date: 2022-04-05
topic: nodejs
tags: [esnext-news, tc39, node-test-runner, nodejs, supply-chain-security]
link: ""
gmail_thread: "17ff9dd8d3d81549"
---

## Summary

The March 2022 TC39 meeting moved several proposals forward, including non-destructive array methods and decorators to stage 3. The issue also rounds up six months of new Node.js core features, explains locale-aware string sorting, previews Node's built-in test runner, and links a JS Party episode on Socket and JavaScript supply-chain security.

## Key takeaways

- TC39 stage changes in March 2022: type annotations and `Function.prototype.once` reached stage 1, decorator metadata stage 2.
- Stage 3: RegExp Unicode sequence properties, RegExp set operations on character classes, non-destructive array methods (`.toReversed()`, `.toSorted()`, `.toSpliced()`, `.with()`) and decorators without metadata.
- Node.js gained in the last six months: `structuredClone()`, several AbortSignal features, built-in `fetch()`, JSON imports and more promise-based APIs.
- Use `localeCompare()` or `Intl.Collator` to sort strings so accents, umlauts and capitalisation are handled correctly.
- Node's built-in test runner is imported from `node:test` and pairs with `assert/strict`, supporting both sync and async tests.
- Socket, from Feross and team, focuses on the security of the JavaScript supply chain (discussed in a 64-minute JS Party episode).

## Links

- [Updates from the 89th TC39 meeting](https://dev.to/hemanth/updates-from-the-89th-tc39-meeting-5bkf) — A roundup of proposal stage changes at the March 2022 TC39 meeting. (summary from the issue)
- [What's new in Node.js core? March 2022 edition](https://simonplend.com/whats-new-in-node-js-core-march-2022-edition/) — Simon Plenderleith lists features added to Node.js in the previous six months, from structuredClone() to built-in fetch. (summary from the issue)
- [Locale-aware sorting in JavaScript](https://elijahmanor.com/byte/js-locale-sort) — Elijah Manor shows how to sort arrays of strings with `localeCompare` and `Intl.Collator`. (summary from the issue)
- [A built-in test runner is coming to Node.js and why you should care](https://fusebit.io/blog/node-testing-comes-to-core/) — A Fusebit post on the new `node:test` module and what tests written for it look like. (summary from the issue)
- [JS Party #219: Making moves on supply chain security](https://changelog.com/jsparty/219) — A podcast episode with the Socket team about what Socket is and how it secures the JavaScript supply chain. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; recent additions include structuredClone(), fetch(), JSON imports and a built-in test runner (`node:test`). · area: runtime
- [Socket](https://socket.dev/) — Supply-chain security service for npm packages. · area: security

## Worth learning next

- Try `node:test` for a small service before reaching for Jest or Mocha.
- Use `Intl.Collator` for user-facing sorting in APIs that return names or titles.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17ff9dd8d3d81549)
