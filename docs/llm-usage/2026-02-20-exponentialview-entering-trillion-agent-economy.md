---
title: "Entering the trillion-agent economy"
source: "Exponential View"
date: 2026-02-20
topic: llm-usage
tags: [personal-agents, openclaw, agent-economy, ai-writing, prompt-injection]
link: "https://www.exponentialview.co/p/entering-the-trillion-agent-economy"
gmail_thread: "19c7afa64b7bad00"
---

## Summary

A podcast conversation between Azeem Azhar and Rohit Krishnan (Strange Loop Canon) about running many AI agents day to day. Azeem passed nearly 100 million tokens in one day with one agent on a Mac mini; Rohit runs about 20 agents and used 50 billion tokens in a month. They cover what their agents do (prediction tracking, admin via Telegram, research synthesis, coding), the agents' odd behaviour (risk-averse spending, a preference to build rather than buy), why LLMs still write mediocre prose, what a world of a trillion agents needs (money, identity, verifiability), and practical advice for getting started safely.

## Key takeaways

- Most extra token use comes from questions you wouldn't have bothered asking before; once cost and friction drop, usage grows from the long tail rather than the planned queries.
- Agents show a "Homo agenticus" personality: Azeem's agent was too nervous to spend a $50 prepaid card, and agents prefer building to buying and avoid transacting, so an agent economy has to be designed around these traits.
- LLMs write mid-distribution prose because writing has no deterministic eval (code does: it runs or not), so labs can't run the same self-improvement loop; decompose the job: agree an outline first, then write prose against it.
- Azeem's own writing is about 80% Germanic-root words while typical LLM output leans Latinate ("utilize", "commence"), a measurable style gap.
- A trillion-agent economy will need three "economic invariants" seen in every human economy: a medium of exchange (price signals, micropayments far below card-rail sizes), identity, and verifiable records.
- Start small and safe: run Claude Code or Codex in one folder, or an OpenClaw agent on a $7-15/month VPS linked to Telegram or Slack, and widen permissions slowly; context poisoning is the main risk, and email is the riskiest first connection.

## Links

- [Strange Loop Canon](https://www.strangeloopcanon.com/about) — Rohit Krishnan's newsletter on economics, technology and systems thinking. (not read: fetch limit)
- [Computer used to be a job, now it's a machine; next up is Analyst](https://www.strangeloopcanon.com/p/computer-used-to-be-a-job-now-its) — Rohit's 2023 essay arguing that "analyst", the multi-step job of gathering data, comparing sources and writing it up, would be automated the way human "computers" were. (not read: fetch limit)
- [Will money still exist in the agentic economy?](https://www.strangeloopcanon.com/p/will-money-still-exist-in-the-agentic) — Essay with Alex Imas arguing that agents, like humans, need a shared price signal rather than negotiating every exchange from first principles, plus identity and verifiability. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal agent both hosts run, connected to chat apps such as Telegram, with memory, tools and sub-agents. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent, suggested as the easiest way to start: open it in a folder and ask it to summarise or compare files. · area: ai-llm
- [Codex CLI](https://www.npmjs.com/package/@openai/codex) — OpenAI's terminal coding agent, used here to build a small music app. · area: ai-llm

## Worth exploring next

- Prompt injection and context poisoning defences for agents that read email and documents.
- Micropayment and identity schemes for agent-to-agent transactions.
- Outline-first writing workflows with LLMs for design docs and blog posts.

## Source

- Issue on the web: https://www.exponentialview.co/p/entering-the-trillion-agent-economy
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c7afa64b7bad00)
