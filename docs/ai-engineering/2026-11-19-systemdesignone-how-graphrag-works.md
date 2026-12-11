---
title: "How GraphRAG Works - A Deep Dive"
source: "System Design One"
date: 2026-11-19
topic: ai-engineering
tags: [graphrag, rag, knowledge-graphs, vector-search, neo4j]
link: "https://newsletter.systemdesign.one/p/graph-retrieval-augmented-generation"
---

## Summary

Explains where standard vector RAG falls short (chunks are independent, no reasoning across documents, accuracy drops as the corpus grows) and how GraphRAG adds an LLM-extracted knowledge graph of entities and relationships on top. It covers knowledge-graph basics (property graphs, RDF triples, ontologies, Cypher vs SPARQL), schema design, and the three-stage GraphRAG pipeline: build the graph, detect and summarise communities, then retrieve subgraphs and generate. The free portion ends before the retrieval-strategy and evaluation sections.

## Key takeaways

- Standard RAG: chunk (200-1000 tokens), embed, store in a vector DB, ANN search (HNSW/IVF), stuff the top-k into the prompt and cite sources.
- GraphRAG extracts entities as nodes and relationships as edges, so multi-hop questions ("researchers studying treatments for X") become graph traversals.
- Community detection (Leiden, Louvain, label propagation) plus LLM-written community summaries let it answer global, whole-corpus questions cheaply.
- Microsoft GraphRAG is one specific implementation with local and global search modes; GraphRAG itself is the general approach.
- Schema pitfalls: duplicate entities (needs entity resolution), missing relationships, inconsistent relation names, over-complex schemas, and schemas built for a single query.
- Use vector RAG for direct factual lookups; use GraphRAG for relationship-heavy, multi-hop or thematic questions; hybrid (Neo4j with vector indexes, or a graph DB plus a vector DB) when you need both.

## Worth learning next

- Neo4j Cypher basics and its vector index for hybrid retrieval from Node.js.
- Entity resolution techniques for LLM-extracted knowledge graphs.
