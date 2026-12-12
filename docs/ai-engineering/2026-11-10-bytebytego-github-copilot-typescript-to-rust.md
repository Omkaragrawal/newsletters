---
title: "How GitHub Used AI to Port Copilot From TypeScript to Rust in Record Time"
source: "ByteByteGo"
date: 2026-11-10
topic: ai-engineering
tags: [ai-coding, multi-agent, legacy-migration, rust, performance]
link: "https://blog.bytebytego.com/p/how-github-used-ai-to-port-copilot"
gmail_thread: "1a1c650d933406bd"
---

## Summary
GitHub moved the shared Copilot agent runtime from TypeScript on Node.js to a Rust library, porting about 430K lines of production code, with mostly one developer running fleets of AI agents over a few months. The old design forced every SDK consumer to start a separate Node process with roughly 100 MB of overhead plus inter-process calls. The port was done one component at a time inside the live codebase, guarded by end-to-end tests and multi-model agent review. The result was large drops in latency and memory, for about $120K in token costs.

## Key takeaways
- Embedding a Node/V8 runtime as a sidecar process costs memory, startup time, IPC overhead and failure coupling, which matters once many clients share a host.
- Incremental in-place porting (one component per PR, a thin cross-language wrapper, old code deleted in the same change) avoids a risky big-bang switchover and keeps feature work going.
- Order the work by dependencies: stateless helpers with good tests first, then stateful parts, tools and integrations, with session orchestration last.
- A coordinating agent can split a huge file into tasks for child sessions on separate branches, but builds and tests must be serialized or they overwhelm the machine.
- Review used several models to compare old and new code line by line, while humans focused on architecture, interface contracts and risk.
- Regressions came from subtle behavior changes (integer vs decimal values, empty strings, time zones, error handling, cancellation, and blocking Node's main thread), so protected end-to-end tests are the real specification.
- Translate first and redesign later; mixing the two increases bugs, time and token cost. The port cut one client lifecycle from 5.25 s to 292 ms and peak memory in a 10-client test from about 1.4 GB to 126 MB.

## Links

- [Migrating the GitHub Copilot runtime to Rust, using Copilot](https://github.blog/ai-and-ml/generative-ai/migrating-the-github-copilot-runtime-to-rust-using-copilot/) — GitHub's own post and the article's only source. It explains that the Copilot agent runtime moved from TypeScript on Node.js to about 800,000 lines of Rust written mostly by agents, ported in place one component at a time over 128 incrementally shipped PRs, and that in-process client, session and turn setup fell from 5.25 s to 292 ms while ten concurrent clients dropped from 1,383 MB to 126 MB.

## Packages and tools

- [Rust](https://www.rust-lang.org/) — Systems language chosen for the new standalone runtime library because of its low overhead and predictable resource use. · area: runtime
- [TypeScript](https://www.typescriptlang.org/) — Language of the original runtime; about 430K lines of production TypeScript passed through the migration. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime the old Copilot engine ran on; each SDK client had to start a Node and V8 process, costing about 100 MB at minimum. · area: runtime
- [V8](https://v8.dev/) — JavaScript engine whose start-up and memory cost disappear once apps load the Rust library in process. · area: runtime
- [GitHub Copilot CLI](https://www.npmjs.com/package/@github/copilot) — Copilot's command-line agent, used with the Copilot app to run the fleet of porting agents. · area: ai-llm
- [GitHub Copilot SDK](https://github.com/github/copilot-sdk) — SDK that lets other applications talk to Copilot; it originally sat on top of the CLI process, which drove the rewrite. · area: ai-llm
- [GitHub Copilot code review](https://docs.github.com/en/copilot/concepts/agents/code-review) — Automated reviewer that, with other review bots, checked every commit of the port. · area: ai-llm

## Worth learning next
- Calling native code from Node.js with N-API or napi-rs, and keeping heavy work off the event loop.
- The strangler-fig pattern for incremental migrations in backend services.
- Orchestrating parallel coding agents with git worktrees and a single build queue.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-github-used-ai-to-port-copilot
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c650d933406bd)
