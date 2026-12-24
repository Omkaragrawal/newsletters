---
title: "Cut OpenClaw Costs by 95%"
source: "Daily Dose of Data Science"
date: 2026-02-14
topic: llm-usage
tags: [agent-costs, open-weights, context-engineering, telegram, llm-cost]
link: "https://blog.dailydoseofds.com/p/cut-openclaw-costs-by-95"
gmail_thread: "19c598310e496c48"
---

## Summary

The issue argues for running always-on personal agents on a cheaper open-weight model instead of a frontier model. The authors moved their OpenClaw setup to MiniMax M2.5, which they report at 80.2% on SWE-Bench Verified, 76.3% on BrowseComp and 76.8% on BFCL tool calling, with only about 10B active parameters and a cost of roughly $1 per hour at 100 tokens per second. It walks through installing OpenClaw, choosing the model, using a provider API key or coding plan, and connecting a Telegram bot, then describes the three agents they run (an engineer, a morning research digest, a brand-style illustrator). The opening section promotes Acontext, an open-source context store for agents. Both the model section and the Acontext section read as sponsored, so treat the benchmark and cost claims as vendor numbers.

## Key takeaways

- For long-running autonomous agents the token bill, not model quality, is often the constraint; an open-weight model near frontier coding scores can cut cost by an order of magnitude for automation work, while frontier models stay the choice for the hardest tasks.
- Active parameters matter for self-hosting: a mixture-of-experts model with about 10B active parameters (229B total) needs far less compute per token, though the full model still needs serious hardware to run locally.
- Agent plumbing is mostly non-model work: conversation storage, file storage, context compression, converting message formats between OpenAI and Anthropic, and monitoring; a shared context backend lets agents built on different frameworks share sessions, files and skills.
- Store messages in their original form and compress or trim only on retrieval, so you can change summarisation strategy later without losing history.
- Chat apps like Telegram make a cheap control surface for personal agents (create a bot with BotFather, paste the token), but an always-on agent with tools needs careful secret handling and sandboxing.

## Links

- [Cut OpenClaw Costs by 95%](https://blog.dailydoseofds.com/p/cut-openclaw-costs-by-95) — The issue itself, with screenshots of the setup and the three agents. (not read: fetch limit)
- [Acontext (GitHub)](https://github.com/memodb-io/Acontext) — Open-source "context data platform" for agents: store and fetch messages across OpenAI and Anthropic formats, reusable sandboxed skills, a persistent virtual disk and a dashboard for replaying agent runs. (not read: fetch limit)
- [MiniMax M2.5 announcement](https://www.minimax.io/news/minimax-m25) — MiniMax's release post for M2.5, an agent-oriented model with coding, search and tool-calling benchmark results. (not read: fetch limit)
- [OpenClaw](https://openclaw.ai) — Official site with the installer for the open-source personal agent. (not read: fetch limit)
- OpenClaw YouTube masterclass (30 minutes) — The authors' video on building a first agent and scaling to ten collaborating agents. (not read: link not resolved)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source, self-hosted personal AI agent reachable from chat apps such as Telegram. · area: ai-llm
- [MiniMax M2.5](https://www.minimax.io/news/minimax-m25) — Open-weight MoE model (about 10B active, 229B total parameters) tuned for long-horizon agentic coding and tool use. · area: ai-llm
- [Acontext](https://github.com/memodb-io/Acontext) — Open-source context store for agents: sessions, format conversion, skills and a shared virtual disk. · area: ai-llm
- [Vercel AI SDK](https://www.npmjs.com/package/ai) — TypeScript toolkit for LLM apps, listed among frameworks Acontext works with. · area: ai-llm
- [Claude Agent SDK](https://www.npmjs.com/package/@anthropic-ai/claude-agent-sdk) — Anthropic's SDK for building agents on Claude Code's harness, also listed as compatible. · area: ai-llm
- [smolagents](https://github.com/huggingface/smolagents) — Hugging Face's small Python agent library, also listed as compatible. · area: ai-llm
- [Agno](https://github.com/agno-agi/agno) — Python framework for multi-agent systems, also listed as compatible. · area: ai-llm

## Worth learning next

- Model routing: send routine agent steps to a cheap model and escalate hard ones to a frontier model, with cost tracking per task.
- Storing LLM conversation history in Postgres with a provider-neutral message schema, which is the part Acontext abstracts.
- Securing an always-on agent: least-privilege tool access, secrets outside the prompt, and sandboxed execution.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/cut-openclaw-costs-by-95
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c598310e496c48)
