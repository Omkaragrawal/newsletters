---
title: "ES.next News: Private fields vs. proxies; Node v20.2.0; Bun v0.6.0; TC39 meeting May; ESM-CJS interop; Node.js performance; Javy: JS on Wasm"
source: "ES.next News"
date: 2023-05-23
topic: nodejs
tags: [esnext-news, nodejs-releases, tc39, commonjs, performance, bun]
link: ""
gmail_thread: "18848c0211191def"
---

## Summary

Lea Verou warns that private class fields and proxies don't mix, Node 20.2.0 adds `test.skip()`/`test.only()`/`test.todo()` shorthands, and Bun 0.6 ships a bundler, minifier and standalone executables. The May TC39 meeting produced the first ES2024 stage-4 features; the issue also links an ESM-CJS interop test matrix, a data-driven look at Node.js performance in 2023 and the Javy JS-to-Wasm toolchain.

## Key takeaways

- Private fields (`#x`) break when the object is wrapped in a Proxy, because the proxy isn't the object that holds the private slot; pick one or the other.
- Node 20.2.0: `test.skip()`, `test.only()` and `test.todo()` are shorthands for the option forms, and `URLSearchParams.delete(key, value)` and `.has(key, value)` now match on key and value.
- Bun 0.6.0 adds a JavaScript bundler and minifier, standalone executables and `import.meta.main` to detect the entry file.
- Stage 4 (first ES2024 features): well-formed Unicode strings, `Atomics.waitAsync` and the RegExp `v` flag; decorator metadata and `Float16Array` reach stage 3.
- `Promise.withResolvers()` and Uint8Array base64/hex move to stage 2, while array grouping was pulled back over web-compatibility issues.
- Javy runs JavaScript inside a Wasm-embedded runtime, producing 1-16 KB modules with dynamic linking versus at least 869 KB with static linking.

## Links

- [Private fields, proxies: pick one, you can't have both](https://lea.verou.me/2023/04/private-fields-considered-harmful/) — Lea Verou explains why private class fields fail when objects are accessed through proxies. (summary from the issue)
- [Node v20.2.0 (Current)](https://nodejs.org/en/blog/release/v20.2.0) — Release notes with test shorthands and key/value matching in URLSearchParams. (summary from the issue)
- [Node test API: test.skip()](https://nodejs.org/api/test.html#testskipname-options-fn) — Node docs for the new skip, only and todo shorthands. (summary from the issue)
- [URLSearchParams.delete(name, value)](https://nodejs.org/api/url.html#urlsearchparamsdeletename-value) — Node docs for deleting entries by both key and value. (summary from the issue)
- [Bun v0.6.0](https://bun.sh/blog/bun-v0.6.0) — Bun release with a built-in bundler and minifier, standalone executables and `import.meta.main`. (summary from the issue)
- [Updates from the TC39 meeting in May 2023](https://dev.to/hemanth/updates-from-the-96th-tc39-meeting-4goe) — Hemanth's summary of stage changes from the 96th TC39 meeting. (summary from the issue)
- [Array grouping](https://2ality.com/2022/01/array-grouping.html) — Axel Rauschmayer's post on the array grouping proposal, demoted from stage 2 at this meeting. (summary from the issue)
- [ESM-CJS interop test](https://sokra.github.io/interop-test/) — Tobias Koppers's matrix of how CommonJS and ES modules interoperate in Node.js, Babel, webpack, Rollup and esbuild. (summary from the issue)
- [How to write CommonJS exports that can be name-imported from ESM](https://2ality.com/2022/10/commonjs-named-exports.html) — Guide to shaping CJS exports so ESM code can import them by name. (summary from the issue)
- [State of Node.js performance 2023](https://blog.rafaelgss.dev/state-of-nodejs-performance-2023) — Rafael Gonzaga benchmarks Node.js releases up to v20 to assess its performance. (summary from the issue)
- [Javy](https://github.com/bytecodealliance/javy) — Bytecode Alliance toolchain that runs JavaScript in a Wasm-embedded runtime. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 20.2.0 adds test shorthands and URLSearchParams key/value matching. · area: runtime
- [Bun](https://bun.sh/) — Runtime and toolkit; 0.6.0 adds a bundler, minifier and standalone executables. · area: runtime
- [Javy](https://github.com/bytecodealliance/javy) — Compiles JavaScript to WebAssembly modules running an embedded JS runtime. · area: build-tooling
- [@babel/core](https://www.npmjs.com/package/@babel/core) — Compiler included in the ESM-CJS interop comparison. · area: build-tooling
- [webpack](https://www.npmjs.com/package/webpack) — Bundler included in the interop comparison. · area: build-tooling
- [rollup](https://www.npmjs.com/package/rollup) — Bundler included in the interop comparison. · area: build-tooling
- [esbuild](https://github.com/evanw/esbuild) — Bundler included in the interop comparison. · area: build-tooling

## Worth learning next

- ESM and CommonJS interop rules in Node, including named imports from CJS packages.
- Benchmarking Node versions for a real service before upgrading.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18848c0211191def)
