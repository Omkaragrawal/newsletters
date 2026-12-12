---
title: "ES.next News: New compiler in V8; TC39 meeting; CSS Weekly; Array method cheat sheet; interview TC39er Daniel Ehrenberg"
source: "ES.next News"
date: 2021-06-01
topic: nodejs
tags: [esnext-news, javascript, v8, compilers, tc39, arrays]
link: ""
gmail_thread: "179c7b6d9cd4af70"
---

## Summary

V8 introduces Sparkplug, a new non-optimizing compiler that sits between its interpreter and its optimizing compiler. The issue also links Hemanth's recap of the May 2021 TC39 meeting, Axel Rauschmayer's cheat sheet of Array methods and a 40-minute TC39er interview with Daniel Ehrenberg; the CSS Weekly item is a partner promotion.

## Key takeaways

- Sparkplug compiles V8 bytecode straight to machine code without optimising, so it is very fast to run and speeds up code that is warm but not yet hot enough for TurboFan.
- V8 now has a tier between its Ignition interpreter and its TurboFan optimizing compiler, which improves real-world page and app performance.
- Axel Rauschmayer's gist groups Array methods by what they do and whether they mutate the array, a handy reference for picking the right one.
- The May 2021 TC39 meeting moved several proposals forward; Hemanth's recap lists them.

## Links

- [Sparkplug: non-optimizing JavaScript compiler](https://v8.dev/blog/sparkplug) — V8 blog post introducing its new baseline compiler. (summary from the issue)
- [Updates from May 2021 meeting of TC39](https://dev.to/hemanth/updates-from-83rd-meeting-of-tc39-1d67) — Hemanth's summary of the 83rd TC39 meeting. (summary from the issue)
- [A cheat sheet for Array methods](https://gist.github.com/rauschma/6cdeb4af7586aa03baed2f925e0a084b) — Axel Rauschmayer's gist summarising JavaScript Array methods. (summary from the issue)
- [TC39er Podcast: interview with Daniel Ehrenberg](https://tc39er.us/posts/episode-12-daniel-ehrenberg/) — A 40-minute interview with TC39 delegate Daniel Ehrenberg. (summary from the issue)

## Packages and tools

- [V8](https://v8.dev/) — JavaScript engine; adds the Sparkplug non-optimizing compiler. · area: runtime

## Worth learning next

- V8's compilation tiers (Ignition, Sparkplug, TurboFan) and how they affect Node.js warm-up.
- Non-mutating array methods (`toSorted`, `toReversed`, `with`) added later in ES2023.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/179c7b6d9cd4af70)
