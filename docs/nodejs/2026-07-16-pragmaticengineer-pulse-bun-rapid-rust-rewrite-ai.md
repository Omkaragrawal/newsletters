---
title: "The Pulse: What can we learn from Bun's rapid Rust rewrite with AI?"
source: "The Pragmatic Engineer"
date: 2026-07-16
topic: nodejs
tags: [bun, rust, zig, rewrites, ai-assisted-coding, migrations]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-what-can-we-learn-from-07f"
gmail_thread: "19f6bee476b2b699"
---

## Summary

A free excerpt from The Pulse on how Jarred Sumner rewrote Bun, about 535K lines of Zig, in Rust in 11 days using Anthropic's Fable model and up to 64 parallel agents. It explains why the team wanted memory safety (use-after-free, double-free and leaks from mixing garbage-collected and manually managed memory), walks through each step from a porting guide to green CI, and weighs the roughly $165K token bill against a rewrite that would otherwise have taken three engineers about a year.

## Key takeaways

- The blueprint: about 3 hours of planning distilled into a ~600-line PORTING.md of Zig-to-Rust rules, a trial on three files, two adversarial review sessions per change, then 1,448 files split across agents. The rewrite took ~2 days, fixing ~16,000 compiler errors crate by crate ~12 hours, and getting tests running and passing in CI ~5 days.
- Parallel agents sharing one repo collide (one ran `git stash`, another `git stash pop`, then `git reset --hard`); the fix was banning git commands other than committing specific files, and sharding into 4 worktrees with 16 agents each.
- The porting rules kept Bun's design: no tokio, rayon or async fn, Bun owns its event loop and syscalls, everything stays callbacks and state machines, and borrow-checker workarounds get a `PORT NOTE` comment rather than raw pointers.
- Cost at API prices was about $165K (5.9B uncached input tokens, 690M output tokens, 72B cached input reads), roughly one US engineer's annual base pay, for work that would have frozen features for a year.
- Preconditions for repeating it: an engineer who knows the codebase deeply, an extremely robust test suite as the oracle, and willingness to spend heavily on tokens; plan with the strongest model and use cheaper ones for coding and review to cut cost.
- Bun now has 22M monthly downloads and powers tools like Claude Code and OpenCode, so stability fixes in the runtime matter beyond Bun's own users.

## Links

- [Bun in Rust (Bun blog)](https://bun.com/blog/bun-in-rust) — Jarred Sumner's detailed post on why and how Bun moved from Zig to Rust with Fable: the memory-bug list, the porting guide, the agent workflow and the token cost. (not read: fetch limit)

## Packages and tools

- [Bun](https://bun.com) — JavaScript runtime, bundler, test runner and npm-compatible package manager; now rewritten from Zig to Rust for memory safety. · area: runtime

## Worth learning next

- What makes a test suite good enough to act as the oracle for an AI-driven migration.
- Patterns for running many coding agents on one repo: worktrees, file ownership, banned commands.
- Rust ownership basics (RAII and Drop) and why they remove use-after-free and double-free bugs.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-what-can-we-learn-from-07f
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f6bee476b2b699)
