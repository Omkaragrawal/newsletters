---
title: "ES.next News: TC39 meeting November; ESLint v8.29.0; typing import statements; error handling; making libraries faster"
source: "ES.next News"
date: 2022-12-06
topic: nodejs
tags: [esnext-news, tc39, eslint, error-handling, performance]
link: ""
gmail_thread: "184e7ca9b8fdc9dd"
---

## Summary

The issue opens with the November 2022 TC39 meeting, where Set methods, Explicit Resource Management, Iterator Helpers and Well-Formed Unicode Strings reached Stage 3. It also covers ESLint 8.29.0, tips for typing import statements faster, the modern-errors library for consistent error handling, and a post on speeding up popular JavaScript libraries.

## Key takeaways

- Stage 4: Intl Enumeration API. Stage 3: Set methods, Explicit Resource Management (`using`), Iterator Helpers and Well-Formed Unicode Strings.
- Stage 2: `eraDisplay` for `Intl.DateTimeFormat` and async Explicit Resource Management; Stage 1: Mass Proxy Revocation, Intl era/monthCode and `Intl.MessageFormat`.
- ESLint 8.29.0 adds `allowParensAfterCommentPattern` to `no-extra-parens`, and `prefer-named-capture-group` now offers suggestions.
- modern-errors helps create error classes, set error properties, wrap or aggregate errors, separate known from unknown errors and normalise invalid errors.
- Many popular libraries get faster just by avoiding unneeded type conversions and not creating functions inside functions.

## Links

- [Updates from the 93rd TC39 meeting](https://dev.to/hemanth/updates-from-the-93rd-tc39-meeting-2n8f) — Hemanth's roundup of stage changes from the November 2022 TC39 meeting. (summary from the issue)
- [ESLint v8.29.0 released](https://eslint.org/blog/2022/12/eslint-v8.29.0-released/) — Release post with the new `allowParensAfterCommentPattern` option and suggestions for `prefer-named-capture-group`. (summary from the issue)
- [Tips for typing import statements in JavaScript](https://2ality.com/2017/08/typing-import-statements.html) — Axel Rauschmayer's tips for writing imports faster, including a VS Code snippet. (summary from the issue)
- [modern-errors](https://github.com/ehmicky/modern-errors) — Repo for a library that handles errors in a simple, stable and consistent way, with error classes, wrapping and normalisation. (summary from the issue)
- [Speeding up the JavaScript ecosystem – one library at a time](https://marvinh.dev/blog/speeding-up-javascript-ecosystem/) — Marvin Hagemeister profiles popular libraries and shows speedups from avoiding type conversions and inner function creation. (summary from the issue)

## Packages and tools

- [eslint](https://github.com/eslint/eslint) — JavaScript linter; 8.29.0 adds allowParensAfterCommentPattern and suggestions for prefer-named-capture-group. · area: build-tooling
- [modern-errors](https://github.com/ehmicky/modern-errors) — Library for error classes, wrapping, aggregating and normalising errors. · area: utilities

## Worth learning next

- Explicit Resource Management (`using` and `Symbol.dispose`) for cleaning up DB connections and file handles in Node.
- Design an error-class hierarchy for a Node API that separates known from unknown errors.
- Profile hot paths in a Node service for hidden type conversions and closures.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/184e7ca9b8fdc9dd)
