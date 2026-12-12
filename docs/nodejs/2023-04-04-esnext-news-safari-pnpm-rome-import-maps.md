---
title: "ES.next News: Safari 16.4; pnpm v8.1.0; Rome v12; import maps in all major browsers; es-module-shims"
source: "ES.next News"
date: 2023-04-04
topic: nodejs
tags: [esnext-news, javascript, import-maps, pnpm, linting]
link: ""
gmail_thread: "1874c6879c4e1afa"
---

## Summary

Safari 16.4 brings a large batch of JavaScript features, which means import maps now work in all three major browser engines. The issue also covers pnpm 8 (and 8.1), Rome 12's linter and formatter improvements, and es-module-shims for polyfilling newer module features.

## Key takeaways

- Safari 16.4 adds RegExp lookbehind, import maps, growable SharedArrayBuffers, `Array.fromAsync()`, array grouping, `Atomics.waitAsync()`, `import.meta.resolve()`, `Intl.DurationFormat`, `isWellFormed()`/`toWellFormed()`, static blocks and symbols in WeakMap/WeakSet.
- pnpm 8 drops Node.js 14, changes lockfile format and switches peer-dependency defaults (helped by `dedupe-peer-dependents`) to ease migration from other package managers; 8.1.0 is a minor follow-up.
- Rome 12 adds JSON support, TypeScript 4.7 and 5.0 support, experimental import sorting from the CLI and config and VS Code extension improvements.
- es-module-shims skips work entirely where import maps are native (about 74% of users) and otherwise polyfills import maps, `import.meta.url`, JSON/CSS modules and modulepreload.

## Links

- [New JavaScript features in Safari 16.4](https://webkit.org/blog/13966/webkit-features-in-safari-16-4/#javascript-and-webassembly) — The JavaScript and WebAssembly section of WebKit's Safari 16.4 release post, listing the newly supported language and API features. (summary from the issue)
- [pnpm v8.1.0](https://github.com/pnpm/pnpm/releases/tag/v8.1.0) — Minor release following pnpm 8.0.0. (summary from the issue)
- [pnpm v8.0.0](https://github.com/pnpm/pnpm/releases/tag/v8.0.0) — Major release dropping Node 14 and changing peer-dependency defaults and the lockfile. (summary from the issue)
- [Announcing Rome v12](https://rome.tools/blog/2023/03/28/rome12/) — Rome's release post with JSON support, TS 5.0 support, experimental import sorting and more lint rules. (summary from the issue)
- [JavaScript import maps are now supported cross-browser](https://web.dev/import-maps-in-all-modern-browsers/) — Thomas Steiner announces import maps in Blink, WebKit and Gecko. (summary from the issue)
- [es-module-shims](https://github.com/guybedford/es-module-shims) — Guy Bedford's polyfill for import maps and other newer ES module features in older browsers. (summary from the issue)

## Packages and tools

- [pnpm](https://github.com/pnpm/pnpm) — Package manager; v8 drops Node 14 and changes peer-dependency defaults and the lockfile. · area: build-tooling
- [Rome](https://rome.tools/) — Rust linter and formatter; v12 adds JSON and TS 5.0 support and import sorting. · area: build-tooling
- [es-module-shims](https://github.com/guybedford/es-module-shims) — Polyfills import maps, import.meta and JSON/CSS modules in older browsers. · area: frontend-ui

## Worth learning next

- pnpm workspaces and its peer-dependency settings for a Node monorepo.
- `Array.fromAsync()` and array grouping in server code once Node supports them.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1874c6879c4e1afa)
