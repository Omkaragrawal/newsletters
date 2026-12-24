---
title: "Bytes: Zed's not dead"
source: "Bytes"
date: 2026-05-02
topic: nodejs
tags: [digest, code-editors, coding-agents, supply-chain-security, javascript]
link: "https://bytes.dev/archives/483"
gmail_thread: "19de54e89f92c9be"
---

## Summary

Bytes #483 leads with Zed reaching 1.0 after five years and more than 1,000 releases. Zed is a Rust editor from the creators of Atom and Electron that skips the browser engine for its own GPU-rendered UI framework, GPUI, and adds parallel agents, the Agent Client Protocol for tools like Claude Code and Codex, and DeltaDB, a CRDT sync engine with operation-level history. The rest covers the Cursor TypeScript SDK, Remix 3 beta, Astro 6.20, a type-safe IaC framework from Alchemy, and another Shai-Hulud worm hit on Intercom's npm package. The spot-the-bug is a classic `||` versus `??` mistake.

## Key takeaways

- `a || default` treats `0`, `""` and `false` as missing; use `a ?? default` (nullish coalescing) when zero or empty is a valid value, as in a `minSpendCents: 0` rule that silently became 5000.
- Supply-chain worms keep hitting popular npm packages (this time Intercom's): pin versions, use lockfiles, and watch install scripts and new maintainers.
- Coding agents are becoming infrastructure: the Cursor SDK lets you call its agents from CI pipelines and backend services, not only from the editor.
- Zed's bet is that a browser engine caps editor performance; GPUI plus a CRDT engine gives speed and character-level undo across collaborators.

## Links

### The main thing

- [Zed 1.0](https://zed.dev/blog/zed-1-0) — Zed's announcement of its 1.0 release after five years of development. (not read: fetch limit)
- [Atom](https://atom-editor.cc/) — The earlier editor from the same team. (not read: fetch limit)
- [Electron](https://www.electronjs.org/) — The cross-platform framework the Zed team created for Atom and later rejected. (not read: fetch limit)
- [GPUI](https://www.gpui.rs/) — Zed's in-house GPU-accelerated Rust UI framework. (not read: fetch limit)
- [Parallel agents in Zed](https://zed.dev/blog/parallel-agents) — Running several coding agents at once inside the editor. (not read: fetch limit)

### Cool bits

- [Where the goblins came from](https://openai.com/index/where-the-goblins-came-from/) — OpenAI's retrospective on GPT-5.1's odd "goblin mode" behaviour. (not read: fetch limit)
- [Resend chart component](https://resend.com/changelog/chart-component) — Resend's email editor gains a chart component. (not read: fetch limit)
- [Cursor TypeScript SDK](https://cursor.com/blog/typescript-sdk) — Invoke Cursor's coding agents programmatically from CI, backends or your own product. (not read: fetch limit)
- [spawn-agent](https://github.com/millionco/spawn-agent) — Aiden Bai's open-source TypeScript library for spawning agents. (not read: fetch limit)
- [Alchemy v2](https://v2.alchemy.run/) — Type-safe infrastructure-as-code framework built on Effect. (not read: fetch limit)
- [Remix 3 beta preview](https://remix.run/blog/remix-3-beta-preview) — First beta of Remix 3. (not read: fetch limit)
- [Introducing Electric Agents](https://electric.ax/blog/2026/04/29/introducing-electric-agents) — Kyle Matthews (Electric) argues most people build agents the wrong way and introduces Electric's approach. (not read: fetch limit)
- [Astro 6.20](https://astro.build/blog/astro-620/) — Adds an SVG optimizer and an experimental logger. (not read: fetch limit)
- [Intercom's npm package compromised in supply chain attack](https://socket.dev/blog/intercom-s-npm-package-compromised-in-supply-chain-attack) — Socket on another Shai-Hulud worm compromise. (not read: fetch limit)

## Packages and tools

- [Zed](https://zed.dev/) — Rust code editor with GPUI, parallel agents and ACP; reached 1.0 · area: build-tooling
- [Cursor SDK](https://cursor.com/blog/typescript-sdk) — TypeScript SDK to run Cursor agents from code · area: ai-llm
- [spawn-agent](https://github.com/millionco/spawn-agent) — Spawn coding agents from TypeScript · area: ai-llm
- [Alchemy](https://v2.alchemy.run/) — Effect-based type-safe IaC in TypeScript · area: devops-infra
- [Remix](https://remix.run/) — Web framework; 3.0 beta preview released · area: web-frameworks
- [Astro](https://astro.build/) — Web framework; 6.20 adds SVG optimizer and experimental logger · area: web-frameworks
- [Resend](https://resend.com/) — Email API; editor gains chart component · area: http-networking
- [Electric](https://electric.ax/) — Sync engine team now shipping Electric Agents · area: ai-llm

## Worth learning next

- Audit a Node.js codebase for `||` defaults on numeric or boolean config and replace them with `??`.
- npm supply-chain hygiene: lockfiles, `npm ci`, disabling install scripts, and tools like Socket.

## Source

- Issue on the web: https://bytes.dev/archives/483
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19de54e89f92c9be)
