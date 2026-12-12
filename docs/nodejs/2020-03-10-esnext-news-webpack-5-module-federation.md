---
title: "ES.next News: Webpack 5 module federation; linter for package.json; Node.js 13.10.1; Rollup 2.0.0; Immer 6.0"
source: "ES.next News"
date: 2020-03-10
topic: nodejs
tags: [esnext-news, webpack, build-tooling, nodejs-releases, es-modules, rollup]
link: ""
gmail_thread: "170c4d4d4cde82b9"
---

## Summary

Webpack 5's module federation, which lets independently deployed apps share code at runtime, leads the issue. It also covers Scriptlint for checking package.json scripts, Node.js 13.10.1 (conditional exports without warnings), Rollup 2.0.0 and Immer 6.0 with a smaller core.

## Key takeaways

- Webpack 5 module federation lets separate builds expose and consume each other's modules at runtime, a basis for micro-frontends.
- Scriptlint lints the scripts section of package.json files for consistent naming and structure.
- From Node.js 13.10 conditional exports in package.json work without an experimental warning; 13.10.1 is the point release that carries it.
- Rollup 2.0.0 improves watch mode and bundles Acorn, among other changes.
- Immer 6.0 halves the gzipped core (3.1 KB vs 6.1 KB) by making some features opt-in, so enable Map/Set or patches support explicitly if you use them.

## Links

- [Webpack 5 module federation: sharing code between independent apps](https://itnext.io/webpack-5-module-federation-a-game-changer-to-javascript-architecture-bcdd30e02669) — An article by Zack Jackson on how module federation lets separately built apps share modules at runtime. (summary from the issue)
- [Scriptlint](https://github.com/peerigon/scriptlint) — Repo for a linter that checks the scripts in package.json files. (summary from the issue)
- [Node.js 13.10.1](https://nodejs.org/en/blog/release/v13.10.1/) — Release notes; the highlight (from 13.10.0) is that conditional exports no longer print warnings. (summary from the issue)
- [Conditional exports docs](https://nodejs.org/api/esm.html#esm_conditional_exports) — The Node.js ESM documentation section on conditional exports in package.json. (summary from the issue)
- [Rollup 2.0.0 release](https://github.com/rollup/rollup/releases/tag/v2.0.0) — Release notes for Rollup 2 with a better watch mode, a bundled Acorn parser and more. (summary from the issue)
- [Immer 6.0 release](https://github.com/immerjs/immer/releases/tag/v6.0.0) — Immer 6 shrinks the core from 6.1 KB to 3.1 KB gzipped and requires some features to be enabled explicitly. (summary from the issue)

## Packages and tools

- [webpack](https://www.npmjs.com/package/webpack) — Bundler; version 5 adds module federation for sharing code between independent builds. · area: build-tooling
- [scriptlint](https://github.com/peerigon/scriptlint) — Linter for package.json scripts. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 13.10.1 lets conditional exports run without warnings. · area: runtime
- [rollup](https://github.com/rollup/rollup) — ES module bundler; 2.0.0 improves watch mode and bundles Acorn. · area: build-tooling
- [immer](https://github.com/immerjs/immer) — Immutable state helper; 6.0 halves core size and makes some features opt-in. · area: utilities

## Worth learning next

- How module federation shares dependencies and what that means for versioning.
- Designing a package.json `exports` map with import and require conditions.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/170c4d4d4cde82b9)
