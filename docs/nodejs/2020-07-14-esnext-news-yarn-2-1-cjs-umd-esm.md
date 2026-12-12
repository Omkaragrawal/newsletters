---
title: "ES.next News: Yarn 2.1; from CJS to UMD + ESM"
source: "ES.next News"
date: 2020-07-14
topic: nodejs
tags: [esnext-news, javascript, yarn, es-modules, commonjs]
link: ""
gmail_thread: "1734d77652104ef5"
---

## Summary

A two-item issue before the newsletter's summer break (back on September 1). It covers the Yarn 2.1 release and Moduloze, a tool that converts CommonJS modules into UMD and ES module formats.

## Key takeaways

- Yarn 2.1 adds git workspaces, focused installs, a loose mode and a live online playground.
- Focused installs let you install only what one workspace in a monorepo needs.
- Moduloze converts CommonJS modules to UMD and ESM, useful for library authors shipping several module formats from one source.
- The newsletter paused for several weeks and resumed on September 1, 2020.

## Links

- [Yarn 2.1: git workspaces, focused installs, loose mode, live playground, and more](https://dev.to/arcanis/yarn-2-1-git-workspaces-focused-installs-loose-mode-live-playground-4kfc) — The Yarn maintainer's release post for 2.1 describing git workspaces, focused installs, loose mode and the playground. (summary from the issue)
- [Moduloze: Convert CommonJS modules to UMD and ESM formats](https://github.com/getify/moduloze/) — Kyle Simpson's tool that rewrites CommonJS code into UMD and ES module versions. (summary from the issue)

## Packages and tools

- [yarn](https://www.npmjs.com/package/yarn) — Package manager; 2.1 adds git workspaces, focused installs, loose mode and a playground. · area: build-tooling
- [moduloze](https://github.com/getify/moduloze/) — Converts CommonJS modules to UMD and ESM formats. · area: build-tooling

## Worth learning next

- Try `yarn workspaces focus` to speed up installs in a monorepo.
- Plan how a library can ship both CommonJS and ESM builds without the dual-package hazard.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1734d77652104ef5)
