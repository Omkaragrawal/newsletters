---
title: "ES.next News: Programming text book in JS; optionally chained function calls; ES2020 features; V8 visualized; TC39: Danel Ehrenberg"
source: "ES.next News"
date: 2019-12-17
topic: nodejs
tags: [esnext-news, javascript, ecmascript, v8, tc39]
link: ""
gmail_thread: "16f143ef19f1ec0d"
---

## Summary

The main news is that the JavaScript adaptation of the classic textbook "Structure and Interpretation of Computer Programs" is now public. The issue also shows how optional chaining guards function calls, rounds up the features coming in ES2020, explains how the V8 engine works with visuals and interviews TC39 delegate Daniel Ehrenberg.

## Key takeaways

- SICP, originally written with Scheme, now has a JavaScript edition from the National University of Singapore that anyone can read.
- Optional chaining also works on calls: `obj.method?.()` skips the call instead of throwing "undefined is not a function" when the method is missing.
- ES2020 is the set of proposals that reached stage 4, including optional chaining and nullish coalescing.
- V8 parses source into an AST, runs it as bytecode in its interpreter and compiles hot code to optimised machine code, which is why stable object shapes help performance.

## Links

- [Structure and Interpretation of Computer Programs, JavaScript Adaptation going public](https://sicp.comp.nus.edu.sg/announcement.html) — Announcement that the JavaScript version of the classic programming textbook is publicly available. (summary from the issue)
- [Optional chaining helps avoid "undefined is not a function" exceptions](https://www.stefanjudis.com/today-i-learned/optional-chaining-helps-to-avoid-undefined-is-not-a-function-exceptions/) — Stefan Judis shows how optional call syntax prevents errors when a function may not exist. (summary from the issue)
- [What's coming to JavaScript in 2020?](https://medium.com/javascript-in-plain-english/whats-coming-to-javascript-in-2020-c2a02cf52d01) — An overview of every proposal that reached stage 4 and will be in ES2020. (summary from the issue)
- [JavaScript visualized: the JavaScript engine](https://dev.to/lydiahallie/javascript-visualized-the-javascript-engine-4cdf) — Lydia Hallie explains with animations how V8 parses, interprets and optimises JavaScript. (summary from the issue)
- [The people behind JavaScript: Daniel Ehrenberg](https://javascript.christmas/2019/11) — Interview with a TC39 delegate who is a partner at the free-software consultancy Igalia. (summary from the issue)

## Packages and tools

- [V8](https://v8.dev/) — Google's JavaScript engine used by Chrome and Node.js, explained step by step in the visual guide. · area: runtime

## Worth learning next

- Learn how V8's hidden classes and inline caches work, and how they affect hot paths in Node.js services.
- Work through a few SICP chapters in the JavaScript edition to sharpen fundamentals.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/16f143ef19f1ec0d)
