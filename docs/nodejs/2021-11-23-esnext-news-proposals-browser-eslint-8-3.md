---
title: "ES.next News: Browser for ES proposals; ESLint 8.3.0; interview TC39er Jack Works"
source: "ES.next News"
date: 2021-11-23
topic: nodejs
tags: [esnext-news, javascript, ecmascript-proposals, eslint, tc39]
link: ""
gmail_thread: "17d4d26b1710c74b"
---

## Summary

Three items: Proposals.es, a site for browsing ECMAScript proposals, ESLint 8.3.0 with support for class static blocks from ES2022, and a TC39er podcast interview with Jack Works.

## Key takeaways

- Proposals.es lists ECMAScript proposals in one place, which makes it easier to see what is coming to the language and at which stage.
- ESLint 8.3.0 can parse and lint class static blocks (`static { ... }` inside a class body), part of ES2022.
- Class static blocks run once when the class is defined and are handy for complex static initialisation that needs try/catch or access to private fields.
- The TC39er episode with Jack Works is 26 minutes long.

## Links

- [Proposals.es](https://www.proposals.es/) — A browser for ECMAScript proposals that collects them on one site. (summary from the issue)
- [ESLint v8.3.0 released](https://eslint.org/blog/2021/11/eslint-v8.3.0-released) — ESLint release post adding support for ES2022 class static blocks and other changes. (summary from the issue)
- [TC39er podcast: episode 18 with Jack Works](https://tc39er.us/posts/episode-18-jack-works/) — A 26-minute interview with TC39 delegate Jack Works. (summary from the issue)

## Packages and tools

- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 8.3.0 supports class static blocks. · area: build-tooling
- [Proposals.es](https://www.proposals.es/) — Website for browsing ECMAScript proposals. · area: utilities

## Worth learning next

- Read through the stage 3 proposals to see what is next for JavaScript and Node.js.
- Use class static blocks for one-time setup in classes instead of code after the class definition.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17d4d26b1710c74b)
