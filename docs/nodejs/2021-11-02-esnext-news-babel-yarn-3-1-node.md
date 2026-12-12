---
title: "ES.next News: Babel 7.16.0; Yarn 3.1; new and experimental in Node.js; programming language security; Unicode segmentation; async code tips"
source: "ES.next News"
date: 2021-11-02
topic: nodejs
tags: [esnext-news, javascript, babel, package-managers, nodejs, unicode]
link: ""
gmail_thread: "17ce10149c824137"
---

## Summary

Tooling releases lead this issue: Babel 7.16.0 with support for ESLint 8 and TypeScript 4.5, and Yarn 3.1 with Corepack integration, ESM support in Plug'n'Play and a pnpm-style install mode. It also has a recap of the OpenJS World keynote on what is new and experimental in Node.js, an essay on programming language security, Unicode segmentation in JavaScript and tips for better async code.

## Key takeaways

- Babel 7.16.0 supports ESLint 8 (in its ESLint parser) and TypeScript 4.5 syntax.
- Yarn 3.1 integrates with Node's Corepack, lets Plug'n'Play load ES modules, and adds a pnpm install mode as a third linker next to PnP and `node_modules`.
- The OpenJS World keynote recap tours the new and experimental Node.js features and how they get there.
- `Intl.Segmenter` splits text into graphemes, words or sentences in a locale-aware way, which `str.split('')` gets wrong for emoji and combined characters.

## Links

- [Babel 7.16.0 released](https://babeljs.io/blog/2021/10/29/7.16.0.html) — The Babel release post for 7.16.0, adding ESLint 8 and TypeScript 4.5 support. (summary from the issue)
- [Yarn 3.1: Corepack, ESM, pnpm, optional packages](https://dev.to/arcanis/yarn-31-corepack-esm-pnpm-optional-packages--3hak) — Release post for Yarn 3.1 with Corepack integration, ESM support in Plug'n'Play and a pnpm install mode. (summary from the issue)
- [OpenJS World 2021 keynote recap: Node.js – the new and the experimental](https://openjsf.org/blog/2021/10/25/openjs-world-2021-keynote-recap-node-js-the-new-and-the-experimental/) — A recap of a keynote covering new and experimental features in Node.js. (summary from the issue)
- [Programming language security and JavaScript](https://noncombatant.org/2021/10/23/thoughts-on-language-design-bugs/) — An essay on how language design choices lead to security bugs, with JavaScript in view. (summary from the issue)
- [Unicode segmentation in JavaScript](https://h3manth.com/posts/unicode-segmentation-in-javascript/) — Hemanth on splitting text into meaningful units in JavaScript. (summary from the issue)
- [4 essential tips for better asynchronous code in JavaScript](https://www.ditdot.hr/en/4-tips-better-asynchronous-javascript-code) — Four practical tips for writing clearer and safer async JavaScript. (summary from the issue)

## Packages and tools

- [@babel/core](https://www.npmjs.com/package/@babel/core) — JavaScript compiler; 7.16.0 supports ESLint 8 and TypeScript 4.5. · area: build-tooling
- [yarn](https://www.npmjs.com/package/yarn) — Package manager; 3.1 adds Corepack integration, ESM in Plug'n'Play and a pnpm install mode. · area: build-tooling
- [corepack](https://www.npmjs.com/package/corepack) — Node's package-manager manager, now integrated with Yarn 3.1. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime whose new and experimental features are covered in the OpenJS World keynote recap. · area: runtime

## Worth learning next

- Use `Intl.Segmenter` for user-facing text truncation and counting.
- Compare Yarn's node_modules, pnpm and PnP linkers on a real monorepo.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17ce10149c824137)
