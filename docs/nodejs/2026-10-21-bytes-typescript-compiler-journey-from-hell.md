---
title: "Bytes: A TypeScript Compiler Journey from Hell"
source: "Bytes"
date: 2026-10-21
topic: nodejs
tags: [bytes, typescript, rust, javascript-ecosystem, mvcc]
link: "https://bytes.dev/archives/531"
gmail_thread: "1a15ad67a3c6af42"
---

## Summary

Bytes #531 looks at why, three months after TypeScript 7 (the Go port) shipped, there are already four alternative ports of the compiler. The Go rewrite produced a native binary, so tools that used the old JavaScript API now have to talk to it over a client/server protocol, which fragmented the tooling ecosystem and opened the door to forks. The four are ts-rust, Bun's built-in `bun check`, Vercel Labs' tsc-ts (back to TypeScript, compiled to native) and tsrs from VoidZero at Cloudflare, which plans to merge with ts-rust and join the Oxc toolchain. The issue also notes TypeScript 7.1 beta, React Native 0.88, a Turso MVCC row-lifecycle post, and a "spot the bug" about `Array.prototype.concat`.

## Key takeaways

- TypeScript 7's move to a native Go binary broke direct use of the JavaScript compiler API, so tools now go through a client/server protocol.
- ts-rust type-checks the VS Code codebase in 4.8 s vs 9.6 s for the Go version; `bun check` claims 3 to 6.4x faster checks with 2.2 to 4.9x less memory.
- Vercel's tsc-ts compiles the TypeScript-written compiler to native and roughly matches Go performance.
- Cloudflare's own post says tsrs is built with the TypeScript team (not a fork) and benchmarks up to 8x faster with about 70% less memory than 7.0.
- In response, TypeScript 7.1 beta claims 1.2 to 1.9x speed-ups and 15 to 50% less memory than 7.0.
- Spot the bug: `concat` returns a new array instead of mutating, so a recursive flatten must assign `result = result.concat(...)`.

## Links

### The Main Thing

