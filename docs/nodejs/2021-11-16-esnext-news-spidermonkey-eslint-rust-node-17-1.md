---
title: "ES.next News: SpiderMonkey news; ESLint’s inception; Rust for JS infrastructure; Node v17.1.0; Deno 1.16"
source: "ES.next News"
date: 2021-11-16
topic: nodejs
tags: [esnext-news, javascript, nodejs-releases, deno, rust-tooling, import-assertions]
link: ""
gmail_thread: "17d291a3bc932f7f"
---

## Summary

This issue mixes engine news, history and opinion: the SpiderMonkey newsletter for Firefox 94-95, Nicholas Zakas on how ESLint began, and Lee Robinson's argument that Rust is the future of JavaScript infrastructure. On the runtime side it covers Node.js 17.1.0 with JSON import assertions and Deno 1.16.

## Key takeaways

- Node.js 17.1.0 supports JSON import assertions, so `import config from './config.json' assert { type: 'json' }` works in ES modules.
- Deno 1.16 lets `fetch()` read `file:` URLs, adds JSX transforms, a signal listener API and prints `error.cause` in the console.
- Deno 1.16 also introduces a build tool for turning Deno modules into npm packages.
- Lee Robinson argues that JavaScript build tooling is moving to tools written in Rust, mainly for speed; Rome announced such a rewrite earlier in the autumn.
- The ESLint post is a first-hand history of the linter from its creator, Nicholas Zakas.

## Links

- [SpiderMonkey newsletter (Firefox 94-95)](https://spidermonkey.dev/blog/2021/11/08/newsletter-firefox-94-95.html) — News from Firefox's JavaScript engine team covering the Firefox 94 and 95 cycles. (summary from the issue)
- [The inception of ESLint](https://eslint.org/blog/2021/11/the-inception-of-eslint) — Nicholas Zakas tells how and why he started ESLint. (summary from the issue)
- [Rust is the future of JavaScript infrastructure](https://leerob.io/blog/rust) — An opinion piece by Lee Robinson on JavaScript tooling moving to Rust. (summary from the issue)
- [Node v17.1.0](https://nodejs.org/en/blog/release/v17.1.0/) — Release notes for Node 17.1.0, headlined by JSON import assertions. (summary from the issue)
- [Deno 1.16](https://deno.com/blog/v1.16) — Release post for Deno 1.16: `fetch()` for file URLs, JSX transforms, a signal listener API, `error.cause` in the console and a Deno-to-npm build tool. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 17.1.0 adds JSON import assertions. · area: runtime
- [Deno](https://deno.com/) — JavaScript/TypeScript runtime; 1.16 adds fetch for file URLs, JSX transforms and a signal listener API. · area: runtime
- [SpiderMonkey](https://spidermonkey.dev/) — Firefox's JavaScript engine. · area: runtime
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter, subject of a post on its origins. · area: build-tooling

## Worth learning next

- Try JSON imports with import assertions (later renamed import attributes, `with { type: 'json' }`) in Node ES modules.
- Look at Rust-based tools like SWC as faster alternatives in a Node build pipeline.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17d291a3bc932f7f)
