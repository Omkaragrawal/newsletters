---
title: "ES.next News: TypeScript 3.8; plans for ESLint 7.0.0; JavaScript Internationalization API; immutability; videos of Wasm Summit"
source: "ES.next News"
date: 2020-02-25
topic: nodejs
tags: [esnext-news, typescript, eslint, intl, immutability, webassembly]
link: ""
gmail_thread: "1707d32d2757484f"
---

## Summary

TypeScript 3.8 shipped with type-only imports and exports, ECMAScript private fields and top-level await, and ESLint outlined what is coming in 7.0.0. The issue also links a 2020 status report on the JavaScript Internationalization API, an introduction to immutability, and the WebAssembly Summit 2020 video playlist.

## Key takeaways

- TypeScript 3.8 adds `import type` / `export type`, so type-only imports are erased and never cause runtime module loads.
- TypeScript 3.8 supports ECMAScript `#private` fields, `export * as ns` and top-level `await` in ES modules.
- Editor features in 3.8 include a refactor to convert string concatenation to template literals and call-hierarchy support.
- ESLint published its plans for the 7.0.0 major release ahead of time, so check the post before upgrading lint configs.
- The Intl API keeps growing in 2020, giving built-in formatting for dates, numbers, plurals and lists without extra libraries.

## Links

- [Announcing TypeScript 3.8](https://devblogs.microsoft.com/typescript/announcing-typescript-3-8/) — Release post covering type-only imports and exports, `#private` fields, `export * as ns`, top-level await and new editor refactorings. (summary from the issue)
- [What’s coming in ESLint 7.0.0](https://eslint.org/blog/2020/02/whats-coming-in-eslint-7.0.0) — ESLint's preview of the changes planned for its next major version. (summary from the issue)
- [JavaScript Internationalization API in 2020](https://diary.braniecki.net/2020/02/14/js-intl-in-2020/) — Zibi Braniecki's overview of where the Intl API stands and what is coming. (summary from the issue)
- [Understanding immutability in JavaScript](https://css-tricks.com/understanding-immutability-in-javascript/) — A CSS-Tricks introduction to immutable data in JavaScript. (summary from the issue)
- [Video playlist: WebAssembly Summit 2020](https://www.youtube.com/playlist?list=PL6ed-L7Ni0yQ1pCKkw1g3QeN2BQxXvCPK) — The full set of talk recordings from WebAssembly Summit 2020. (summary from the issue)

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — Typed superset of JavaScript; 3.8 adds type-only imports/exports, #private fields, export * as ns and top-level await. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; published plans for 7.0.0. · area: build-tooling

## Worth learning next

- `import type` and the `importsNotUsedAsValues` setting to avoid side-effect imports in Node.js builds.
- Intl.NumberFormat and Intl.DateTimeFormat for currency and date output in backend services.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1707d32d2757484f)
