---
title: "ES.next News: Publishing Deno modules to npm"
source: "ES.next News"
date: 2022-03-01
topic: nodejs
tags: [esnext-news, deno, npm, publishing, dnt]
link: ""
gmail_thread: "17f45d5e8220365d"
---

## Summary

A very short issue with a single article: the Deno team explains how to publish Deno modules to npm using its dnt (Deno to Node Transform) tool, with the oak web framework as the worked example. The editors also announce they are donating the week's ad revenue, plus a matching sum, to the UN refugee agency in support of refugees from Ukraine.

## Key takeaways

- dnt converts a Deno module into an npm package, producing ESM and CommonJS output plus type declarations.
- It shims Deno-specific globals so the converted code can run on Node.js.
- The oak middleware framework was used as a real-world example of a Deno-first library published to npm.
- Writing code in Deno no longer means giving up npm users, since one source can serve both ecosystems.

## Links

- [How to publish Deno modules to npm](https://deno.com/blog/dnt-oak) — The Deno blog walks through using dnt to build and publish a Deno module, oak, as an npm package for Node.js users. (summary from the issue)

## Packages and tools

- [Deno](https://deno.com/) — JavaScript/TypeScript runtime whose modules can be shipped to npm with the dnt (Deno to Node Transform) tool, shown with the oak framework. · area: runtime

## Worth learning next

- Try building a small library once and publishing it for both Deno and Node.js with dnt.
- Learn how dual ESM/CommonJS packages are structured with package.json `exports`.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17f45d5e8220365d)
