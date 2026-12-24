---
title: "OpenClaw's Memory Is Broken. Here's how to fix it"
source: "Daily Dose of Data Science"
date: 2026-02-18
topic: ai-engineering
tags: [agent-memory, knowledge-graphs, graphrag, hybrid-search, sqlite]
link: "https://blog.dailydoseofds.com/p/openclaws-memory-is-broken-heres"
gmail_thread: "19c6d27404c69631"
---

## Summary

The post explains why OpenClaw's memory degrades as it grows: memories live in Markdown files and are retrieved by similarity search, so the agent finds related text but can't reason over relationships ("Alice manages auth" plus a later question about auth permissions). It describes the current design (about 400-token chunks with 80-token overlap, vectors in SQLite via sqlite-vec, keyword search with FTS5) and its pain points, then shows how the open-source Cognee plugin adds a knowledge-graph layer that extracts entities and relationships from the same Markdown files and recalls context by graph traversal.

## Key takeaways

- Vector search returns similar text, not structure; questions that need a chain of facts (permissions issue → auth team → managed by Alice) need entities and edges, so a graph can traverse to the answer.
- Typical failure modes of flat agent memory: facts lost during context compaction, cross-project bleed in search results, no relationships, no provenance (when or where a fact came from), and no per-user or per-dataset isolation.
- A cheap local memory stack: Markdown as the source of truth, chunks of ~400 tokens with 80 overlap, embeddings in SQLite (`sqlite-vec`) and lexical search in FTS5, which together give hybrid retrieval.
- The Cognee plugin augments rather than replaces: on startup it indexes MEMORY.md and memory/*.md (hash-based change detection skips unchanged files), auto-recalls graph context before each run and re-indexes changes after.
- Keep the human-readable files as the record and treat the graph as a derived index you can rebuild.

## Links

- [Cognee](https://github.com/topoteretes/cognee) — Open-source memory engine that builds knowledge graphs from documents and conversations, with a Docker setup and an OpenClaw integration plugin. (not read: fetch limit)

## Packages and tools

- [Cognee](https://github.com/topoteretes/cognee) — Knowledge-graph memory engine; runs locally on port 8000 in Docker and plugs into OpenClaw. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal agent whose memory is Markdown files plus hybrid search. · area: ai-llm
- [sqlite-vec](https://github.com/asg017/sqlite-vec) — SQLite extension for storing and querying vector embeddings. · area: databases-orms
- [SQLite FTS5](https://www.sqlite.org/fts5.html) — SQLite's full-text search module, used for keyword retrieval. · area: databases-orms

## Worth learning next

- When to add a graph layer to RAG: multi-hop questions, entity-heavy domains, provenance requirements.
- Hybrid search in SQLite or Postgres (pgvector plus full-text) for a Node.js agent's memory.
- Memory isolation per tenant or project in agent backends.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/openclaws-memory-is-broken-heres
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c6d27404c69631)
