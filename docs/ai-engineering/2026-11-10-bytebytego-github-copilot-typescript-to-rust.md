---
title: "How GitHub Used AI to Port Copilot From TypeScript to Rust in Record Time"
source: "ByteByteGo"
date: 2026-11-10
topic: ai-engineering
tags: [ai-coding, multi-agent, legacy-migration, rust, performance]
link: "https://blog.bytebytego.com/p/how-github-used-ai-to-port-copilot"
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

## Worth learning next
- Calling native code from Node.js with N-API or napi-rs, and keeping heavy work off the event loop.
- The strangler-fig pattern for incremental migrations in backend services.
- Orchestrating parallel coding agents with git worktrees and a single build queue.
