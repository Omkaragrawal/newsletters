---
title: "Token Spend Out of Control? The Case for Smarter Routing"
source: "ByteByteGo"
date: 2026-06-08
topic: ai-engineering
tags: [model-routing, llm-cost, ai-gateway, coding-agents, prompt-caching, case-study]
link: "https://blog.bytebytego.com/p/token-spend-out-of-control-the-case"
gmail_thread: "19ea7c686fdcb4df"
---

## Summary

ByteByteGo explains why LLM agents get expensive and how model routing controls the bill, with a case study of Kilo, an open-source coding agent, based on a conversation with its co-founders. Agents cost far more than chat because they loop, resend the whole growing context (instructions, tool schemas, tool results, reasoning) every step, fire requests with no human brake and default to frontier models. A router fixes the "which model" part: one unified entry point to many providers, plus a decision that either maps a known task signal to a model or predicts difficulty from the request. Kilo routes on the agent's current mode (plan, code, debug) through its Gateway, and its Q1 2026 numbers show most savings come from keeping routine work off the top model.

## Key takeaways

- Agent cost compounds: context grows each loop step (a session can go from a few thousand to 100k+ tokens per request) and the agent calls the model as fast as software allows; frontier models often cost 10x+ more than small ones for the same work.
- Split a router into two concerns: a single entry point that translates one request format to every provider, and a decision layer that picks the model.
- Route on a signal you already have (task type or agent mode) as a cheap, debuggable lookup; only fall back to a learned difficulty classifier when there is no signal, since it needs training data and upkeep.
- Kilo: auto-routing cut average cost per request by about a third, 80-90% of requests didn't need a frontier model, the balanced tier was over 10x cheaper per request than the top tier, and forcing routine traffic to top-tier models would have cost about $87k more in a quarter.
- Caching alone doesn't fix volume: even with 80%+ cache reuse Kilo's spend stayed high because uncached context and request counts were large; use caching and routing together.
- Switching model families mid-task forces dropping provider-specific reasoning traces, which can cost some quality on the next step.
- Budget AI like infrastructure: cheaper tokens drive more usage, so fix a monthly budget, log tokens per request tagged by task and feature, and optimise the groups that dominate token totals, not request counts.

## Links

- [RouteLLM (GitHub)](https://github.com/lm-sys/RouteLLM) — UC Berkeley/Anyscale router framework; the cited study cut cost by about half while keeping 95% of frontier quality by sending only hard requests to the strong model. (not read: fetch limit)
- [Kilo Gateway](https://kilo.ai/gateway) — Kilo's routing gateway in front of 500+ models, with bring-your-own provider keys. (not read: fetch limit)
- [Auto Model Tiers (Kilo docs)](https://kilo.ai/docs/contributing/architecture/auto-model-tiers) — How Kilo maps agent modes to models per tier, served remotely so models can change without client updates. (not read: fetch limit)

## Packages and tools

- [Kilo Code](https://kilo.ai) — Open-source AI coding agent whose modes drive model routing · area: ai-llm
- [RouteLLM](https://github.com/lm-sys/RouteLLM) — Framework for training and serving LLM routers between strong and weak models · area: ai-llm
- [OpenRouter](https://openrouter.ai) — Unified API across many model providers · area: ai-llm
- [Cline](https://github.com/cline/cline) — Open-source coding agent cited as using similar routing ideas · area: ai-llm
- [Aider](https://github.com/Aider-AI/aider) — Terminal pair-programming agent cited alongside · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor cited as using model routing · area: ai-llm

## Worth learning next

- Building a small model router in a Node.js service: unified request format plus a task-type lookup table
- Per-request token logging and cost attribution by feature
- Prompt caching layout versus routing, and when each pays off

## Source

- Issue on the web: https://blog.bytebytego.com/p/token-spend-out-of-control-the-case
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ea7c686fdcb4df)
