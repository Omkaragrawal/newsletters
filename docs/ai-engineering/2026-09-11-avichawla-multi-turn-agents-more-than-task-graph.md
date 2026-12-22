---
title: "Why Multi-turn Agents Need More Than a Task Graph"
source: "Daily Dose of Data Science"
date: 2026-09-11
topic: ai-engineering
tags: [agents, agent-memory, session-state, semantic-caching, tracing]
link: "https://blog.dailydoseofds.com/p/why-multi-turn-agents-need-more-than"
gmail_thread: "1a08d3f65e1d97ce"
---

## Summary

Two partner pieces. The first explains semantic response caching (Redis LangCache): embed incoming questions and return a stored answer for close paraphrases, skipping the LLM call entirely. The main piece shows why graph-based agent frameworks break in multi-turn chat (a second message replays the first answer) and builds an e-commerce support agent with CrewAI's experimental conversational flows: per-turn execution reset, session state, an intent router, private vs visible outputs and a session-level trace.

## Key takeaways

- Separate three lifetimes: run state (completed nodes, cached method outputs) must reset every turn; conversation history and domain data (e.g. `last_order_id`) persist across turns in a session; memory holds facts that outlive the session.
- The replay bug: reusing one flow instance keeps its "completed methods" record, so turn two returns turn one's output; restoring a checkpoint by session ID can also bring back the old message. Per-method persistence can even restore a mid-run snapshot.
- Store sessions outside the process once you have multiple workers, because consecutive turns can land on different instances.
- Route each turn before the expensive path: order lookup gets DB access, carrier-delay questions get web research, clarifications only read history. Use deterministic rules where intent is explicit and give the LLM router a default and fallback route. A router only pays off when expensive routes are uncommon.
- Keep intermediate agent work (queries, tool results, dead ends) in a private event record and trace, and put only the final reply in the history the next turn reads; still cap history with a window, token budget or rolling summary.
- Trace at session level so you can see a conversation drifting even when every run "succeeds", and always finalize the trace on exits, timeouts and abandoned sessions.
- Semantic caching removes input tokens, output tokens and decode time on a hit (2.2 s and ~760 tokens vs 0.37 s and zero tokens in their run), but needs tuned similarity thresholds, TTLs, tenant isolation and monitoring for wrong matches. Prefix caching, by contrast, still makes a model call.

## Links

- [Why Multi-turn Agents Need More Than a Task Graph](https://blog.dailydoseofds.com/p/why-multi-turn-agents-need-more-than) — The issue itself; links to CrewAI's conversational-flows docs, its GitHub repo and the demo code repository are tracking redirects only (not read: from issue text).
- [Redis LangCache](https://redis.io/langcache/) — Managed semantic cache for LLM responses with access scopes, TTL/eviction and monitoring (partner) (not read: from issue text).

## Packages and tools

- [CrewAI](https://github.com/crewAIInc/crewAI) — Python agent framework; experimental conversational flows (`handle_turn`, `ConversationState`, `RouterConfig`, deferred trace finalization) in v1.15.6 · area: ai-llm
- [Redis LangCache](https://redis.io/langcache/) — Semantic response cache that returns stored answers for paraphrased questions · area: ai-llm
- [FastAPI](https://fastapi.tiangolo.com) — Python web framework used to expose the flow through an AG-UI endpoint · area: web-frameworks
- [SQLite](https://www.sqlite.org) — Database behind the demo's order-management API · area: databases-orms

## Worth learning next

- Designing session storage for a chat agent in Node.js (Redis or Postgres keyed by session ID) with history summarization.
- Semantic caching with pgvector or Redis and how to choose a safe similarity threshold.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/why-multi-turn-agents-need-more-than
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a08d3f65e1d97ce)
