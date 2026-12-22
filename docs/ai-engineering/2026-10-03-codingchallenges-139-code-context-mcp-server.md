---
title: "Coding Challenge #139 - Code Context MCP Server"
source: "Coding Challenges"
date: 2026-10-03
topic: ai-engineering
tags: [mcp, code-search, hybrid-search, vector-search, agent-memory]
link: "https://codingchallenges.substack.com/p/coding-challenge-139-code-context"
gmail_thread: "1a100ccbc1bd6753"
---

## Summary

A ten-step build challenge (made with Oracle) for a "code context" server: ingest repositories, chunk them at function and class boundaries, add semantic and hybrid search, incremental re-indexing, a call graph with blast-radius queries, and serve it all over MCP to coding agents. It then adds self-maintained module wiki pages, episodic and distilled memory, and usage feedback in ranking. The reference stack uses Oracle AI Database 26ai for in-database embeddings, hybrid search and SQL property graphs, but any stack works.

## Key takeaways

- Chunk at function, method and class boundaries (Tree-sitter); for files that will not parse, fall back to 60-line windows with 10 lines of overlap so boundaries do not cut relevant code in half. Record the commit SHA on every chunk.
- Drop matches below a cosine similarity of about 0.3: when results feed a model, a bad match is worse than none.
- Hybrid search with reciprocal rank fusion combines keyword and vector rankings instead of trying to compare their scores; exact identifier searches should return the definition above its many call sites.
- Re-index only files changed since the last indexed commit and delete symbols of removed or renamed files; orphaned chunks point at code that no longer exists. Keep a full-rebuild escape hatch.
- A call graph answers "what calls this", "what does this call" and blast radius to 3 hops with distance, which grep cannot do reliably (comments and docstrings fool it).
- MCP tool descriptions are effectively prompts: test in a session without filesystem access and watch which tool the client picks.
- Store wiki citations as foreign keys to symbols so pages go stale automatically when cited code changes; cap usage-feedback boosts at 20% and halve feedback weight every 30 days so popular results cannot take over.

## Packages and tools

- [Tree-sitter](https://tree-sitter.github.io/) — Incremental parser with grammars for most languages, used to find function and class boundaries. · area: build-tooling
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) — Tool for calling an MCP server's tools by hand (`npx @modelcontextprotocol/inspector`). · area: ai-llm
- [Oracle AI Database 26ai](https://www.oracle.com/database/free/) — Database used in the reference stack for in-database ONNX embeddings, HNSW vector indexes, hybrid search and SQL property graphs. · area: databases-orms

## Worth learning next

- Building the same server in TypeScript with Postgres, pgvector and full-text search fused by RRF
- Writing MCP tool descriptions that models choose correctly

## Source

- Issue on the web: https://codingchallenges.substack.com/p/coding-challenge-139-code-context
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a100ccbc1bd6753)
