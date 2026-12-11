---
title: "Microsoft Distinguished Eng: Why And How To Port Your Entire Codebase to Rust | Stephen Toub"
source: "Developing Dev"
date: 2026-11-02
topic: architecture
tags: [legacy-migration, rust, coding-agents, testing, nodejs]
link: "https://www.developing.dev/p/e073-stephen-toub"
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

## Worth learning next

- Strangler-fig migrations with N-API/NAPI-RS bindings for moving hot paths of a Node.js service to Rust.
- Designing E2E/characterisation test suites that agents cannot modify during large refactors.
