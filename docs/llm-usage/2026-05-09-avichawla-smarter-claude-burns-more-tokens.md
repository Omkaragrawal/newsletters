---
title: "A Smarter Claude Model Burns More Tokens, Not Fewer!"
source: "Daily Dose of Data Science"
date: 2026-05-09
topic: llm-usage
tags: [context-engineering, coding-agents, mcp, token-usage, checkpointing, crewai]
link: "https://blog.dailydoseofds.com/p/a-smarter-claude-model-burns-more"
gmail_thread: "19e095730ca7329b"
---

## Summary

The issue reports MCPMark V2 results across 21 backend tasks where a stronger Claude model used about 54% more tokens, and explains why: the cost comes from what a coding agent must discover about the backend (tables, RLS policies, storage buckets, auth providers, edge functions) before it can build. With Supabase's MCP, an OAuth question returns the whole auth docs, state has to be pieced together from several partial calls, some config isn't queryable at all, and identical error codes for platform and code failures send the agent into code-fix loops; a smarter model just tries harder to fill those gaps. InsForge, an open-source agent-oriented backend, returns the whole topology in one ~500-token CLI call, splits guidance into four narrow skills, and gives structured JSON with semantic exit codes. On the same full-stack RAG app, Supabase took 10.4M tokens and 10 manual interventions versus 3.7M and none. A second item covers CrewAI 1.14's automatic checkpointing of flow methods.

## Key takeaways

- Agent token cost is dominated by context discovery, not model intelligence: a better model facing ambiguous tools spends more on exploration and retries, so fix the tool surface rather than expecting the model to compensate.
- Give agents one compact, structured snapshot of system state up front (schema, auth, storage, functions) instead of many partial list calls; the same full-stack build fell from 10.4M to 3.7M tokens.
- Scope skills and docs narrowly so only the relevant guidance loads (schema work, debugging, frontend SDK, integrations), rather than one broad skill that triggers on everything.
- Distinguish failure sources in errors: a 401 that could mean platform rejection or code bug makes the agent rewrite correct code; semantic exit codes and structured JSON stop that loop.
- Checkpoint long agent flows at method boundaries so a mid-run failure resumes instead of re-spending tokens; CrewAI 1.14 also allows forking from any saved state with lineage.

## Links

- [InsForge/InsForge](https://github.com/InsForge/InsForge) — Open source, Docker self-hostable backend (database, auth, storage, functions, AI models) designed for coding agents to operate, with a topology CLI and narrowly scoped skills. (not read: fetch limit)
- [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework; v1.14 adds event-triggered checkpoints for every flow method, one-line resume, forking and a TUI to browse checkpoints. (not read: fetch limit)

## Packages and tools

- [InsForge](https://github.com/InsForge/InsForge) — Agent-native open source backend alternative to Supabase. · area: devops-infra
- [Supabase](https://github.com/supabase/supabase) — Postgres-based backend platform; its MCP server returns broad docs and partial state. · area: databases-orms
- [crewai](https://github.com/crewAIInc/crewAI) — Python multi-agent framework; 1.14 adds automatic flow checkpointing and forking. · area: ai-llm
- [MCPMark](https://github.com/eval-sys/mcpmark) — Benchmark of agent tasks through MCP servers, used for the token comparison. · area: ai-llm

## Worth learning next

- Write a "describe system" endpoint or CLI command for your own services that agents can call once instead of probing.
- Error design for machine consumers: stable codes that separate auth, platform and application failures.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/a-smarter-claude-model-burns-more
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e095730ca7329b)
