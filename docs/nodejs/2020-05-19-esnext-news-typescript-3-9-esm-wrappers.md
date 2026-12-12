---
title: "ES.next News: TypeScript 3.9; JS benchmarking; ESM wrappers for CommonJS; verbose regular expressions; decompiling WASM; interview with Myles Borins"
source: "ES.next News"
date: 2020-05-19
topic: nodejs
tags: [esnext-news, typescript, es-modules, commonjs, webassembly, benchmarking]
link: ""
gmail_thread: "1722d13276f2a49d"
---

## Summary

TypeScript 3.9 is released, and the issue pairs it with ESBench for shareable JavaScript benchmarks and gen-esm-wrapper, which generates ES module wrappers for CommonJS packages. It also covers writing readable "verbose" regular expressions, V8's wasm-decompile tool for inspecting `.wasm` files, and a podcast interview with Myles Borins.

## Key takeaways

- TypeScript 3.9 is out; read the announcement before upgrading because minor TypeScript releases can tighten type checks.
- ESBench lets you write JavaScript micro-benchmarks and share them by link.
- gen-esm-wrapper, from Node.js core contributor Anna Henningsen, generates an ESM wrapper file for a CommonJS module so it gets named exports when imported from ESM.
- Building regular expressions from commented pieces makes long patterns in JavaScript easier to read and maintain.
- wasm-decompile turns a `.wasm` binary into readable pseudo-code, which helps when inspecting what a module does.
- The newsletter announced an extra issue that Friday to clear its backlog.

## Links

- [Announcing TypeScript 3.9](https://devblogs.microsoft.com/typescript/announcing-typescript-3-9/) — Microsoft's release post for TypeScript 3.9. (summary from the issue)
- [ESBench: shareable modern JavaScript benchmarking](https://esbench.com/) — A site for writing and sharing JavaScript benchmarks. (summary from the issue)
- [gen-esm-wrapper](https://github.com/addaleax/gen-esm-wrapper) — A tool that generates ES module wrapper files for CommonJS modules. (summary from the issue)
- [Verbose regular expressions in JavaScript](https://keleshev.com/verbose-regular-expressions-in-javascript) — An article on writing long regular expressions in a readable, commented style. (summary from the issue)
- [What’s in that .wasm? Introducing: wasm-decompile](https://v8.dev/blog/wasm-decompile) — The V8 blog introduces a decompiler that renders WebAssembly binaries as readable code. (summary from the issue)
- [TC39er.us interview: Myles Borins](https://tc39er.us/posts/episode-3-myles-borins/) — A 50-minute podcast episode with Myles Borins. (summary from the issue)

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — Typed superset of JavaScript; 3.9 released. · area: build-tooling
- [ESBench](https://esbench.com/) — Online tool for shareable JavaScript benchmarks. · area: testing
- [gen-esm-wrapper](https://github.com/addaleax/gen-esm-wrapper) — Generates ESM wrapper files for CommonJS modules. · area: build-tooling
- [wasm-decompile](https://v8.dev/blog/wasm-decompile) — Decompiles WebAssembly binaries into readable pseudo-code. · area: build-tooling

## Worth learning next

- Publishing a dual CommonJS/ESM package with a generated ESM wrapper.
- Writing trustworthy micro-benchmarks and avoiding JIT warm-up pitfalls.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1722d13276f2a49d)
