---
title: "ES.next News: TC39 meeting; a callback pitfall; undefined vs. null"
source: "ES.next News"
date: 2021-02-02
topic: nodejs
tags: [esnext-news, javascript, tc39, callbacks, language-fundamentals]
link: ""
gmail_thread: "1776326af57ad5c9"
---

## Summary

A three-item issue: Hemanth's recap of the 80th TC39 meeting, Jake Archibald's warning against passing functions as callbacks when they weren't written for it, and Axel Rauschmayer revisiting the differences between `undefined` and `null`.

## Key takeaways

- Each TC39 meeting moves proposals between stages; community recaps like Hemanth's summarise what advanced.
- Passing an existing function straight to a callback API (like `arr.map(fn)`) is risky: the caller may pass extra arguments, and a later version of either side can change behaviour.
- The classic example is `['1', '2', '3'].map(parseInt)`, which yields `[1, NaN, NaN]` because `map` passes the index as `parseInt`'s radix; wrap it in an arrow function instead.
- `undefined` and `null` both mean "no value" but are used differently by the language; parameter defaults and destructuring defaults only trigger for `undefined`.

## Links

- [Updates from 80th TC39 meeting](https://dev.to/hemanth/updates-from-80th-tc39-meeting-2nho) — Hemanth's summary of which proposals moved forward at the 80th TC39 meeting. (summary from the issue)
- [Don't use functions as callbacks unless they're designed for it](https://jakearchibald.com/2021/function-callback-risks/) — Jake Archibald explains why handing an arbitrary function to a callback API can break in surprising ways. (summary from the issue)
- [undefined vs. null revisited](https://2ality.com/2021/01/undefined-null-revisited.html) — Axel Rauschmayer on how `undefined` and `null` differ and when each shows up. (summary from the issue)

## Worth learning next

- Nullish coalescing (`??`) and optional chaining (`?.`) and how they treat `null` and `undefined`.
- The TC39 stage process and where to follow meeting notes.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1776326af57ad5c9)
