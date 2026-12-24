---
title: "Build Agents That Never Forget"
source: "Daily Dose of Data Science"
date: 2026-04-13
topic: ai-engineering
tags: [agent-memory, knowledge-graphs, vector-search, graph-rag, context-window]
link: "https://blog.dailydoseofds.com/p/build-agents-that-never-forget-98a"
gmail_thread: "19d88b50a718595d"
---

## Summary

A first-principles walk through agent memory (a different write-up from the February issue of the same name). LLMs are stateless, and a bigger context window does not fix that: accuracy falls when relevant facts sit mid-context and every token is shared between prompt, documents, history and output. Using Lilian Weng's "agent = LLM + memory + planning + tools" framing and the cognitive split into sensory, working and long-term (episodic, semantic, procedural) memory, it builds memory in layers (an in-RAM message list, markdown files on disk, vector search) and shows what breaks at each one. It ends with Cognee, which combines relational, vector and graph stores behind four async calls, as the layer that handles multi-hop questions.

## Key takeaways

- Skipping memory causes predictable failures: the agent re-asks for known facts, drops state mid-task, repeats mistakes, never accumulates knowledge and fills gaps with hallucinations.
- Layer by layer: a message list grows until old turns silently fall off and dies with the process; markdown files (like CLAUDE.md/MEMORY.md) persist and are editable but force keyword search once memory outgrows the context (2,000 facts is 500K+ tokens); vectors handle synonyms but treat each fact as an isolated point.
- Vector-only memory fails multi-hop questions: "Was Alice's project affected by Tuesday's outage?" needs the bridging fact "Project Atlas uses PostgreSQL", which mentions neither Alice nor Tuesday and so never ranks high.
- Use three complementary stores: relational for provenance and access, vector for meaning, graph for relationships; give every graph node an embedding so you can enter by similarity and exit by traversal.
- Consolidate episodic memories into semantic rules (for example "this user prefers executive summaries"), deduplicate entities across documents, and decay stale nodes while strengthening paths that led to good answers.
- Start design from the question types: similarity-only queries can live with vectors; anything crossing entity boundaries needs graph traversal.

## Links

- [Cognee](https://github.com/topoteretes/cognee) — Open-source memory engine for agents: `add`, `cognify` (classify, chunk by paragraph, extract and deduplicate entities and relations with an LLM, summarise, index into vector and graph stores), `memify` (reweight and prune the graph by usage) and `search` with 14 modes; backends such as Postgres, Qdrant and Neo4j can be swapped in (not read: fetch limit).
- Miller (1956), "The Magical Number Seven, Plus or Minus Two" — The classic result that working memory holds about 7±2 items, used as the analogy for an agent's context (not read: failed; the email only had a tracking link).

## Packages and tools

- [Cognee](https://github.com/topoteretes/cognee) — Agent memory layer combining relational, vector and graph stores with incremental processing and per-dataset permissions · area: ai-llm
- [Qdrant](https://github.com/qdrant/qdrant) — Vector database supported as a Cognee backend · area: databases-orms
- [Neo4j](https://neo4j.com/) — Graph database supported as a Cognee backend · area: databases-orms
- [OpenClaw](https://github.com/openclaw/openclaw) — Personal agent whose markdown checkpoint memory loses earlier facts as context is compacted · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent that keeps memory in CLAUDE.md and MEMORY.md files · area: ai-llm

## Worth learning next

- Build a small Node.js agent memory with Postgres (pgvector) plus a graph table of entity edges, and test a two-hop question.
- Memory consolidation and decay policies (recency, usage weighting) for long-running agents.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-agents-that-never-forget-98a
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d88b50a718595d)
