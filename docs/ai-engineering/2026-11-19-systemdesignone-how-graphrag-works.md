---
title: "How GraphRAG Works - A Deep Dive"
source: "System Design One"
date: 2026-11-19
topic: ai-engineering
tags: [graphrag, rag, knowledge-graphs, vector-search, neo4j]
link: "https://newsletter.systemdesign.one/p/graph-retrieval-augmented-generation"
gmail_thread: "1a1f3d360a21c51e"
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

## Links

- [How GraphRAG Works - A Deep Dive](https://newsletter.systemdesign.one/p/graph-retrieval-augmented-generation) — The post itself, whose only other in-body link points to the newsletter's own earlier HNSW issue; the free part covers the standard RAG pipeline and its limits, knowledge graphs, RDF, Cypher and SPARQL, schema design, and the GraphRAG pipeline with community detection and summaries, and the retrieval strategies, evaluation and agentic RAG sections are for paid subscribers.

## Packages and tools

- [Microsoft GraphRAG](https://github.com/microsoft/graphrag) — Microsoft's GraphRAG implementation with entity and relationship extraction, community detection and summaries, and Local and Global Search. · area: ai-llm
- [Neo4j](https://neo4j.com) — Graph database with Cypher, graph algorithms and vector indexes; named as a common GraphRAG store. · area: databases-orms
- [Amazon Neptune](https://aws.amazon.com/neptune/) — Managed graph database listed for storing the knowledge graph. · area: databases-orms
- [TigerGraph](https://www.tigergraph.com) — Graph database listed as a knowledge-graph store. · area: databases-orms
- [NebulaGraph](https://github.com/vesoft-inc/nebula) — Open-source distributed graph database listed as a knowledge-graph store. · area: databases-orms
- [Milvus](https://github.com/milvus-io/milvus) — Open-source vector database that can sit beside a graph database for semantic retrieval. · area: databases-orms
- [Pinecone](https://www.pinecone.io) — Managed vector database named as a companion to the graph store. · area: databases-orms
- [Weaviate](https://github.com/weaviate/weaviate) — Open-source vector database named as a companion to the graph store. · area: databases-orms
- [Cohere Embed v3](https://cohere.com/embed) — Embedding model family listed for turning chunks into vectors. · area: ai-llm
- [Voyage AI embeddings](https://www.voyageai.com) — Embedding models (voyage-large-2) listed for RAG indexing. · area: ai-llm
- [OpenAI text-embedding-3-large](https://platform.openai.com/docs/guides/embeddings) — OpenAI embedding model listed for RAG indexing. · area: ai-llm
- [BGE embeddings](https://github.com/FlagOpen/FlagEmbedding) — Open-source embedding models from BAAI, listed with E5 and GTE as self-hosted options. · area: ai-llm

## Worth learning next

- Neo4j Cypher basics and its vector index for hybrid retrieval from Node.js.
- Entity resolution techniques for LLM-extracted knowledge graphs.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/graph-retrieval-augmented-generation
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f3d360a21c51e)
