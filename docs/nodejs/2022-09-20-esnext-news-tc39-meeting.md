---
title: "ES.next News: TC39 meeting"
source: "ES.next News"
date: 2022-09-20
topic: nodejs
tags: [esnext-news, javascript, tc39, ecmascript-proposals]
link: ""
gmail_thread: "1835b09df1f11447"
---

## Summary

A one-item issue pointing to a roundup of the September 2022 (92nd) TC39 meeting. Three ECMAScript proposals moved stages: `Array.fromAsync()` to Stage 3, Well-Formed Unicode Strings to Stage 2 and Extractors to Stage 1.

## Key takeaways

- `Array.fromAsync()` reached Stage 3: it builds an array from an async iterable, like `Array.from()` for async sources.
- Well-Formed Unicode Strings reached Stage 2; it targets checking and fixing strings with lone surrogates.
- Extractors (extractor objects) reached Stage 1, an early idea for custom destructuring logic.
- Stage 3 means a proposal is ready for engines to implement, so `Array.fromAsync()` is the one to watch in Node and browsers.

## Links

- [Updates from the 92nd TC39 meeting](https://dev.to/hemanth/updates-from-the-92nd-tc39-meeting-5fi6) — Hemanth's summary of the September 2022 TC39 meeting and the proposals whose stages changed. (summary from the issue)

## Worth learning next

- Read the `Array.fromAsync()` proposal and compare it with collecting an async iterator via `for await`.
- Learn what each TC39 stage means for when a feature lands in V8 and Node.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1835b09df1f11447)
