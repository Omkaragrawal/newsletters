---
title: "Building a Durable Multi-Agent System with LangGraph and LangSmith"
source: "Daily Dose of Data Science"
date: 2026-10-15
topic: ai-engineering
tags: [multi-agent, langgraph, durable-execution, agent-memory, checkpointing]
link: "https://blog.dailydoseofds.com/p/building-a-durable-multi-agent-system"
gmail_thread: "1a13c9e7c798d40f"
---

## Summary

This issue promotes two new parts of the author's agent engineering course and, along the way, lists the production problems that appear once several agents run as one system. Parallel workers turn shared state into a concurrency problem that needs reducers and deterministic merging, and durable runs need checkpoints in Postgres, persistent interrupts and expiring approvals so a paused run can resume after a restart or deploy. The second section shows how to gate writes to agent memory: a classifier model judges each candidate fact's evidence and scope (user, trip or session) before it is stored in a temporal knowledge graph. A final section lists an "AI engineering stack" of layers from model foundations through retrieval, agents, inference optimisation, deployment, evaluation and LLMOps.

## Key takeaways

- Each parallel worker needs private loop state; shared keys written concurrently need reducers so merges are deterministic.
- A failed worker should produce an explicit partial result rather than block the whole run.
- Durable agents need synchronous checkpoints, persisted interrupts, expiring approvals and an atomic decision so approve, reject and expire cannot all resume the same run.
- Paused runs created on an old graph version must stay compatible after a deploy; version the graph.
- Prompt changes need behavioural evaluation gates in the release process, since unit tests miss many regressions.
- Not every extracted fact belongs in long-term memory: "usually prefer aisle" is a user preference, "window seat this time" is trip-scoped, and "flight delayed" is session-only.
- Take user identity from authentication, not the request body, and enforce tenant boundaries on every endpoint.

## Links

### Jev for agent memory

- [Graphiti](https://github.com/getzep/graphiti) — Zep's open-source Python framework for temporal context graphs that agents can query. It stores raw data as episodes, extracts entities and relationships with validity windows, and invalidates old facts rather than deleting them, so current and past state stay searchable.

## Packages and tools

- [LangGraph](https://github.com/langchain-ai/langgraph) — Framework for stateful agent graphs; the course parts use it for parallel specialist workers, reducer-backed shared state, checkpoints and interrupts · area: ai-llm
- [LangSmith](https://www.langchain.com/langsmith) — LangChain's tracing and evaluation platform, used here for evaluation gates on prompt and graph changes · area: observability
- [PostgreSQL](https://www.postgresql.org/) — Relational database used as the checkpoint store so paused agent runs survive restarts and deploys · area: databases-orms
- [Graphiti](https://github.com/getzep/graphiti) — Temporal knowledge-graph memory library that receives only the memory candidates the classifier approves · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine, listed under the inference optimisation layer of the AI engineering stack · area: ai-llm

## Worth learning next

- Compare LangGraph checkpoints with durable workflow engines like Temporal and decide which fits a Node.js backend that needs human approvals.
- Design a memory schema with explicit scope and expiry fields (user, task, session) for an assistant feature.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/building-a-durable-multi-agent-system
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a13c9e7c798d40f)
