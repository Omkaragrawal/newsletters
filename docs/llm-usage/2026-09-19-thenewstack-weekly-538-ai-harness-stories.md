---
title: "The 5 biggest AI stories"
source: "The New Stack"
date: 2026-09-19
topic: llm-usage
tags: [agent-harness, code-review, mcp, ai-coding, ai-news]
link: ""
gmail_thread: "1a0b9c82fc21ba1f"
---

## Summary

Weekly Update issue 538. The editor's note argues that the week's five most-read stories (Zed's new code-collaboration tool, an OpenRouter routing feature, an Anthropic UI change, a coding-agent benchmark and a caching tutorial) are all about the same thing: the harness around a model that supplies context, connects tools, routes work and checks results. With Vercel's AI Gateway reporting a 23.2% drop in average token price in August (the third monthly fall in a row), the money is moving from inference to that harness. The essential-reads list adds pieces on agents leaving notes for themselves, Intel's sub-1.58-bit weight format, AI fluency, AI code sprawl, MCP permissions and a podcast on Git infrastructure for agent traffic. Event and webinar promos are left out.

## Key takeaways

- Cheaper tokens shift the value to the harness: context supply, tool wiring, routing and result checking are where vendors now compete.
- Agent-written code is breaking the pull-request model: Zed disabled PRs on its own repo and bets on shared threads (Delta), and Harness says teams see 10x (some claim 50x) more PRs from agents, overwhelming reviewers.
- An agent's own notes to its future self are an injection surface: memory the model writes can steer later runs just like untrusted input.
- MCP security is mainly an identity and permissions problem: agent identities, standing credentials and access scope need redesign.
- AI code sprawl can be held back by architecture rules enforced in CI (the piece uses pytest-archon for Python).

## Links

All links in the email were tracking redirects that could not be resolved, so the items below have no URL.

- Zed launches Delta because agents made pull requests obsolete — Zed turned off pull requests on its own codebase and put Delta, built on shared threads, into public beta as an alternative to GitHub-style review (not read: from issue text).
- OpenRouter gives companies more control over where requests are processed — a routing feature for choosing where model requests run (not read: from issue text).
- Vercel AI Gateway token prices — the gateway's data showing the average price per token fell 23.2% in August (not read: from issue text).
- OpenAI's models learned to leave notes for their future selves — argues the overlooked prompt injection is the one an agent writes to itself in its own memory (not read: from issue text).
- Intel squeezed a 1.58-bit LLM down to 1.485 bits without changing a weight — Intel's BITCOS format compresses ternary weights by exploiting zero-heavy distributions, speeding GPU decoding by up to 27% (not read: from issue text).
- Your organization prioritized AI adoption, but you need AI fluency — proposes a hub-and-spoke operating model for rolling AI into enterprise workflows (not read: from issue text).
- Stop AI code sprawl before it destroys your software design — on comprehension debt and enforcing executable architecture rules in CI (not read: from issue text).
- Why MCP security is about a permissions overhaul — covers agent identities, standing credentials and access scope for MCP (not read: from issue text).
- TNS episode: Harness rebuilt its Git repository for nonstop AI agent traffic — Harness field CTO Martin Reynolds on the review bottleneck and rebuilding Git infrastructure for agents (not read: from issue text).

## Packages and tools

- [Zed](https://zed.dev/) — Code editor whose team launched Delta, a thread-based alternative to pull requests · area: cli-terminal
- [OpenRouter](https://openrouter.ai/) — Model routing API that added controls over where requests are processed · area: ai-llm
- [Vercel AI Gateway](https://vercel.com/ai-gateway) — Unified gateway to many model providers; reported falling average token prices · area: ai-llm
- [pytest-archon](https://pypi.org/project/pytest-archon/) — Pytest plugin for asserting architecture rules (import boundaries) in tests · area: testing

## Worth learning next

- Treat agent memory files as untrusted input in any agent you build.
- Scope MCP server credentials per agent and per task instead of standing tokens.
- Enforce module boundaries in CI for a Node.js codebase (for example dependency-cruiser) as agents write more code.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0b9c82fc21ba1f)
