---
title: "ES.next News: Babel 7.21.0; ESLint 8.35.0; esbuild 0.17.10; Lerna 6.5; Turborepo 1.8; Node.js 19.7.0; Deno 1.31; beyond JSON.stringify/parse; import maps"
source: "ES.next News"
date: 2023-02-28
topic: nodejs
tags: [esnext-news, javascript, nodejs-releases, deno, monorepos, serialization]
link: ""
gmail_thread: "1869860c259766ea"
---

## Summary

A release-heavy issue: Babel 7.21 adds inline RegExp modifiers and the updated decorators, ESLint 8.35 moves its built-in configs to `@eslint/js`, and Lerna 6.5 and Turborepo 1.8 improve monorepo workflows. On the platform side, Node 19.7.0 ships initial single-executable support and Deno 1.31 reads package.json; it closes with devalue for richer serialization and an import-maps primer.

## Key takeaways

- Babel 7.21.0 supports inline RegExp modifiers (stage 3), the decorators changes TC39 approved after TypeScript feedback, TypeScript 5.0 syntax (const type parameters, `export type *`) and `.cts` config files.
- ESLint 8.35.0 exports its `recommended` and `all` configs from a new `@eslint/js` package, catches more `??` mistakes in `no-constant-binary-expression`, and ships a faster esquery selector engine.
- Lerna 6.5 makes `lerna publish from-git` idempotent, lets `lerna run` run several scripts at once and adds `--include-private`.
- Turborepo 1.8 allows a `turbo.json` per workspace, scopes global `turbo` to the current workspace and migrates with `npx @turbo/codemod migrate`.
- Node.js 19.7.0 can compile a module into a stand-alone executable; Deno 1.31 adds package.json support, stable Node-API and a built-in Node compatibility layer.
- devalue serializes what JSON can't: cycles, repeated references, `undefined`, `NaN`, `-0`, RegExps, dates, Map, Set, BigInt and custom types.

## Links

### New versions of tools

- [Babel 7.21.0: inline RegExp modifiers, TypeScript 5.0, and decorators updates](https://babeljs.io/blog/2023/02/20/7.21.0) — Babel's release post on RegExp modifiers, updated decorators, TypeScript 5.0 syntax, `.cts` configs and source-map fixes. (summary from the issue)
- [ESLint v8.35.0 released](https://eslint.org/blog/2023/02/eslint-v8.35.0-released/) — Release post covering the new `@eslint/js` package, a stricter `no-constant-binary-expression` and a faster selector engine. (summary from the issue)
- [esbuild v0.17.10](https://github.com/evanw/esbuild/releases/tag/v0.17.10) — Patch release updating CSS nesting to the latest spec and fixing CSS rule deduplication with `url()` tokens. (summary from the issue)
- [What's new with Lerna 6.5?](https://blog.nrwl.io/whats-new-with-lerna-6-5-4a4f69371504) — Nrwl's post on idempotent from-git publishing, multi-script runs, private-package publishing, getting started and Lerna's future. (summary from the issue)
- [Turborepo 1.8](https://turbo.build/blog/turbo-1-8-0) — Vercel's release post on per-workspace configuration, automatic workspace scoping and codemod-based migrations. (summary from the issue)

### New versions of platforms

- [Node.js v19.7.0 (Current)](https://nodejs.org/en/blog/release/v19.7.0/) — Node release with initial support for building a stand-alone executable that bundles Node and a module. (summary from the issue)
- [Deno 1.31: package.json support](https://deno.com/blog/v1.31) — Deno release adding package.json support, stable Node-API, a built-in Node compatibility layer and npm specifiers in remote modules. (summary from the issue)

### Libraries and technologies

- [Devalue](https://www.npmjs.com/package/devalue) — Rich Harris's library that serializes values JSON.stringify can't handle, with hooks for custom types. (summary from the issue)
- [JavaScript import maps, part 1: introduction](https://spidermonkey.dev/blog/2023/02/23/javascript-import-maps-part-1-introduction.html) — The SpiderMonkey team's first article on the background and basics of import maps. (summary from the issue)

## Packages and tools

- [@babel/core](https://www.npmjs.com/package/@babel/core) — JavaScript compiler; 7.21.0 adds RegExp modifiers, new decorators and TS 5.0 syntax. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 8.35.0 moves built-in configs to @eslint/js. · area: build-tooling
- [@eslint/js](https://www.npmjs.com/package/@eslint/js) — New package holding ESLint's recommended and all configs. · area: build-tooling
- [esbuild](https://github.com/evanw/esbuild) — Bundler; 0.17.10 updates CSS nesting handling. · area: build-tooling
- [lerna](https://www.npmjs.com/package/lerna) — Monorepo tool; 6.5 adds idempotent publish and multi-script runs. · area: build-tooling
- [Turborepo](https://turbo.build/) — Monorepo build system; 1.8 adds per-workspace config and workspace scoping. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 19.7.0 adds initial single-executable support. · area: runtime
- [Deno](https://deno.com/) — Runtime; 1.31 supports package.json and stabilises Node-API. · area: runtime
- [devalue](https://www.npmjs.com/package/devalue) — Serializer beyond JSON for cycles, Map, Set, BigInt, dates and custom types. · area: utilities

## Worth learning next

- Turborepo or Lerna task pipelines for a Node.js monorepo.
- When to pick devalue or structured clone over JSON for caching and IPC payloads.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1869860c259766ea)
