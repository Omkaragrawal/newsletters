---
title: "ES.next News: Deno Company; debugging Node.js; human-readable JS"
source: "ES.next News"
date: 2021-03-30
topic: nodejs
tags: [esnext-news, javascript, deno, debugging, readability]
link: ""
gmail_thread: "178834629f99d7fe"
---

## Summary

Deno's creators announced the Deno Company to build a business around the runtime. The issue also links a guide to debugging the libraries inside a Node.js project and Laurie Barth's A List Apart piece on writing JavaScript people can read.

## Key takeaways

- The Deno Company was founded to work on Deno full time while keeping the runtime open source; it raised seed funding of about $4.9 million.
- When a bug is inside a dependency, you can debug the library directly in node_modules by setting breakpoints, adding logs or linking a local copy.
- Readable JavaScript is a trade-off between terse modern syntax and code that teammates can follow; the article compares two experts' styles.

## Links

- [Announcing the Deno Company](https://deno.com/blog/the-deno-company) — Deno's blog post announcing a company to develop and support the runtime. (summary from the issue)
- [Debugging Libraries: Node.js Edition](https://maximomussini.com/posts/debugging-javascript-libraries/) — Máximo Mussini on techniques for debugging third-party libraries in a Node.js app. (summary from the issue)
- [Human-readable JavaScript: a tale of two experts](https://alistapart.com/article/human-readable-javascript/) — Laurie Barth on writing JavaScript that stays readable for other people. (summary from the issue)

## Packages and tools

- [Deno](https://deno.land/) — JavaScript/TypeScript runtime; now backed by the newly founded Deno Company. · area: runtime

## Worth learning next

- Node's built-in inspector (`node --inspect-brk`) with Chrome DevTools or VS Code.
- `npm link` and patch-package for testing fixes to dependencies.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/178834629f99d7fe)
