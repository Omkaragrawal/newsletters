---
title: "ES.next News: JS on Wasm; Deno 1.33; custom Node.js test reporter"
source: "ES.next News"
date: 2023-05-02
topic: nodejs
tags: [esnext-news, webassembly, deno, node-test-runner, testing]
link: ""
gmail_thread: "187dc9a904e0f80e"
---

## Summary

A three-item issue: The New Stack looks at JavaScript's growing role as a WebAssembly language, Deno 1.33 adds a built-in KV database and better Node compatibility, and NearForm explains how to write a custom reporter for Node's built-in test runner.

## Key takeaways

- Interest in compiling JavaScript to WebAssembly is pushing its tooling to mature, and the Wasm component model points toward programs mixing several languages.
- Deno 1.33 adds a built-in KV database, a flatter deno.json, fewer permission checks for dynamic imports, and better `node:crypto`, `node:http` and `node:vm` support.
- Deno 1.33 also handles missing npm package versions and version mismatches better.
- Node's built-in test runner (since v18) has a reporter API, so you can control how results are printed without a third-party framework.

## Links

- [Will JavaScript become the most popular WebAssembly language?](https://thenewstack.io/will-javascript-become-the-most-popular-webassembly-language/) — Mary Branscombe on why JavaScript-to-Wasm tooling is maturing and what the component model means for polyglot programs. (summary from the issue)
- [Deno 1.33: built-in KV database and more](https://deno.com/blog/v1.33) — Deno release post on Deno KV, config changes, dynamic-import permissions and Node and npm compatibility work. (summary from the issue)
- [Writing a Node.js test reporter](https://www.nearform.com/blog/writing-a-node-js-test-reporter/) — NearForm walks through the reporter API of Node's native test runner. (summary from the issue)

## Packages and tools

- [Deno](https://deno.com/) — Runtime; 1.33 adds a built-in KV database and better Node compatibility. · area: runtime
- [node:test](https://nodejs.org/api/test.html) — Node's built-in test runner with a custom reporter API. · area: testing

## Worth learning next

- Write a small custom reporter for node:test that outputs results for CI.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/187dc9a904e0f80e)
