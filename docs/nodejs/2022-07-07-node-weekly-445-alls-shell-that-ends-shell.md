---
title: "Node Weekly #445: All's shell that ends shell."
source: "Node Weekly"
date: 2022-07-07
topic: nodejs
tags: [node-weekly, child-process, bun, memory-leaks, security-releases]
link: "https://nodeweekly.com/issues/445"
gmail_thread: "181d94af5b33b57c"
---

## Summary

The lead story is Dr. Axel Rauschmayer's long guide to running shell commands and other programs from Node with the built-in child_process module. The issue also introduces Bun, a new runtime built on JavaScriptCore with its own bundler, transpiler and npm client, plus a real-world memory leak investigation, July's light security release, and tools for CLI colours, broken-link checking and in-memory Postgres tests.

## Key takeaways

- child_process offers several ways to run other programs (spawn, exec, execFile and their sync variants); Axel's guide explains when to use each and how to handle output and errors.
- Bun runs on WebKit's JavaScriptCore instead of V8 and bundles a bundler, transpiler, task runner and npm client in one binary.
- The July 2022 Node security releases were milder than expected: only one moderate issue, affecting 32-bit Windows.
- Vercel stops supporting Node.js 12 from August 9, 2022, so move functions to a newer runtime.
- Memory leaks in production can be isolated by comparing heap snapshots over time; the Anvil case study walks through it.
- Module path aliases can replace long relative import paths, but need matching config in Node, TypeScript and bundlers.

## Links

### Top stories

- [Executing Shell Commands from Node.js](https://2ality.com/2022/07/nodejs-child-process.html) — Dr. Axel Rauschmayer's in-depth guide to running other programs from Node apps with the built-in child_process module. (summary from the issue)
- [Bun](https://bun.sh/) — Home page of the new JavaScript runtime built on JavaScriptCore rather than V8, shipping its own bundler, transpiler, task runner and npm client. (summary from the issue)
- [Bun performance claims](https://twitter.com/bwasti/status/1544690279650918400) — A post sharing benchmark numbers comparing Bun with other runtimes. (summary from the issue)
- [Bun video overview](https://www.youtube.com/watch?v=Rp5yvwX7orE) — A short video introducing what Bun is and how it works. (summary from the issue)
- [Ways to Estimate npm Package Market Share](https://blog.isquaredsoftware.com/2022/07/npm-package-market-share-estimates/) — Looks at techniques and data sources for judging how widely one npm package is used compared with its rivals. (summary from the issue)
- [Isolating and Fixing a Memory Leak in a Real Node App](https://www.useanvil.com/blog/engineering/isolating-memory-leak-in-node/) — A case study of a team tracking down and fixing a memory leak in a complex production application. (summary from the issue)

### Quick bytes

- [July 2022 Node.js security releases](https://nodejs.org/en/blog/vulnerability/july-2022-security-releases/) — The July security releases turned out lighter than expected, with only one moderate issue to fix on 32-bit Windows. (summary from the issue)
- [Node.js 12 is being deprecated on Vercel](https://vercel.com/changelog/node-js-12-is-being-deprecated) — Vercel's notice that it ends support for Node.js 12 from August 9. (summary from the issue)

### Articles

- [An Introduction to Module Path Aliases / Mappings](https://abhijithota.me/posts/node-import-aliases/) — Walks through how path aliases can tidy up messy relative import paths in Node projects. (summary from the issue)
- [Playing Pokemon Together with Node](https://www.youtube.com/watch?v=pAeZhWDG41o) — A fun JSConf US 2019 talk, re-uploaded by Confreaks, about playing Pokemon collectively with Node. (summary from the issue)

### Code and tools

- [yoctocolors 1.0](https://github.com/sindresorhus/yoctocolors) — A tiny, fast terminal colouring library pitched as a lighter alternative to Chalk. (summary from the issue)
- [string-strip-html](https://www.codsen.com/os/string-strip-html/) — A library that strips HTML tags from strings, with options to keep or remove tag contents and to handle widow words. (summary from the issue)
- [Linkinator 4.0](https://github.com/JustinBeckwith/linkinator) — A Node API and CLI that crawls a site and checks its links for breakage, runnable with npx. (summary from the issue)
- [pg-mem](https://github.com/oguimbal/pg-mem) — An experimental in-memory Postgres stand-in for tests. (summary from the issue)
- [pg-mem playground](https://oguimbal.github.io/pg-mem-playground/) — An online playground for trying pg-mem queries in the browser. (summary from the issue)
- [easy-template-x](https://github.com/alonrbar/easy-template-x) — Fills Word templates containing Mustache-style tags with data to generate .docx documents, mail-merge style. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; July 2022 security releases fix one moderate issue on 32-bit Windows. · area: runtime
- [Bun](https://bun.sh/) — New JavaScriptCore-based runtime with a bundler, transpiler, task runner and npm client built in. · area: runtime
- [Vercel](https://vercel.com/) — Hosting platform dropping Node.js 12 support from August 9, 2022. · area: devops-infra
- [yoctocolors](https://github.com/sindresorhus/yoctocolors) — Very small, fast terminal colouring package; 1.0 released. · area: cli-terminal
- [chalk](https://www.npmjs.com/package/chalk) — Popular terminal string styling library that yoctocolors is compared against. · area: cli-terminal
- [string-strip-html](https://www.codsen.com/os/string-strip-html/) — Strips HTML tags from strings with configurable handling of contents. · area: utilities
- [linkinator](https://github.com/JustinBeckwith/linkinator) — API and CLI that crawls sites to find broken links; 4.0 released. · area: testing
- [pg-mem](https://github.com/oguimbal/pg-mem) — Experimental in-memory Postgres emulation for tests. · area: testing
- [easy-template-x](https://github.com/alonrbar/easy-template-x) — Generates .docx documents from Word templates with Mustache-style tags. · area: utilities

## Worth learning next

- When to use spawn vs exec vs execFile in child_process, and how to avoid shell injection.
- Heap snapshot comparison in Chrome DevTools for finding memory leaks in Node services.

## Source

- Issue on the web: https://nodeweekly.com/issues/445
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/181d94af5b33b57c)
