---
title: "LightRAG or GraphRAG? Let your questions decide"
source: "newline"
date: 2026-12-29
topic: ai-engineering
tags: [graphrag, rag, knowledge-graphs, rag-evaluation, llm-costs]
link: ""
gmail_thread: "1a2c14a1d7746c7e"
---

## Summary

A guide to choosing between vector RAG, LightRAG and Microsoft GraphRAG by the whole operating cycle (build, query, refresh and removal) rather than the indexing bill. Both graph systems use an LLM to extract entities and relationships; GraphRAG also clusters entities into communities and writes a report for each. The email lays out a fair benchmark setup, maps each retrieval mode to a question shape, and compares update costs; the full article with sample questions is on newline's site.

## Key takeaways

- Let the question mix pick the architecture: routine facts from one passage suit plain vector RAG, entity links (a component and the setting it depends on) suit LightRAG when budget is tight, and corpus-wide themes justify GraphRAG's community reports.
- Query-time cost can differ by orders of magnitude: one published comparison puts retrieval at under 100 tokens per query for LightRAG versus about 610,000 for GraphRAG; treat such figures as hypotheses to test on your own corpus and modes.
- Updates are the hidden cost: LightRAG appends new entities and relations (and can skip already-indexed documents by content hash and resume interrupted runs), while GraphRAG builds from the whole dataset, so new knowledge can mean a rebuild plus rewritten community reports.
- Run a fair benchmark: fixed corpus and question set, the same chunking and model settings across all three, and record ingestion tokens, query tokens, latency, answer quality, update and deletion cost, plus corpus version per run.
- Check evidence, not just tidy answers: after deleting a document that shares entities with others, rerun the dependent questions and confirm each answer cites the right sources, timing the deletion's LLM calls separately.
- Mode map: LightRAG has naive (vector), low-level (entities), high-level (themes) and hybrid; GraphRAG has Local, Global, DRIFT (entities plus wider context) and Basic (vector).

## Links

- LightRAG vs GraphRAG: indexing costs and which queries each handles best — The full newline article with four adaptable benchmark questions, the modes to run each through, and the changes that force a LightRAG rebuild. (not read: from issue text; redirect-only link)

## Packages and tools

- [LightRAG](https://github.com/HKUDS/LightRAG) — Graph-based RAG that extracts entities and relations and supports incremental inserts with naive, local, global and hybrid retrieval. · area: ai-llm
- [GraphRAG](https://github.com/microsoft/graphrag) — Microsoft's graph RAG with community detection and reports, and Local, Global, DRIFT and Basic search. · area: ai-llm

## Worth learning next

- Build a small benchmark harness over your own docs that logs tokens, latency and cited sources per question type for vector RAG vs a graph approach.
- Incremental indexing and deletion in RAG pipelines: content hashing, tombstones and re-validation of dependent answers.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2c14a1d7746c7e)
