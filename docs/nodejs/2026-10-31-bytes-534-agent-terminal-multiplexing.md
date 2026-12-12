---
title: "Bytes: The masculine urge to multiplex everything"
source: "Bytes"
date: 2026-10-31
topic: nodejs
tags: [bytes, javascript, coding-agents, databases]
link: "https://bytes.dev/archives/534"
gmail_thread: "1a18e67bbeaf2246"
---

## Summary

Bytes #534 leads with Rex, a new terminal multiplexer in public beta, built on libghostty with a client/server model. It lets scripts and AI agents read output from one terminal session and send input to another. A sponsored section explains why database timestamps can mislead queue workers. The rest is a round-up of links: using agents to shrink Next.js bundles, a fast JavaScript HTML parser, a guide to React internals, the token cost of front-end frameworks, and agent version control built on CRDTs.

## Key takeaways

- A multiplexer joins several streams into one channel. Rex's named sessions can be controlled by commands and APIs, so one coding agent can send prompts to and approve commands in another.
- Sessions keep running on the host after you disconnect, so you can pick up the same work from another device. It also shows program progress and "blocked" states so you can see which terminal needs attention.
- A transaction's timestamp can stay fixed while wall-clock time moves on, and a transaction that starts first can commit last.
- So a worker that advances a cursor by creation time can skip rows that commit later. Use commit-ordered sequences or overlap windows for polling queues.
- Other links: a JavaScript HTML parser with source offsets and CSS selectors (the issue says 3–6x faster; its own README claims 2–4x), research on which front-end frameworks cost the most tokens for AI agents, and hierarchical byte-level networks as an alternative to tokens.

## Links

### The Main Thing

- [Public testing is beginning (Rex)](https://www.superlogical.com/updates/public-testing-beginning) — Superlogical's update that Rex, its terminal replacement with persistent sessions and responsive remote connections, has entered public testing on macOS, with Linux and Windows clients in progress; it is free, needs no account and can be self-hosted.
- [About Ghostty: libghostty](https://ghostty.org/docs/about#libghostty) — Explains Ghostty's goal of being fast, feature-rich and native at once, with Swift and GTK front ends over a shared `libghostty` core that other terminal projects (such as Rex) can embed.

### Cool Bits

- [Ship less JavaScript in Next.js with your AI agent](https://nextjs.org/blog/ship-less-javascript-with-ai) — Next.js 16.4 adds a `next-bundle-optimizer` agent skill that reads Turbopack's module graph to find bad imports, defer heavy components and improve tree shaking, plus an updated interactive Bundle Analyzer.
- [Hunger beats tenure: advice for junior engineers](https://felixrieseberg.com/hunger-beats-tenure-advice-for-junior-engineers/) — Felix Rieseberg says coding interviews no longer give signal on his team and urges juniors to win by finding business impact, prototyping fast and pitching one clear idea.
- [Introducing Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) — Google's new frontier model, pitched on cybersecurity (finding, validating and patching vulnerabilities) and long-horizon work, rolling out first to trusted partners at the previous model's price.
- [lukeed/html](https://github.com/lukeed/html) — A fast JavaScript HTML parser with source offsets and CSS selector queries, plus a mutable variant for editing attributes, text and children; the README claims 2 to 4x faster than other JS parsers.
- [From Tokens to Bytes I: scaling hierarchical networks (Cartesia)](https://www.cartesia.ai/blog/from-tokens-to-bytes-part-1) — Cartesia's H-Nets replace fixed tokenization with learned dynamic chunking of raw bytes and report matching a 3B Transformer with about 10x less compute and data, with gains on code and other domains.
- [tibo and poteto scrapbook](https://tiboandpoteto.com/) — A tongue-in-cheek, auto-updated scrapbook of public exchanges between two tech leads at rival AI labs, with team counters for fans.
- [The AI cost of JavaScript frameworks](https://nolanlawson.com/2026/10/28/the-ai-cost-of-javascript-frameworks/) — Nolan Lawson has agents build the same Pokemon app in many frameworks and compares cost, time, lines of code and Lighthouse scores; Hono plus htmx and Astro were cheapest, SvelteKit and Angular the most expensive.
- [Understanding React internals](https://www.alexandretrotel.org/articles/understanding-react-internals) — A deep guide to how React works underneath, from the scheduler and lanes to server serialization and hydration, written from reading React's source.
- [Building fine-grained version control for agents with Rust and Durable Objects](https://delta.dev/blog/fine-grained-version-control-for-agents) — Antonio Scandurra describes DeltaDB, which streams every human and agent edit into one causal graph of CRDT deltas, uses copy-on-write B+ trees for fast state, and runs one Durable Object per thread synced over WebSockets.

## Packages and tools

- [Rex](https://www.superlogical.com/updates/public-testing-beginning) — Terminal multiplexer and terminal app built on libghostty with a client/server model and programmable sessions; now in public beta. · area: cli-terminal
- [Ghostty](https://ghostty.org/) — Fast native terminal emulator whose `libghostty` core powers Rex. · area: cli-terminal
- [tmux](https://github.com/tmux/tmux) — Classic terminal multiplexer that Rex is compared against. · area: cli-terminal
- [Codex CLI](https://github.com/openai/codex) — OpenAI's terminal coding agent; Rex can let it drive another agent's session. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, used in the issue's agent-to-agent example. · area: ai-llm
- [next](https://www.npmjs.com/package/next) — Next.js framework; 16.4 adds the `next-bundle-optimizer` agent skill and Bundle Analyzer updates. · area: web-frameworks
- [@lukeed/html](https://www.npmjs.com/package/@lukeed/html) — Fast HTML parser with source offsets, CSS selectors and a mutable variant. · area: utilities
- [hono](https://www.npmjs.com/package/hono) — Small multi-runtime web framework; with htmx it was the cheapest stack in the AI framework-cost test. · area: web-frameworks
- [htmx](https://www.npmjs.com/package/htmx.org) — HTML-attribute driven interactivity library, paired with Hono in the cost test. · area: frontend-ui
- [react](https://www.npmjs.com/package/react) — UI library whose scheduler, lanes and hydration internals are explained in the linked guide. · area: frontend-ui
- [DeltaDB](https://delta.dev/blog/fine-grained-version-control-for-agents) — Fine-grained, CRDT-based version control for human and agent edits built on Rust and Durable Objects. · area: devops-infra

## Worth learning next

- Building reliable polling workers in Node.js over PostgreSQL: why `created_at` cursors skip rows, and using `FOR UPDATE SKIP LOCKED` or an outbox table instead.
- Change data capture (Debezium to Kafka) as a commit-ordered alternative to timestamp polling.
- Orchestrating several coding agents from scripts (tmux-style session control) in a local dev workflow.

## Source

- Issue on the web: https://bytes.dev/archives/534
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a18e67bbeaf2246)