- [ts-rust](https://github.com/pingdotgg/ts-rust) — An experimental, mostly LLM-written Rust port of the TypeScript 7 compiler that keeps the same CLI, language server and API; its latest release adds Effect diagnostics and benchmarks around 2x faster than tsc 7, with known edge-case differences.
- [Bun v1.4.3: bun check](https://bun.sh/blog/bun-v1.4.3#bun-check-a-typescript-type-checker-built-into-bun) — Bun's release notes introducing `bun check`, a built-in type checker said to be 3 to 6.4x faster than tsc 7, plus a `--check` flag for run/build/test, much lower idle CPU, `Bun.FetchSession` and faster large `node:http` responses.
- [tsc-ts](https://tsc-ts.dev/) — Project site for a TypeScript compiler written in TypeScript and shipped as a native executable, with install steps, CLI and compiler API guides, and compatibility notes.
- [Introducing tsrs: a port of TypeScript to Rust (Cloudflare)](https://blog.cloudflare.com/typescript-rust-port/) — Cloudflare and VoidZero announce tsrs, a Rust port built with the TypeScript team rather than as a fork, benchmarking up to 8x faster with about 70% less memory than 7.0 and targeting WebAssembly and browser use.

### Cool Bits

- [harness2 (Google Research)](https://github.com/google-research/harness2) — An Apache-licensed framework for recursive agent harnessing that refines prompts, tools, memory and skills around a fixed model; it adds parallel and sequential recursion, OpenCode and Codex executors, and reports benchmark gains.
- [React Native 0.88](https://reactnative.dev/blog/2026/10/19/react-native-0.88) — Release with W3C EventTarget-style event dispatching, variable font support via `fontVariationSettings`, iOS SceneDelegate support, ArrayBuffer in Java TurboModules and experimental Swift Package Manager support, with no user-facing breaking changes.
- [React Router changelog (v8.5.0)](https://reactrouter.com/changelog#v850) — The changelog entry for 8.5, which per the issue deprecates React Router's own view transition APIs in favour of React's `<ViewTransition>` component; the changelog also covers RSC header and status APIs and security fixes.
- [The Decoherence Trap](https://maevyn.codes/decoherence) — Kristen Maevyn argues that decoherence, the build-up of incompatible models inside a system, is the worst tech debt because it grows with the rate of change, and that AI-generated code accelerates it unless humans actively restore coherence.
- [Announcing TypeScript 7.1 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-beta/) — The beta adds import attributes, source phase imports, an ES2026 target, a new structured API, content mappers for non-TS files, and claims to be faster and lighter than 7.0.
- [Code Review Sucks Now, but It Doesn't Have To](https://just-be.dev/blog/code-review-sucks-now/) — Justin Bennett says agents between author and reviewer make reviews lonely and opaque, and proposes shared planning, shared agent sessions, deviation summaries and linking sessions to commits.
- [What the iPhone Duo means for web development](https://videojs.org/blog/iphone-duo-web-development) — Darius Cepulis tries the Device Posture and Viewport Segments APIs in the foldable iPhone simulator and builds a Video.js player that adapts to the folded layout.
- [Birth and death of a row in Turso's MVCC](https://turso.tech/blog/mvcc-row-lifetime) — Follows one row through Turso's MVCC: INSERT bytecode, a lock-free in-memory version store, commit and fsync to a logical log, replay, checkpoints and the final DELETE, as part of moving past SQLite's single writer.
- [From Use Case to GraphQL Operation: a layered approach for agents](https://magiroux.com/posts/from-use-case-to-graphql-operation) — Marc-Andre Giroux proposes letting agents reach GraphQL data cheapest first: local saved operations, then a searchable persisted-operation index, then building and validating new operations against the schema.

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — The TypeScript compiler; 7.x is the native Go port, and 7.1 beta adds content mappers, a new API and speed and memory gains. · area: build-tooling
- [ts-rust](https://github.com/pingdotgg/ts-rust) — Experimental Rust port of the TypeScript 7 compiler with the same CLI and language server. · area: build-tooling
- [bun](https://bun.sh/) — JavaScript runtime and toolkit; v1.4.3 adds the built-in `bun check` type checker. · area: runtime
- [tsc-ts](https://tsc-ts.dev/) — TypeScript compiler written in TypeScript and compiled to a native executable. · area: build-tooling
- [tsrs](https://blog.cloudflare.com/typescript-rust-port/) — Rust port of TypeScript from Cloudflare and VoidZero, planned for the Oxc toolchain. · area: build-tooling
- [Oxc](https://oxc.rs/) — Rust JavaScript/TypeScript toolchain (parser, linter, transformer) that tsrs will join. · area: build-tooling
- [harness2](https://github.com/google-research/harness2) — Google Research framework for recursive agent harnessing. · area: ai-llm
- [react-native](https://www.npmjs.com/package/react-native) — Cross-platform mobile framework; 0.88 adds web-style events, variable fonts and SceneDelegate with no breaking changes. · area: frontend-ui
- [react-router](https://www.npmjs.com/package/react-router) — React routing library; 8.5 deprecates its view transition APIs for React's `<ViewTransition>`. · area: frontend-ui
- [Turso](https://turso.tech/) — SQLite-compatible database rewritten in Rust with MVCC for concurrent writers. · area: databases-orms
- [Video.js](https://videojs.org/) — Open-source web video player, used here to test foldable-screen layouts. · area: frontend-ui
- [graphql](https://www.npmjs.com/package/graphql) — Reference GraphQL implementation for JavaScript, relevant to the agent GraphQL-operations post. · area: http-networking

## Worth learning next

- How TypeScript type-checking fits into Node.js CI pipelines, and caching it in Docker builds
- MVCC row lifecycles in embedded databases (Turso/SQLite) compared with PostgreSQL

## Source

- Issue on the web: https://bytes.dev/archives/531
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a15ad67a3c6af42)
