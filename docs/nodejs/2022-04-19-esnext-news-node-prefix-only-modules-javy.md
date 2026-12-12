---
title: "ES.next News: Prefix-only Node.js core modules; new Array methods; JS runtime for WebAssembly; Types as comments"
source: "ES.next News"
date: 2022-04-19
topic: nodejs
tags: [esnext-news, nodejs, ecmascript-proposals, webassembly, typescript]
link: ""
gmail_thread: "180425234c9d1085"
---

## Summary

Node.js 18 introduces core modules that can only be imported with the `node:` prefix, starting with `node:test`. The issue also explains the "Change Array by copy" proposal with four non-destructive array methods, introduces Shopify's Javy for running JavaScript on WebAssembly, and links a JS Party video with the TypeScript team on the types-as-comments proposal.

## Key takeaways

- Specifiers starting with `node:` always refer to built-in modules, never to packages in node_modules.
- `node:test` is the first core module that can only be imported with the `node:` prefix, and more such modules are expected.
- The "Change Array by copy" proposal adds `.toReversed()`, `.toSorted()`, `.toSpliced()` and `.with()` to arrays and typed arrays, returning new copies instead of mutating.
- Javy compiles your JavaScript to run inside a JavaScript runtime embedded in WebAssembly; Shopify uses it for its beta Shopify Scripts platform, and general-purpose use is not yet a goal.
- The type-annotations proposal would have engines ignore type syntax at runtime; the TypeScript team discusses its implications in an 83-minute JS Party video.

## Links

- [Node.js 18 introduces prefix-only core modules](https://fusebit.io/blog/node-18-prefix-only-modules/) — A Fusebit post on Node 18's modules that must be imported with `node:`, and the pros and cons of that approach. (summary from the issue)
- [node: imports (Node.js docs)](https://nodejs.org/api/esm.html#node-imports) — Node.js ESM documentation on the `node:` URL scheme for loading built-in modules. (summary from the issue)
- [ECMAScript proposal "Change Array by copy": four new non-destructive Array methods](https://2ality.com/2022/04/change-array-by-copy.html) — A 2ality walkthrough of the proposal by Robin Ricard and Ashley Claymore adding non-mutating counterparts of reverse, sort and splice plus `.with()`. (summary from the issue)
- [Javy](https://github.com/Shopify/javy) — Shopify's repo for a tool that runs JavaScript in a WebAssembly-embedded JS runtime. (summary from the issue)
- [Types as comments with the TypeScript team (JS Party video)](https://www.youtube.com/watch?v=EgiYmaGCN8Q) — An 83-minute JS Party episode with Ryan Cavanaugh and Daniel Rosenwasser on the proposal to allow ignored type annotations in JavaScript. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; v18 adds prefix-only core modules such as `node:test`. · area: runtime
- [Javy](https://github.com/Shopify/javy) — Runs JavaScript inside a JS runtime compiled to WebAssembly, used by Shopify Scripts. · area: runtime

## Worth learning next

- Switch imports of built-ins to the `node:` prefix across a codebase (there is an ESLint rule for it in eslint-plugin-unicorn).
- Learn how JavaScript can run inside WebAssembly sandboxes for plugin or scripting systems.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/180425234c9d1085)
