---
title: "Bytes: AI's Love Language"
source: "Bytes"
date: 2026-05-22
topic: nodejs
tags: [digest, programming-languages, coding-agents, agent-security, npm, supply-chain-security]
link: "https://bytes.dev/archives/489"
gmail_thread: "19e50e37f2b0fc3d"
---

## Summary

Bytes #489 leads with Zero, a new systems language from Vercel's Chris Tate that is designed for coding agents rather than humans. Inspired by Zig and Rust, it bets on one obvious way to do things, a large standard library, machine-readable tooling output and explicit effects. The Cool Bits cover Deno's Claw Patrol firewall for agents, local models in Zed, Google's open-source Ax agent runtime, TanStack Start deferred hydration, Expo SDK 56, npm staged publishing, the new GitHub Copilot app, DiffsHub and Chrome's modern web guidance skill for AI.

## Key takeaways

- An "agent-first" language optimises for what an agent needs: few idioms to choose between, a stdlib that avoids dependency hunting, diagnostics and size reports as structured data, and side effects that are explicit so they can be inspected.
- npm staged publishing adds an approval step before a package version goes live on the registry, a useful extra gate against hijacked tokens and supply-chain worms.
- Agent security is turning into its own product layer: Deno's Claw Patrol acts as a firewall in front of what agents can do.
- It is still open whether agent-friendly features land in new languages like Zero or get folded into existing runtimes and toolchains.

## Links

### The main thing

- [Zero](https://zerolang.ai/) — Home page of Zero, a systems programming language built for agents, inspired by Zig and Rust. (not read: fetch limit)
- [Zero standard library](https://zerolang.ai/standard-library) — Zero's broad stdlib, meant to cover most needs without third-party libraries. (not read: fetch limit)
- [Zero diagnostics](https://zerolang.ai/diagnostics) — How Zero's tooling exposes diagnostics, graphs, facts, size reports and repair metadata as structured output. (not read: fetch limit)

### Cool bits

- [Claw Patrol](https://deno.com/blog/clawpatrol) — Deno's new security firewall for AI agents. (not read: fetch limit)
- [Local AI in Zed](https://zed.dev/blog/local-ai-in-zed) — How to run local models inside the Zed editor, with some quirks, to save on API costs. (not read: fetch limit)
- [Ax](https://github.com/google/ax) — Google's newly open-sourced distributed agent runtime. (not read: fetch limit)
- [TanStack Start deferred hydration](https://tanstack.com/start/latest/docs/framework/react/guide/deferred-hydration) — Guide to deferring hydration to cut start-up time on large pages. (not read: fetch limit)
- [Expo SDK 56](https://expo.dev/changelog/sdk-56) — Expo release with performance work, React 19.2 support and a production-ready Expo UI. (not read: fetch limit)
- [npm staged publishing](https://docs.npmjs.com/staged-publishing) — npm docs for the new feature that adds an approval step before packages go live. (not read: fetch limit)
- [GitHub Copilot app](https://github.com/github/app) — GitHub's own agentic coding app for Copilot. (not read: fetch limit)
- [DiffsHub](https://diffshub.com/) — Pierre Computer Co's viewer for large GitHub diffs that would otherwise choke the browser. (not read: fetch limit)
- [Modern web guidance](https://developer.chrome.com/docs/modern-web-guidance) — The Chrome team's skill that teaches AI agents current web platform best practices. (not read: fetch limit)

## Packages and tools

- [Zero](https://zerolang.ai/) — Agent-first systems language from Vercel's Chris Tate, inspired by Zig and Rust. · area: runtime
- [Claw Patrol](https://deno.com/blog/clawpatrol) — Deno's security firewall for AI agents. · area: security
- [Zed](https://zed.dev/) — Rust code editor; now supports running local models. · area: cli-terminal
- [Ax](https://github.com/google/ax) — Google's open-source distributed agent runtime. · area: ai-llm
- [TanStack Start](https://tanstack.com/start) — Full-stack React framework; adds deferred hydration. · area: web-frameworks
- [Expo](https://expo.dev/) — React Native framework; SDK 56 adds React 19.2 and production-ready Expo UI. · area: frontend-ui
- [npm](https://docs.npmjs.com/staged-publishing) — Registry adds staged publishing with an approval step before release. · area: build-tooling
- [GitHub Copilot app](https://github.com/github/app) — GitHub's standalone agentic coding app. · area: ai-llm
- [DiffsHub](https://diffshub.com/) — Viewer for very large GitHub diffs. · area: utilities

## Worth learning next

- Enabling staged publishing and trusted publishing for packages you maintain on npm
- Sandboxing and permission layers for coding agents (what a firewall for agents actually blocks)
- What makes an API or codebase easy for agents to use: structured errors and machine-readable diagnostics

## Source

- Issue on the web: https://bytes.dev/archives/489
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e50e37f2b0fc3d)
