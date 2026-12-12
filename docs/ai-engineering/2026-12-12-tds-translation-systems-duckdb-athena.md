---
title: "TDS Daily: 40 translation systems, one hard test (plus DuckDB vs Athena on 316 GB)"
source: "Towards Data Science"
date: 2026-12-12
topic: ai-engineering
tags: [agents, context-engineering, local-llms, duckdb, evaluation]
link: "https://towardsdatascience.com/i-tested-40-translation-systems-local-llms-kept-up-until-the-hard-cases/"
---

## Summary

A Towards Data Science daily digest. The headline pieces test 40 translation systems (local LLMs keep up until the hard cases), benchmark DuckDB against Athena v3 on 316 GB of TPC-DS Parquet, and list eight silent bugs in AI agent harnesses. A featured New Stack piece explains why giving agents more data can make them less reliable.

## Key takeaways

- More context isn't always better: in Chroma's 2025 "Context Rot" report every one of 18 models got worse as input grew. Agents feel it most, because one task can make a dozen retrieval calls and an early mistake carries forward.
- The suggested fixes: combine keyword and vector search, rank in phases and select passages rather than whole documents, and measure relevance and sufficiency separately.
- Local LLMs can match hosted translation systems on easy text; the gap shows on hard cases, so evaluate on the hard tail, not the average.
- DuckDB is being benchmarked against Athena at hundreds of GB of Parquet, a sign that single-node engines are a real option before reaching for a managed query service.
- Agent harnesses fail silently; the featured article catalogues eight such bugs with fixes (worth reading in full).

## Worth learning next

- Hybrid search (BM25 plus vectors) with reranking for a RAG feature, and separate metrics for relevance and sufficiency.
- Try DuckDB on S3 Parquet exports as a cheap analytics path next to Athena.
