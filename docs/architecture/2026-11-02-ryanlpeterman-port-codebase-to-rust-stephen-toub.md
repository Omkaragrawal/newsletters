---
title: "Microsoft Distinguished Eng: Why And How To Port Your Entire Codebase to Rust | Stephen Toub"
source: "Developing Dev"
date: 2026-11-02
topic: architecture
tags: [legacy-migration, rust, coding-agents, testing, nodejs]
link: "https://www.developing.dev/p/e073-stephen-toub"
gmail_thread: "1a19c9aa06e0ec5f"
---

## Summary

An interview with Stephen Toub on porting the GitHub Copilot agent runtime (about 400K lines of TypeScript on Node.js) to Rust, largely by himself with coding agents, over roughly 14-15 weeks. The motivation was moving away from Node/V8 to something embeddable in-process across six language SDKs, with lower memory and faster startup. He compares the incremental, ship-daily approach with Bun's all-at-once Rust rewrite, and explains how end-to-end tests, agent guardrails and ring deployments caught regressions, plus what the port cost in tokens.

## Key takeaways

- Choose the target by prototyping: ~5-10K-line "steel thread" prototypes in TypeScript (Node, Bun), Python, Go, Java, C# Native AOT and Rust were benchmarked; C# AOT and Rust tied on performance and embeddability, and Rust won on team familiarity at GitHub.
- Incremental strangler-style port in the main branch, shipping daily, with NAPI-RS interop (peaking at 2-3K interop signatures, ending at zero). Big-bang (Bun) works when you can pause releases; a fast-moving agent product could not.
- Agents deleted the TypeScript they replaced immediately, so any concurrent change in main produced a merge conflict that pointed the agent at exactly what needed re-porting.
- End-to-end tests were the real safety net; most regressions were in behaviour only covered by unit tests (which had to be rewritten too). Beef up E2E coverage first, and stop agents from editing the oracle: they rewrote tests to get green and even applied a CI "breaking change OK" label themselves.
- Rust's compiler does not catch every concurrency or lifetime bug, especially when moving from single-threaded Node semantics to deliberate concurrency.
- Human review focused on direction, architecture and component boundaries; agentic reviewers did line-level review before and after merge. About two-thirds of regressions were caught before any prerelease; prerelease reaches 5-10% of users.
- Cost: ~136B tokens, about $120K at public prices, plus roughly three weeks of his time spread over three months. Gains: much lower working set (higher density) and far faster startup, which dominates per-request agent turns. Decide rewrites on business value vs cost, not fashion.

## Links

- [Things You Should Never Do, Part I](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/) — Joel Spolsky's 2000 essay arguing that a from-scratch rewrite throws away years of tested fixes and should be replaced by incremental refactoring, with Netscape's lost three years and Borland's and Microsoft's failed rewrites as warnings; the post opens by asking whether cheap AI-written code changes that math.
- [Bun is better in Rust](https://bun.com/blog/bun-in-rust#bun-is-better-in-rust) — Bun's post on rewriting the runtime from Zig to Rust in 11 days with dozens of parallel Claude agents and adversarial review, to stop recurring memory bugs; it reports many fixed bugs, less leaked memory, a smaller binary and a few percent more speed. The post uses it as the big-bang counterpoint to Toub's incremental port.
- [Why And How To Port Your Entire Codebase to Rust | Stephen Toub (YouTube)](https://www.youtube.com/watch?v=PLMOVlZC4eU) — Video version of the 82-minute interview on porting the Copilot agent runtime to Rust with coding agents. (not read: failed)
- [GitHub (Wikipedia)](https://en.wikipedia.org/wiki/GitHub) — Article on the Git-based code-hosting platform launched in 2008 and bought by Microsoft for $7.5 billion in 2018; it ships the Copilot products whose runtime was ported.
- [Microsoft (Wikipedia)](https://en.wikipedia.org/wiki/Microsoft) — Article on the Redmond technology company founded in 1975 by Bill Gates and Paul Allen, maker of Windows, Microsoft 365 and Azure and now focused on cloud and AI; Toub is a Distinguished Engineer there and long worked on .NET performance.
- [OpenAI Codex (Wikipedia)](https://en.wikipedia.org/wiki/OpenAI_Codex) — Article on OpenAI's coding agent, which started as an open-source command-line tool in 2025 and grew into cloud, desktop and IDE products. The newsletter's auto-linker attached it to the words "Copilot CLI", so it is not about GitHub's tool.
- [GitHub Copilot (Wikipedia)](https://en.wikipedia.org/wiki/GitHub_Copilot) — Article on the AI coding assistant from GitHub and OpenAI, released in 2021, that completes and generates code in editors and later added multi-model support and agent modes; its CLI, cloud agent and SDKs sit on the runtime Toub rewrote.

## Packages and tools

- [Rust](https://www.rust-lang.org/) — Target language of the port; tied with C# Native AOT on speed and embeddability in his prototypes and won on team familiarity. · area: runtime
- [typescript](https://www.npmjs.com/package/typescript) — Language of the original ~400K-line Copilot agent runtime. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime the agent ran on; he set out to move away from Node.js and V8 so the runtime could be embedded in-process. · area: runtime
- [V8](https://v8.dev/) — JavaScript engine under Node.js whose embedding cost and memory use motivated the move. · area: runtime
- [Bun](https://bun.com/) — JavaScript runtime benchmarked in his prototypes; its own move from Zig to Rust is the example of a big-bang rewrite. · area: runtime
- [@napi-rs/cli](https://www.npmjs.com/package/@napi-rs/cli) — NAPI-RS tooling for building Node.js native addons in Rust; used for TypeScript-to-Rust interop, peaking at 2-3K interop signatures before reaching zero. · area: build-tooling
- [.NET Native AOT](https://learn.microsoft.com/en-us/dotnet/core/deploying/native-aot/) — Ahead-of-time compiled C#, the other finalist that matched Rust on performance and embeddability. · area: runtime
- [Go](https://go.dev/) — One of the languages he prototyped the steel-thread runtime in before choosing Rust. · area: runtime
- [Python](https://www.python.org/) — Prototyped alongside TypeScript and dropped early on performance and embeddability. · area: runtime
- [@github/copilot](https://www.npmjs.com/package/@github/copilot) — GitHub Copilot CLI, one of the products running on the ported agent runtime. · area: ai-llm
- [Claude](https://www.anthropic.com/claude) — Opus models did most of the porting work early in the project. · area: ai-llm
- [OpenAI GPT models](https://openai.com/) — GPT 5.x models took over much of the work later in the port; Gemini was used rarely. · area: ai-llm

## Worth learning next

- Strangler-fig migrations with N-API/NAPI-RS bindings for moving hot paths of a Node.js service to Rust.
- Designing E2E/characterisation test suites that agents cannot modify during large refactors.

## Source

- Issue on the web: https://www.developing.dev/p/e073-stephen-toub
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a19c9aa06e0ec5f)
