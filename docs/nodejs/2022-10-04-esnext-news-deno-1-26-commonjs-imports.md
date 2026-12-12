---
title: "ES.next News: Deno 1.26; JS → C++ → WebAssembly; name-importing from CommonJS"
source: "ES.next News"
date: 2022-10-04
topic: nodejs
tags: [esnext-news, deno, webassembly, commonjs, esm]
link: ""
gmail_thread: "183a322fa1a36868"
---

## Summary

A short issue with three items: the Deno 1.26 release with better npm support and Node.js compatibility, Surma's experiment turning JavaScript into a compiled language via a JS-to-C++ transpiler so it can run in WebAssembly, and a 2ality post on writing CommonJS exports that ESM code can import by name.

## Key takeaways

- Deno 1.26 continues work on npm package support and Node.js compatibility.
- Surma built a JS-to-C++ transpiler as an experiment to run JavaScript inside WebAssembly.
- In CommonJS, assigning properties one by one (`exports.namedExport = 'yes'`) lets ESM code use `import { namedExport }`.
- Replacing the whole object (`module.exports = { namedExport: 'yes' }`) can't be name-imported from ESM; only a default import works.

## Links

- [Deno 1.26 Release Notes](https://deno.com/blog/v1.26) — Release notes for Deno 1.26, highlighting npm support and Node.js compatibility improvements. (summary from the issue)
- [I turned JS into a compiled language (for fun and Wasm)](https://surma.dev/things/compile-js/) — Surma describes building a JavaScript-to-C++ transpiler so JavaScript can be compiled and run in WebAssembly. (summary from the issue)
- [How to write CommonJS exports that can be name-imported from ESM](https://2ality.com/2022/10/commonjs-named-exports.html) — Axel Rauschmayer shows which CommonJS export patterns Node can detect as named exports for ESM importers. (summary from the issue)

## Packages and tools

- [Deno](https://deno.com/) — JavaScript/TypeScript runtime; 1.26 improves npm support and Node.js compatibility. · area: runtime
- [Node.js](https://nodejs.org/) — Runtime whose ESM loader decides which CommonJS exports can be name-imported. · area: runtime

## Worth learning next

- How Node detects CommonJS named exports for ESM (static analysis via cjs-module-lexer).
- Options for running JavaScript in WebAssembly, such as embedding a small engine.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/183a322fa1a36868)
