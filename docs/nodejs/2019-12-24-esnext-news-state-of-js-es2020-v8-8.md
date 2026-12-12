---
title: "ES.next News: State of JS survey; ES2020; V8 v8.0; RegExp match indices; file systems via JS; TC39: Yulia Startsev"
source: "ES.next News"
date: 2019-12-24
topic: nodejs
tags: [esnext-news, javascript, state-of-js, v8, tc39]
link: ""
gmail_thread: "16f384b53d75d38e"
---

## Summary

The last issue of 2019 brings the State of JavaScript 2019 survey results and a feature watch on ECMAScript 2020. It also covers V8 8.0 with optional chaining and nullish coalescing, the RegExp match indices proposal, fuse-native for writing file systems in Node.js, and an interview with TC39 co-chair Yulia Startsev.

## Key takeaways

- The State of JavaScript 2019 survey results are out, showing which languages, frameworks and tools developers use and like.
- ECMAScript 2020 is settled; a feature watch summarises what is in it, such as optional chaining and nullish coalescing.
- V8 8.0 ships optional chaining (`?.`) and nullish coalescing (`??`), so they arrive in Chrome and later in Node.js.
- The RegExp match indices proposal adds start and end positions for each capture group, not only the matched text.
- fuse-native gives Node.js bindings to FUSE, so you can implement a user-space file system in JavaScript.
- The newsletter passed 11,000 subscribers and returns on 14 January 2020.

## Links

- [The state of JavaScript 2019](https://2019.stateofjs.com/) — Results site for the yearly developer survey on JavaScript usage, frameworks and tools. (summary from the issue)
- [Feature watch: ECMAScript 2020](https://2ality.com/2019/12/ecmascript-2020.html) — Axel Rauschmayer lists the features that make up ES2020. (summary from the issue)
- [V8 release v8.0](https://v8.dev/blog/v8-release-80) — V8 release post for 8.0, adding optional chaining, nullish coalescing and other changes. (summary from the issue)
- [RegExp match indices](https://v8.dev/features/regexp-match-indices) — V8 feature explainer for getting start and end index pairs for regex capture groups. (summary from the issue)
- [fuse-native](https://github.com/fuse-friends/fuse-native) — Repository for Node.js bindings to FUSE, used to build your own file system in JavaScript. (summary from the issue)
- [The people behind JavaScript: Yulia Startsev](https://javascript.christmas/2019/19) — Interview with a SpiderMonkey developer and TC39 co-chair about how the committee's plenary meetings and chair group work. (summary from the issue)

## Packages and tools

- [V8](https://v8.dev/) — JavaScript engine; 8.0 adds optional chaining and nullish coalescing. · area: runtime
- [fuse-native](https://github.com/fuse-friends/fuse-native) — Node.js bindings for FUSE to implement user-space file systems. · area: utilities

## Worth learning next

- Use regex match indices for precise error positions when parsing input in backend code.
- Explore native addons like fuse-native to understand how Node.js bindings to C libraries are built.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/16f384b53d75d38e)
