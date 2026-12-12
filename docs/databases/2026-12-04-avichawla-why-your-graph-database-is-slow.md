---
title: "Why Your Graph Database Is Slow"
source: "Daily Dose of Data Science"
date: 2026-12-04
topic: databases
tags: [graph-database, knowledge-graphs, falkordb, evals, agents]
link: "https://blog.dailydoseofds.com/p/why-your-graph-database-is-slow-caa"
gmail_thread: "1a23e0407496661f"
---

## Summary

Explains why pointer-chasing graph databases slow down on multi-hop queries and how FalkorDB instead stores the graph as a sparse adjacency matrix and runs traversals as GraphBLAS matrix operations. It covers OpenCypher usage, JavaScript UDFs, and multi-tenant graphs per instance. Two side pieces cover on-demand tool discovery to cut agent prompt size and multi-turn conversational evals with DeepEval.

## Key takeaways

- Traditional graph DBs traverse one pointer per hop, so multi-hop queries over thousands of entities compound memory lookups.
- Matrix approach: friends-of-friends is F x F; entry F^2[a, b] counts the 2-hop paths between a and b. Sparse matrix formats store only existing edges, and SIMD/GraphBLAS parallelise the work.
- Vendor-reported benchmark vs Neo4j: median 55 ms vs 577 ms, p99 136 ms vs about 47 s, 42% less memory (treat as vendor numbers).
- FalkorDB speaks OpenCypher, supports JavaScript UDFs (plus a FLEX library for fuzzy matching, cleaning, stats) and thousands of isolated graphs in one instance for SaaS tenancy.
- Knowledge graphs complement vector search: embeddings capture similarity, graphs capture explicit relationships needed for multi-hop agent questions.
- Tool-definition bloat: a search_tools/run_tool gateway pattern cut input tokens about 70% in a 90-tool test versus loading all tool schemas each call.
- Multi-turn evals: test whole conversations (consistency, compliance across turns) rather than single responses, e.g. with DeepEval's conversational test cases and natural-language metrics.

## Links

- [FalkorDB](https://github.com/FalkorDB/FalkorDB) — Multi-tenant property graph database (SSPLv1) that stores graphs as GraphBLAS sparse matrices and answers OpenCypher queries, aimed at GraphRAG and LLM knowledge graphs; it calls itself the first queryable property graph database built on sparse matrices.
- [DeepEval](https://github.com/confident-ai/deepeval) — Apache-2.0, Pytest-style framework for unit-testing LLM apps (agents, voice agents, chatbots, RAG) with metrics such as G-Eval and task completion; the README's newest item is a metric backed by a model that returns calibrated probabilities instead of text.

## Packages and tools

- [FalkorDB](https://github.com/FalkorDB/FalkorDB) — Graph database that stores graphs as sparse adjacency matrices and runs traversals as GraphBLAS linear algebra; speaks OpenCypher, supports JavaScript UDFs and many isolated graphs per instance. · area: databases-orms
- [GraphBLAS](https://graphblas.org/) — Standard API for graph algorithms expressed as sparse linear algebra, which FalkorDB uses under the hood. · area: databases-orms
- [Neo4j](https://neo4j.com/) — Pointer-traversal graph database used as the comparison baseline in the vendor's benchmark. · area: databases-orms
- [DeepEval](https://github.com/confident-ai/deepeval) — Open-source LLM evaluation framework; the issue uses `ConversationalTestCase` and `ConversationalGEval` to score whole multi-turn conversations. · area: testing
- [Redis Context Engine](https://redis.io/docs/latest/develop/ai/context-engine/) — Sponsored item: a gateway that keeps a catalog of tool definitions and exposes `search_tools` and `run_tool`, so agents load tool schemas on demand. · area: ai-llm

## Worth learning next

- When to add a graph store next to Postgres/pgvector for a RAG or recommendation feature.
- Lazy tool discovery for agents with many MCP tools to keep context small.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/why-your-graph-database-is-slow-caa
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23e0407496661f)
