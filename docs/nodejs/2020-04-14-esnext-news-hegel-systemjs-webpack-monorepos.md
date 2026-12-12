---
title: "ES.next News: Static type checker Hegel; SystemJS 6.3.0; webpack and monorepos; book “Crafting Interpreters”; TC39 Panel"
source: "ES.next News"
date: 2020-04-14
topic: nodejs
tags: [esnext-news, type-checking, import-maps, monorepo, webpack, tc39]
link: ""
gmail_thread: "17178dc77b13bd5c"
---

## Summary

Hegel, a static type checker for JavaScript that its authors compare against TypeScript, leads the issue. It also covers SystemJS 6.3.0 with full import map support, Etsy's approach to using webpack in a monorepo, the finished book "Crafting Interpreters", and a TC39 panel from JSConf Hawaii 2020.

## Key takeaways

- Hegel is an advanced static type checker for JavaScript; its docs list benefits and drawbacks compared with TypeScript.
- SystemJS 6.3.0 fully supports import maps, letting browsers map bare module specifiers to URLs.
- Etsy describes developing in a monorepo while keeping webpack as the build tool.
- Bob Nystrom finished "Crafting Interpreters" and wrote about how the book was made.
- A 47-minute TC39 panel at JSConf Hawaii answered questions on how JavaScript evolves.

## Links

- [Hegel: static type checker for JavaScript](https://github.com/JSMonk/hegel) — The repo for Hegel, an advanced static type checker for JavaScript. (summary from the issue)
- [Hegel vs. TypeScript](https://jsmonk.github.io/hegel/docs#benefits-and-disadvantages-over-typescript) — Hegel's documentation section comparing it with TypeScript. (summary from the issue)
- [SystemJS 6.3.0 release](https://github.com/systemjs/systemjs/releases/tag/6.3.0) — The module loader's release adding full import map support. (summary from the issue)
- [Developing in a monorepo while still using webpack](https://codeascraft.com/2020/04/06/developing-in-a-monorepo-while-still-using-webpack/) — Etsy's engineering blog on keeping webpack workable in a monorepo. (summary from the issue)
- [Crafting “Crafting Interpreters”](http://journal.stuffwithstuff.com/2020/04/05/crafting-crafting-interpreters/) — Bob Nystrom on finishing and producing his book about building interpreters. (summary from the issue)
- [TC39 panel at JSConf Hawaii 2020](https://www.youtube.com/watch?v=7UmhSRWQq9M) — A 47-minute panel with TC39 members, moderated by Cassidy Williams. (summary from the issue)

## Packages and tools

- [hegel](https://github.com/JSMonk/hegel) — Advanced static type checker for JavaScript. · area: build-tooling
- [systemjs](https://github.com/systemjs/systemjs) — Module loader; 6.3.0 adds full import map support. · area: frontend-ui
- [webpack](https://www.npmjs.com/package/webpack) — Bundler used by Etsy within a monorepo. · area: build-tooling

## Worth learning next

- Import maps and how they replace bundler aliasing in the browser.
- Building a small tree-walking interpreter, following Crafting Interpreters.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17178dc77b13bd5c)
