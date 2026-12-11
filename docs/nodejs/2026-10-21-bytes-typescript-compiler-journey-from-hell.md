---
title: "Bytes: A TypeScript Compiler Journey from Hell"
source: "Bytes"
date: 2026-10-21
topic: nodejs
tags: [bytes, typescript, rust, javascript-ecosystem, mvcc]
link: "https://bytes.dev/archives/531"
---

## Summary

Bytes #531 looks at why, three months after TypeScript 7 (the Go port) shipped, there are already four alternative ports of the compiler. The Go rewrite produced a native binary, so tools that used the old JavaScript API now have to talk to it over a client/server protocol, which fragmented the tooling ecosystem and opened the door to forks. The four are ts-rust, Bun's built-in `bun check`, Vercel Labs' tsc-ts (back to TypeScript, compiled to native) and tsrs from VoidZero at Cloudflare, which plans to merge with ts-rust and join the Oxc toolchain. The issue also notes TypeScript 7.1 beta, React Native 0.88, a Turso MVCC row-lifecycle post, and a "spot the bug" about `Array.prototype.concat`.

## Key takeaways

- TypeScript 7's move to a native Go binary broke direct use of the JavaScript compiler API, so tools now go through a client/server protocol.
- ts-rust type-checks the VS Code codebase in 4.8 s vs 9.6 s for the Go version; `bun check` claims 3 to 6.4x faster checks with 2.2 to 4.9x less memory.
- Vercel's tsc-ts compiles the TypeScript-written compiler to native and roughly matches Go performance.
- In response, TypeScript 7.1 beta claims 1.2 to 1.9x speed-ups and 15 to 50% less memory than 7.0.
- Spot the bug: `concat` returns a new array instead of mutating, so a recursive flatten must assign `result = result.concat(...)`.

## Worth learning next

- How TypeScript type-checking fits into Node.js CI pipelines, and caching it in Docker builds
- MVCC row lifecycles in embedded databases (Turso/SQLite) compared with PostgreSQL
