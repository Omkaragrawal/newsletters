---
title: "ES.next News: Node.js 17.5.0; Vite 2.8.0; web APIs in Deno"
source: "ES.next News"
date: 2022-02-15
topic: nodejs
tags: [esnext-news, nodejs-releases, fetch, vite, deno]
link: ""
gmail_thread: "17efdbcef4f48e57"
---

## Summary

Node.js 17.5.0 brings an experimental `fetch()` behind a flag, JSON imports without a flag and new stream methods. Vite 2.8.0 upgrades to esbuild 0.14 and TypeScript 4.5 and standardises how workers are created, and Deno publishes a list of every web API it supports.

## Key takeaways

- Node.js 17.5.0 adds a global `fetch()` (based on undici) behind the `--experimental-fetch` flag.
- JSON modules can now be imported in Node.js 17.5.0 without the experimental flag (using an import assertion).
- New experimental stream helpers such as `map`, `filter` and `toArray` arrive on readable streams in 17.5.0.
- Vite 2.8.0 moves to esbuild 0.14 and TypeScript 4.5, supports the standard `new Worker(new URL(...))` pattern, makes worker bundling configurable and shrinks its install footprint.
- Deno's blog lists every web-platform API the runtime implements, useful when writing code meant to run in browsers and Deno alike.

## Links

- [Node.js 17.5.0 (Current)](https://nodejs.org/en/blog/release/v17.5.0/) — Release notes for Node 17.5.0 with experimental fetch behind a flag, unflagged JSON imports and new stream methods. (summary from the issue)
- [Vite 2.8.0 changelog](https://github.com/vitejs/vite/blob/main/packages/vite/CHANGELOG.md#280-2022-02-09) — The Vite changelog entry for 2.8.0: esbuild 0.14, TypeScript 4.5, the standard worker pattern, configurable worker bundling and a smaller footprint. (summary from the issue)
- [A list of every web API in Deno](https://deno.com/blog/every-web-api-in-deno) — Deno's catalogue of the web-standard APIs it implements, grouped by area. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 17.5.0 adds experimental fetch(), unflagged JSON imports and new stream methods. · area: runtime
- [undici](https://www.npmjs.com/package/undici) — HTTP client that powers Node's experimental fetch(). · area: http-networking
- [vite](https://www.npmjs.com/package/vite) — Frontend build tool and dev server; 2.8.0 upgrades esbuild and TypeScript and improves worker support. · area: build-tooling
- [esbuild](https://www.npmjs.com/package/esbuild) — Fast bundler and transpiler, now at 0.14 inside Vite 2.8. · area: build-tooling
- [typescript](https://www.npmjs.com/package/typescript) — Typed JavaScript compiler; Vite 2.8 moves to 4.5. · area: build-tooling
- [Deno](https://deno.com/) — JavaScript/TypeScript runtime with a broad set of web-standard APIs. · area: runtime

## Worth learning next

- Try Node's built-in fetch in a script and compare it with node-fetch or axios for your services.
- Learn the Node.js stream helper methods and the async-iterator style of processing streams.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17efdbcef4f48e57)
