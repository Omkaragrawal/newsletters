---
title: "ES.next News: Node.js 14; compiling JS to native; WebGPU; Async Local Storage in Node.js; syntactic quirks; Deno 1.0; Deno handbook; Deno newsletter"
source: "ES.next News"
date: 2020-05-14
topic: nodejs
tags: [esnext-news, nodejs-releases, deno, async-local-storage, webgpu, v8]
link: ""
gmail_thread: "17213b36e0cf15dd"
---

## Summary

After a two-week gap caused by an email provider migration, this issue covers Node.js 14 (V8 8.1, experimental AsyncLocalStorage, improved streams and experimental WASI) and the Deno 1.0 launch with a handbook and a dedicated newsletter. It also links NectarJS for compiling JavaScript to native binaries, an early look at WebGPU in Firefox, and a list of JavaScript's syntactic quirks from the SpiderMonkey team.

## Key takeaways

- Node.js 14 ships V8 8.1, which brings optional chaining (`?.`) and nullish coalescing (`??`) to Node.
- Node.js 14 adds an experimental AsyncLocalStorage API for carrying context (such as request IDs) through async calls without passing it by hand.
- Node.js 14 also improves the streams API and adds an experimental WebAssembly System Interface (WASI).
- Deno 1.0 is out: a secure-by-default JavaScript and TypeScript runtime similar to Node.js.
- NectarJS compiles JavaScript to native binaries.
- Firefox has experimental WebGPU support, a new low-level graphics and compute API for the web.

## Links

### Highlights

- [Node.js version 14 is available now](https://medium.com/@nodejs/node-js-version-14-available-now-8170d384567e) — The Node.js 14 announcement: V8 8.1, experimental AsyncLocalStorage, improved streams and experimental WASI. (summary from the issue)
- [V8 release v8.1](https://v8.dev/blog/v8-release-81) — V8's release notes for the engine version shipped in Node 14. (summary from the issue)
- [NectarJS: compiling JavaScript to native binaries](https://github.com/NectarJS/nectarjs) — The repo for a compiler that turns JavaScript into native executables. (summary from the issue)
- [A Taste of WebGPU in Firefox](https://hacks.mozilla.org/2020/04/experimental-webgpu-in-firefox/) — Mozilla Hacks introduces experimental WebGPU support in Firefox. (summary from the issue)
- [The new Async Local Storage API in Node.js](https://nodejs.org/api/async_hooks.html#async_hooks_class_asynclocalstorage) — Node.js documentation for the AsyncLocalStorage class in async_hooks. (summary from the issue)
- [JavaScript syntactic quirks](https://github.com/mozilla-spidermonkey/jsparagus/blob/master/js-quirks.md) — A document from SpiderMonkey's jsparagus parser project listing odd corners of JavaScript syntax. (summary from the issue)

### Deno

- [Deno 1.0](https://deno.land/v1) — The Deno 1.0 announcement for the secure JavaScript and TypeScript runtime. (summary from the issue)
- [The Deno Handbook](https://flaviocopes.com/deno/) — Flavio Copes's concise introduction to Deno. (summary from the issue)
- [Deno Newsletter](https://deno.news/) — A newsletter dedicated to Deno news. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 14 brings V8 8.1, experimental AsyncLocalStorage, improved streams and experimental WASI. · area: runtime
- [V8](https://v8.dev/) — JavaScript engine; 8.1 ships in Node 14 with optional chaining and nullish coalescing. · area: runtime
- [NectarJS](https://github.com/NectarJS/nectarjs) — Compiles JavaScript to native binaries. · area: build-tooling
- [Deno](https://deno.land/v1) — Secure JavaScript and TypeScript runtime; 1.0 released. · area: runtime
- [jsparagus](https://github.com/mozilla-spidermonkey/jsparagus) — SpiderMonkey's experimental JavaScript parser project, home of the syntactic quirks document. · area: build-tooling

## Worth learning next

- AsyncLocalStorage for request-scoped logging and tracing in Node.js services.
- Deno's permission model compared with Node's later permission flags.
- WASI and running WebAssembly modules from Node.js.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17213b36e0cf15dd)
