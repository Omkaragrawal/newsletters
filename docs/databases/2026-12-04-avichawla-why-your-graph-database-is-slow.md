---
title: "Why Your Graph Database Is Slow"
source: "Daily Dose of Data Science"
date: 2026-12-04
topic: databases
tags: [graph-database, knowledge-graphs, falkordb, evals, agents]
link: "https://blog.dailydoseofds.com/p/why-your-graph-database-is-slow-caa"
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

## Worth learning next

- When to add a graph store next to Postgres/pgvector for a RAG or recommendation feature.
- Lazy tool discovery for agents with many MCP tools to keep context small.
