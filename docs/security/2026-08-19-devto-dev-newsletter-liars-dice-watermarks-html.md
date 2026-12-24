---
title: "A Liar's Dice bot, AI watermarks, HTML's overdue funeral, and more!"
source: "DEV Community Newsletter"
date: 2026-08-19
topic: security
tags: [agent-security, authorization, mcp, webassembly, digest]
link: "https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-5c26"
gmail_thread: "1a018375673ebc12"
---

## Summary

DEV's weekly top-7 newsletter. The strongest items are about agent security: a deterministic permission engine field-tested against 83 real agents, and IRC-A, an architecture that gives each agent tool call its own short-lived, signed authorisation. The rest cover what Claude's new text watermark can and can't prove, an LLM Liar's Dice opponent that keeps a profile of each player, a planned test of OpenAI's verified-defender access, AI raising the abstraction level of development work, and a C++ UI runtime pitched as an alternative to HTML/CSS/JS for complex apps.

## Key takeaways

- Put a deterministic gate between agents and tools: Agent ToolTrust scores every call through a five-stage pipeline and returns allow, audit, escalate or deny, failing closed on unknown tools, malformed input or engine errors. A covering test design cut 2,490 real-agent runs to 206 with full coverage.
- In agent CI, separate "the model never called the tool" from "the gate decided wrongly" so tests stay strict without going flaky, and spend real-agent runs only on what mocks can't prove.
- Packaging is not authorisation: a plugin manifest only says what a tool can do. IRC-A splits stateless reasoning agents, a gateway that registers capabilities and signs short-lived per-call tokens, and isolated MCP tool servers that hold the credentials and check the token before acting.
- Watermarks are weak evidence either way: a detected watermark doesn't prove all text was AI-written and a missing one doesn't prove a human wrote it; code offers fewer equivalent token choices, and formatting or minification may erase the signal.
- Agent memory can mix facts and opinions: the Liar's Dice opponent keeps engine-computed stats (bluff rate, call accuracy) apart from the model's own, possibly wrong, opinions, which the player can see.

## Links

- [Top 7 Featured DEV Posts of the Week](https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-5c26) — DEV editors' August 18 roundup of seven picked articles, mostly on AI and security, with reader comments.
- [The Next Evolution of Software Developers](https://dev.to/robertobutti/the-next-evolution-of-software-developers-2idh) — AI raises the abstraction level: developers move from writing code to defining intent, orchestrating systems and owning outcomes, so accountability for architecture and reliability becomes the differentiator.
- [The End of Undetectable AI Text? Claude's New Watermark Explained](https://dev.to/sylwia-lask/the-end-of-undetectable-ai-text-claudes-new-watermark-explained-45g2) — Claude's watermark is built in at the model level and said to survive copy-paste and light edits; the author guesses it's a statistical token bias detectable over longer text, and explains why it proves little and is hard to apply to code.
- [I Stopped Trusting AI Agents With Tools. So I Built a Gatekeeper.](https://dev.to/debashish_ghosal/i-stopped-trusting-ai-agents-with-tools-so-i-built-a-gatekeeper-26fb) — Agent ToolTrust, a fail-closed permission engine between agents and tools, tested with 83 real agents across 10 frameworks and no mocks.
- [Agent Plugins Package Capabilities. IRC-A Asks: Who Authorizes Them at Runtime?](https://dev.to/sandrog/agent-plugins-package-capabilities-irc-a-asks-who-authorizes-them-at-runtime-33gg) — A gateway signs bounded, auditable per-execution grants, and credential-holding MCP tool servers verify them, because packaging standards solve portability, not permission.
- [I Built an AI Liar's Dice Opponent That Remembers How You Play](https://dev.to/haoxiang_li_a709204042e6b/i-built-an-ai-liars-dice-opponent-that-remembers-how-you-play-1bgk) — Every model gets the same neutral system prompt; each player's profile combines engine-recalculated stats with the model's visible opinions.
- [OpenAI Says Verified Defenders Get More Access. I'm Going to Test That.](https://dev.to/kenielzep97/openai-says-verified-defenders-get-more-access-im-going-to-test-that-1n82) — A planned blinded N-of-1 test of whether verified security access reduces refusals; a reviewer blocked the benchmark before data collection and an earlier claim was withdrawn.
- [HTML, JavaScript, CSS should have died long ago](https://dev.to/zionsati/html-javascript-css-should-have-died-long-ago-1mm3) — Argues the web stack suits documents but not complex tools like node graphs and timelines, and proposes EffinDOM, a C++ runtime owning layout, input and rendering, with SDKs running via WebAssembly or natively.

## Packages and tools

- [agent-tooltrust](https://github.com/deghosal-2026/agent-tooltrust) — Deterministic, fail-closed permission engine for AI agent tool calls (allow, audit, escalate, deny). · area: security

## Worth learning next

- Per-call, short-lived authorisation tokens for agent tools (capability tokens, MCP servers that hold credentials) as a pattern for your own agent backends.
- Fail-closed policy engines (OPA-style) in front of internal APIs that agents can call.

## Source

- Issue on the web: https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-5c26
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a018375673ebc12)
