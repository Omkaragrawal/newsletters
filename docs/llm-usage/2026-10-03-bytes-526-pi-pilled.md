---
title: "Bytes #526: Pi Pilled"
source: "Bytes"
date: 2026-10-03
topic: llm-usage
tags: [agent-harness, coding-agents, esm, javascript, typescript]
link: "https://bytes.dev/archives/526"
gmail_thread: "1a0fdeec0ae19481"
---

## Summary

This Bytes issue leads with Pi 1.0, a minimalist open-source TypeScript agent harness loved by developers who like to customise their tools, and its new durable agents, Codemode and virtual models. The short items cover OpenAI DevDay, Git 2.56, Preact 11, MSW 3 going pure ESM, Effect 4.0, Gemini 4 Argon and a few essays. The Spot the Bug section is a classic `Array.prototype.sort` comparator mistake.

## Key takeaways

- Pi keeps its core tiny (no MCP until v0.99) and exposes an extension API, so you extend it with packages or by prompting it to extend itself; only Pi and OpenCode are open source among the major multi-model harnesses.
- Pi Durable runs long-lived cloud agents that survive crashes, with durable state in SQLite and JSONL and a small adapter for your own runtime and storage.
- Codemode lets the model write scripts that run in a QuickJS sandbox and call tools directly, transforming results there instead of spending tokens on every intermediate value.
- Virtual models are extensions behind the `/model` picker that route each query (for example with a classifier) to different real models to trade speed for cost.
- Bug of the week: a `sort` comparator must return a number; `(a, b) => a.price > b.price` returns a boolean and sorts wrongly, `(a, b) => a.price - b.price` is correct.
- Effect 4.0 is a ground-up rewrite claimed 5x smaller, 6.4x faster and using 86% less memory; MSW v3 now ships pure ESM only.

## Links

- [Pi 1.0](https://earendil.com/posts/pi-1-0/) — Release post for version 1.0 of the Pi agent harness. (not read: from issue text)
- [Pi Durable](https://earendil.com/posts/pi-durable/) — Post introducing the package for crash-surviving long-running agents. (not read: from issue text)
- [OpenAI DevDay 2026 recap](https://openai.com/index/devday-2026-recap/) — OpenAI's summary of its DevDay launches, including the Decisions API, Dots and a new GPT model. (not read: from issue text)
- [Highlights from Git 2.56](https://github.blog/open-source/git/highlights-from-git-2-56/) — GitHub's tour of the Git release, including work on flattening merge topologies. (not read: from issue text)
- [So you want to make a bot](https://www.jplhomer.org/posts/so-you-want-to-make-a-bot/) — A short guide to building your own personal agent. (not read: from issue text)
- [Preact 11](https://preactjs.com/blog/preact-11/) — Release post: new hydration system, automatic ref forwarding and better React compatibility after six years of work. (not read: from issue text)
- [Introducing MSW 3.0](https://mswjs.io/blog/introducing-msw-3.0) — Mock Service Worker's major release, now pure ESM. (not read: from issue text)
- [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/) — Google's announcement of its new frontier model. (not read: from issue text)
- [New HTML and CSS features for your design system](https://zeroheight.com/blog/new-html-and-css-features-you-should-be-using-in-your-design-system/) — Overview of recent HTML and CSS features worth adopting in design systems. (not read: from issue text)
- [AI is still in its terminal era](https://wattenberger.com/thoughts/ai-is-still-in-its-terminal-era/) — Visual essay arguing AI interfaces are still at the command-line stage. (not read: from issue text)
- [Effect 4.0](https://effect.website/blog/releases/effect/40) — Release notes for the rewritten Effect TypeScript library. (not read: from issue text)

## Packages and tools

- [Pi](https://earendil.com/posts/pi-1-0/) — Minimalist, extensible open-source TypeScript agent harness with TUI, CLI and SDK; 1.0 adds durable agents, Codemode and virtual models. · area: ai-llm
- [preact](https://www.npmjs.com/package/preact) — Small React-compatible UI library; v11 brings a new hydration system and automatic ref forwarding. · area: frontend-ui
- [msw](https://www.npmjs.com/package/msw) — Mock Service Worker for API mocking in tests; v3 is ESM only. · area: testing
- [effect](https://www.npmjs.com/package/effect) — Typed TypeScript library for effects, errors and concurrency; v4 is a full rewrite. · area: utilities
- [webmcp-react](https://github.com/agentcathq/webmcp-react) — Adds WebMCP support to React sites so agents can call them directly; Zod-first. · area: ai-llm
- [Git](https://git-scm.com/) — Version control; 2.56 released. · area: build-tooling

## Worth learning next

- Migrating a Node.js test suite to ESM-only dependencies such as MSW 3
- Code-execution tool patterns (sandboxed scripts calling tools) to cut agent token use

## Source

- Issue on the web: https://bytes.dev/archives/526
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0fdeec0ae19481)
