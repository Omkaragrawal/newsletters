---
title: "GraphRAG: How AI Answers Questions Hidden Across Many Documents"
source: "ByteByteGo"
date: 2026-08-19
topic: ai-engineering
tags: [graphrag, rag, knowledge-graphs, retrieval, agentic-rag, vector-search]
link: "https://blog.bytebytego.com/p/graphrag-how-ai-answers-questions"
gmail_thread: "1a01aad36b20e12c"
---

## Summary

A deep dive on why standard vector RAG answers "local" questions well (who owns the payments retry logic?) but fails on "global" ones whose answer is a pattern across the whole corpus (which failure causes recur most across all postmortems?). It explains how GraphRAG builds a knowledge graph of entities and relationships from documents, clusters it into a hierarchy of communities with pre-written summaries, and then answers with local search (expand from matched entities) or global search (map-reduce over community reports). It closes with the cost and maintenance trade-offs, the cheaper LazyGraphRAG and FastGraphRAG variants, and agentic RAG that picks a retrieval strategy per query.

## Key takeaways

- Vector RAG assumes the answer text looks like the question. That holds for local queries; for global queries nearest-neighbour search returns documents that merely share words like "recurring", and bigger context does not fix it: Microsoft's tests with 8k and 64k tokens of retrieved context still trailed GraphRAG on comprehensiveness and diversity.
- GraphRAG indexing: chunk, have an LLM extract entities and relationships with descriptions, merge duplicates with a second LLM pass, optionally extract claims, run hierarchical Leiden clustering, then write a report for every community at every level. Graph extraction is about 75% of indexing cost, so look there first to cut spend.
- Every entity, relationship and claim keeps a pointer to its source text unit, which is what lets answers cite a specific paragraph.
- Local search: match the query to entity embeddings, then expand in parallel to text units, community reports, neighbour entities, relationships and claims, rank each set and pack one fixed-size context. Global search: shuffle community reports into batches, map each to rated points, reduce the top-rated into the answer. DRIFT blends the two; basic mode is plain top-k vectors.
- The community level you query is a real knob: deeper levels give more thorough answers but cost more time and tokens.
- The index is derived and perishable: new documents mean re-extraction and re-clustering, a real ongoing cost for fast-changing corpora. LazyGraphRAG uses NLP for indexing and skips summaries, bringing indexing to about 0.1% of full GraphRAG and global query cost down by over 700x at similar quality.
- Evidence supports better coverage and sourcing, not better per-claim accuracy: GraphRAG's faithfulness scored about the same as baseline RAG, and vector RAG still wins on local queries.
- LinkedIn's knowledge-graph retrieval over support tickets raised MRR by 77.6% and cut median resolution time by 28.6% in production.
- Agentic RAG routes each query (vectors, global search, SQL, web) but adds an LLM call of latency and cost, and a wrong route makes a good retriever look broken.

## Links

- [Microsoft GraphRAG documentation](https://microsoft.github.io/graphrag/) — Docs for the open-source GraphRAG pipeline: indexing workflow, local, global, DRIFT and basic query modes. (not read: fetch limit)
- [GraphRAG query engine overview](https://microsoft.github.io/graphrag/query/overview) — How the query modes differ and when each applies. (not read: fetch limit)
- [Introducing DRIFT Search](https://microsoft.com/en-us/research/blog/introducing-drift-search-combining-global-and-local-search-methods-to-improve-quality-and-efficiency) — Microsoft Research post on the mode that starts from community reports, generates follow-up questions and answers them with local search. (not read: fetch limit)
- [LazyGraphRAG: Setting a new standard for quality and cost](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/) — Microsoft Research post on deferring all LLM work to query time, with indexing at vector-RAG cost. (not read: fetch limit)
- [Retrieval-Augmented Generation with Knowledge Graphs for Customer Service Question Answering](https://arxiv.org/abs/2404.17723) — LinkedIn's SIGIR 2024 paper that keeps ticket structure and inter-ticket links in a graph; reports the MRR and resolution-time gains. (not read: fetch limit)

## Packages and tools

- [GraphRAG](https://github.com/microsoft/graphrag) — Microsoft's graph-based RAG pipeline with community reports and local, global and DRIFT search. · area: ai-llm
- [LlamaIndex](https://github.com/run-llama/llama_index) — RAG framework; its composite retriever routes between indexes and an auto-routed mode picks a retrieval method per query. · area: ai-llm
- [Neo4j](https://neo4j.com/) — Graph database whose GraphRAG docs separate the lexical graph (documents to chunks) from the entity graph. · area: databases-orms

## Worth learning next

- Prototype both paths on the same corpus (for example a folder of postmortems): pgvector top-k for local questions versus a small entity graph in Neo4j for "what recurs" questions, and compare answers.
- Leiden community detection and map-reduce summarisation as general tools for large-corpus analysis.
- Query routing for agentic RAG and how to log the chosen strategy so routing errors are debuggable.

## Source

- Issue on the web: https://blog.bytebytego.com/p/graphrag-how-ai-answers-questions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a01aad36b20e12c)
