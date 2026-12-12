---
title: "ES.next News: V8 release v9.7; TC39 meeting in October; interview TC39er Nicolò Ribaudo"
source: "ES.next News"
date: 2021-11-09
topic: nodejs
tags: [esnext-news, javascript, v8, tc39, ecmascript-proposals]
link: ""
gmail_thread: "17d050da2155963a"
---

## Summary

A short, language-focused issue. V8 9.7 ships `array.findLast()` and `array.findLastIndex()`, Hemanth summarises the October 2021 TC39 meeting, and the TC39er podcast interviews Babel maintainer Nicolò Ribaudo.

## Key takeaways

- V8 9.7 adds `findLast()` and `findLastIndex()`, which search an array from the end instead of the start.
- Use them instead of `[...arr].reverse().find(...)`, which copies the array and changes index meaning.
- `findLastIndex()` returns -1 when nothing matches, the same as `findIndex()`.
- The 86th TC39 meeting (October 2021) moved several proposals between stages; the dev.to recap lists them.

## Links

- [V8 release v9.7](https://v8.dev/blog/v8-release-97) — The V8 9.7 release post, whose main JavaScript feature is `findLast()` and `findLastIndex()` on arrays. (summary from the issue)
- [Updates from the 86th meeting of TC39](https://dev.to/hemanth/updates-from-the-86th-meeting-of-tc39-4k4m) — Hemanth's summary of proposal progress at the October 2021 TC39 meeting. (summary from the issue)
- [TC39er podcast: episode 17 with Nicolò Ribaudo](https://tc39er.us/posts/episode-17-nicol%C3%B2-ribaudo/) — A 22-minute interview with TC39 delegate and Babel maintainer Nicolò Ribaudo. (summary from the issue)

## Packages and tools

- [V8](https://v8.dev/) — JavaScript engine; 9.7 adds array findLast() and findLastIndex(). · area: runtime

## Worth learning next

- Track which V8 version each Node.js release ships to know when new array methods are safe on the server.
- Learn how a TC39 proposal moves from stage 0 to stage 4.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17d050da2155963a)
