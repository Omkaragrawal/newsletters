---
title: "Creator of TypeScript: 10x Faster Typescript, Why AI Won't Replace SWEs | Anders Hejlsberg"
source: "The Peterman Pod (Ryan Peterman)"
date: 2026-08-17
topic: nodejs
tags: [typescript, typescript-go, compilers, concurrency, ai-and-jobs, podcast]
link: "https://www.developing.dev/p/creator-of-typescript-10x-faster"
gmail_thread: "1a00fdb01abb53f9"
---

## Summary

Ryan Peterman interviews Anders Hejlsberg (creator of Turbo Pascal, C# and TypeScript) about TypeScript 7, the native port of the compiler from TypeScript to Go. He explains why the compiler was first self-hosted in JavaScript, why the team ported rather than rewrote, why Go beat Rust for this codebase, and how little LLMs helped in the migration. The second half covers why incumbent languages get stronger with AI, when JavaScript on the backend makes sense, why fast tooling matters more with agents, his pushback on popular AI predictions, staying hands-on as a very senior IC, and a book recommendation. The full transcript is in the email.

## Key takeaways

- The 10x speedup has two sources: native code removes JavaScript's roughly 2-3x compute penalty, and Go gives shared-memory concurrency, which JS lacks (web workers can only pass serialised copies), so the compiler can finally use every core.
- Port, don't rewrite: porting keeps the same algorithms, errors and edge-case behaviour that the ecosystem depends on; rewrites "are often toxic" because you never get back to exactly what you had.
- Go won over Rust because the existing code assumes garbage collection and closures, and the compiler is full of cyclic structures (parent pointers, recursive types, symbol references) that Rust's borrow checker resists; Rust would not have produced better code or concurrency gains.
- For large migrations, ask AI to write a deterministic translation tool instead of translating the code directly: the randomness is confined to one program you can validate, and every run gives the same output. The team hand-wrote the scanner and parser, used a syntactic TS-to-Go translator, then fixed types by hand with occasional AI help.
- "Don't ask AI for the answer, ask it for a program that computes the answer" (his example: a trip expense split the model got wrong, which a generated spreadsheet would get right).
- Fast type checking matters more with agents: many background agents run the compiler constantly, often through LSP, for semantic search and renames that grep can't do safely; a two-minute check per edit is crippling.
- Backend JS/TS is fine when the ecosystem gets you there faster; a web server is mostly an orchestrator of I/O, so measure before assuming native code is needed. TypeScript is now the most-used language on GitHub, and AI tools default to it because types help models and let them check code without running it.
- AI favours incumbent languages (more training data), and the bar for a new language keeps rising (language service, debuggers, profilers, libraries). Replacing juniors removes the pipeline for seniors; the job shifts from typing code to reviewing agents' work.
- Feature growth slows compilers: TypeScript 6 runs at about half the speed of 1.5 while doing far more, and projects reach millions of lines (VS Code is about 2.3M).

## Links

- [The episode on the web (Developing Dev)](https://www.developing.dev/p/creator-of-typescript-10x-faster) — Show notes with timestamps and full transcript; the YouTube, Spotify and Apple Podcasts links in the email are tracking redirects. (not read: fetch limit)
- [microsoft/typescript-go](https://github.com/microsoft/typescript-go) — The native Go port of the TypeScript compiler and language service discussed in the episode. (not read: fetch limit)
- Algorithms + Data Structures = Programs (Niklaus Wirth) — His top book pick: light on maths, rich in examples on data structures and building a simple compiler with error recovery; learning hash tables from it made Turbo Pascal's compiler twice as fast. Out of print, available as a PDF. (not read: fetch limit)

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — The TypeScript compiler; version 7 is the native Go port with about 10x faster builds · area: build-tooling
- [typescript-go](https://github.com/microsoft/typescript-go) — Native Go implementation of the TypeScript compiler and language service · area: build-tooling
- [esbuild](https://www.npmjs.com/package/esbuild) — Fast bundler often used to strip types while tsc only type-checks · area: build-tooling
- [@swc/core](https://www.npmjs.com/package/@swc/core) — Rust-based transpiler used the same way · area: build-tooling
- [Flow](https://github.com/facebook/flow) — Meta's OCaml-based JavaScript type checker that lost out to TypeScript, partly because contributors had to learn OCaml · area: build-tooling
- [Bun](https://github.com/oven-sh/bun) — JavaScript runtime cited as an example of a large AI-assisted language migration · area: runtime
- [GitHub Copilot](https://github.com/features/copilot) — First responder the TypeScript team assigns to newly logged issues · area: ai-llm

## Worth learning next

- Try the TypeScript 7 native preview (tsgo) on a Node.js backend repo and compare `tsc --noEmit` times in CI.
- Shared-memory concurrency in Go vs worker_threads and SharedArrayBuffer in Node.js.
- Codemods and deterministic migration tools (for example AST transforms) generated with AI help, for large refactors.

## Source

- Issue on the web: https://www.developing.dev/p/creator-of-typescript-10x-faster
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a00fdb01abb53f9)
