---
title: "ES.next News: Prettier 2.0; Babel 7.9.0; run module in worker; JS regular expression implementation; JS parser; ESNEXT online conference"
source: "ES.next News"
date: 2020-03-24
topic: nodejs
tags: [esnext-news, prettier, babel, web-workers, regex, parsers]
link: ""
gmail_thread: "1710cedce225dc2c"
---

## Summary

Prettier 2.0 arrived with better defaults and TypeScript 3.8 support, and Babel 7.9.0 shrank preset-env output and added a new JSX transform. The issue also covers importFromWorker, a JavaScript implementation of ECMAScript regular expressions, a look back at the Tenko parser, and the ESNEXT online conference whose ticket income went to the WHO's COVID-19 response.

## Key takeaways

- Prettier 2.0 changes defaults, improves the CLI and formatting heuristics, and supports TypeScript 3.8; expect diffs when upgrading.
- Babel 7.9.0 produces smaller preset-env output, supports TypeScript 3.8 and adds a new JSX transform.
- importFromWorker works like `import()` but runs the loaded module inside a Web Worker.
- rerejs implements ECMAScript regular expressions in JavaScript itself.
- The ESNEXT online conference ran May 18–22, 2020, donating all ticket proceeds to the WHO.

## Links

- [Prettier 2.0](https://prettier.io/blog/2020/03/21/2.0.0.html) — Release post covering better defaults, a better CLI, improved heuristics and TypeScript 3.8 support. (summary from the issue)
- [Babel 7.9.0](https://babeljs.io/blog/2020/03/16/7.9.0) — Release post with smaller preset-env output, TypeScript 3.8 support and a new JSX transform. (summary from the issue)
- [importFromWorker](https://github.com/GoogleChromeLabs/import-from-worker) — A Google Chrome Labs helper that loads a module like `import()` but executes it in a worker. (summary from the issue)
- [rerejs: ECMAScript regular expressions in JavaScript](https://github.com/MakeNowJust/rerejs) — A JavaScript implementation of the ECMAScript regex engine. (summary from the issue)
- [Retroperspective of the JavaScript parser Tenko](https://pvdz.ee/weblog/432) — The author of the Tenko parser looks back on building it. (summary from the issue)
- [ESNEXT online conference](https://www.esnextconf.com/) — An online conference held May 18–22, 2020, with ticket income donated to the WHO's COVID-19 efforts. (summary from the issue)

## Packages and tools

- [prettier](https://www.npmjs.com/package/prettier) — Code formatter; 2.0 brings new defaults, a better CLI and TypeScript 3.8 support. · area: build-tooling
- [Babel](https://babeljs.io/) — JavaScript compiler; 7.9.0 shrinks preset-env output and adds a new JSX transform. · area: build-tooling
- [import-from-worker](https://github.com/GoogleChromeLabs/import-from-worker) — Imports a module so that it runs in a Web Worker. · area: frontend-ui
- [rerejs](https://github.com/MakeNowJust/rerejs) — ECMAScript regular expression engine written in JavaScript. · area: utilities
- [Tenko](https://pvdz.ee/weblog/432) — JavaScript parser whose author reviews its development. · area: build-tooling

## Worth learning next

- Moving CPU-heavy work off the main thread with worker_threads in Node.js.
- How regex backtracking works and how to avoid ReDoS patterns.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1710cedce225dc2c)
