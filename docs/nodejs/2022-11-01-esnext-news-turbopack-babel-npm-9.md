---
title: "ES.next News: Turbopack bundler; Babel 7.20.0; npm v9.0.0; Deno 1.27; ahead-of-time compilation for JS"
source: "ES.next News"
date: 2022-11-01
topic: nodejs
tags: [esnext-news, bundlers, turbopack, npm, deno, babel, compilers]
link: ""
gmail_thread: "184338c14838dc2f"
---

## Summary

Vercel's Turbopack, a Rust-based incremental bundler billed as Webpack's successor, leads the issue. It also covers Babel 7.20.0 with a Deno target and TypeScript 4.9 support, the npm 9.0.0 major release, Deno 1.27 with IDE and npm-compatibility work, and a talk on Hopc, an ahead-of-time JavaScript compiler.

## Key takeaways

- Turbopack is written in Rust by a Vercel team led by Webpack creator Tobias Koppers; it is built around incremental computation and handles JS, TS, JSX, CSS, CSS Modules and Wasm, with HMR and React Server Components.
- Turbopack initially targets Next.js and Turborepo, with a stated aim of working with all frameworks.
- Babel 7.20.0 supports TypeScript 4.9, adds a Deno compilation target and ships with babel-loader 9.0.0.
- npm 9.0.0 standardises defaults and removes legacy configuration, so check scripts and `.npmrc` settings when upgrading.
- Deno 1.27 improves the language server, npm compatibility and `deno task`, adds an upgrade checker and moves to V8 10.8 with "Change Array by copy".
- The Hopc talk argues that ahead-of-time compilers can also speculate and use heuristics, not only JITs.

## Links

- [Turbopack](https://turbo.build/pack) — Homepage for Vercel's Rust-based incremental bundler for JavaScript and TypeScript, positioned as Webpack's successor. (summary from the issue)
- [Turbopack introduction (video)](https://www.youtube.com/watch?v=btqdaqEHw0A) — A 20-minute talk on Turbopack by Vercel engineering manager Maia Teegarden. (summary from the issue)
- [Babel 7.20.0: Deno target and TypeScript 4.9](https://babeljs.io/blog/2022/10/27/7.20.0.html) — Release post covering TypeScript 4.9 support, a Deno compilation target and babel-loader 9. (summary from the issue)
- [npm v9.0.0 released](https://github.blog/changelog/2022-10-24-npm-v9-0-0-released/) — GitHub changelog post on npm 9, which standardises defaults and removes legacy configuration. (summary from the issue)
- [Deno 1.27: major IDE improvements](https://deno.com/blog/v1.27) — Release notes for Deno 1.27 with language server, npm compatibility and `deno task` improvements, an upgrade checker and V8 10.8. (summary from the issue)
- [ECMAScript proposal "Change Array by copy"](https://2ality.com/2022/04/change-array-by-copy.html) — 2ality explainer on the Stage 3 proposal for non-mutating array methods, now in V8 10.8. (summary from the issue)
- [Of JavaScript ahead-of-time compilation performance (video)](https://www.youtube.com/watch?v=iY1EXHQ6IeQ) — A 36-minute talk on Hopc, a static compiler for JavaScript that shows AOT compilers can speculate like JITs. (summary from the issue)

## Packages and tools

- [Turbopack](https://turbo.build/pack) — Rust-based incremental bundler from Vercel with HMR and React Server Components support; newly announced. · area: build-tooling
- [webpack](https://www.npmjs.com/package/webpack) — Module bundler that Turbopack aims to succeed. · area: build-tooling
- [next](https://www.npmjs.com/package/next) — Next.js framework, an initial focus of Turbopack. · area: web-frameworks
- [turbo](https://www.npmjs.com/package/turbo) — Turborepo monorepo build system, an initial focus of Turbopack. · area: build-tooling
- [@babel/core](https://www.npmjs.com/package/@babel/core) — JavaScript compiler; 7.20.0 adds TypeScript 4.9 support and a Deno target. · area: build-tooling
- [babel-loader](https://www.npmjs.com/package/babel-loader) — Webpack loader for Babel; version 9.0.0 released alongside Babel 7.20. · area: build-tooling
- [typescript](https://www.npmjs.com/package/typescript) — TypeScript 4.9, now supported by Babel. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager; v9.0.0 standardises defaults and removes legacy config. · area: build-tooling
- [Deno](https://deno.com/) — Runtime; 1.27 improves IDE support, npm compatibility and deno task, and updates to V8 10.8. · area: runtime
- [V8](https://v8.dev/) — JavaScript engine; 10.8 supports Change Array by copy. · area: runtime

## Worth learning next

- Read the npm 9 changelog for removed configs before upgrading CI images.
- Learn how incremental computation in bundlers like Turbopack differs from Webpack's caching.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/184338c14838dc2f)
