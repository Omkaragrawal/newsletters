---
title: "Design Knowledge Q&A System"
source: "System Design One"
date: 2026-06-04
topic: ai-engineering
tags: [rag, chunking, embeddings, vector-search, hybrid-search]
link: "https://newsletter.systemdesign.one/p/ai-based-knowledge-management-system"
gmail_thread: "19e9257b4f3cb381"
---

## Summary

Part 3 of a Generative AI masterclass, written by guest author Louis-François Bouchard, on designing an internal knowledge Q&A system with RAG. The free part explains why you would build your own instead of using public assistants (regulated data, data that lives in Confluence or Drive, freshness, control over what the system knows, cost), then covers ingestion, three chunking strategies, embeddings and their blind spots, vector database options, and basic top-K retrieval with its failure modes. Later sections (hybrid search, reranking, citations, RAGAS evaluation, production concerns and an eight-step build) are for paid subscribers only.

## Key takeaways

- A sensible default: recursive chunking at 500-800 tokens with 50-100 tokens of overlap, each chunk tagged with source, page, section heading and last-modified date for citations.
- Ingestion details that decide quality later: keep headings, page numbers and table boundaries; give tables, code and images their own extraction path; OCR scanned PDFs (Tesseract for clean scans, vision-language models for messy ones); hash content to skip duplicates and fuzzy-match near-duplicate versions; strip repeated boilerplate.
- Chunking trade-offs: fixed-size is simplest; recursive follows document structure and is the default in LangChain and LlamaIndex; semantic chunking splits where consecutive sentence-group embeddings diverge, best when topics shift inside paragraphs but costliest at ingest.
- Embeddings miss negation ("don't interact" looks like "interact"), exact identifiers (error codes, SKUs) and numeric filters; use hybrid search and structured retrieval for those.
- The embedding model is a long-term commitment: queries must use the same model, and switching means re-embedding the whole corpus.
- Use ANN indexes (HNSW, IVF) beyond a few thousand vectors; pgvector is practical if you already run Postgres and stay under about a million chunks.
- Start top-K at 5-10 and tune on real queries; basic retrieval fails on vocabulary gaps, multi-hop questions and ambiguous queries.

## Links

- [MTEB leaderboard](https://huggingface.co/spaces/mteb/leaderboard) — Benchmark for comparing embedding models across retrieval and other tasks, recommended for picking a model. (not read: fetch limit)

## Packages and tools

- [LangChain](https://www.npmjs.com/package/langchain) — LLM app framework whose default text splitter is recursive. · area: ai-llm
- [LlamaIndex](https://www.npmjs.com/package/llamaindex) — RAG framework, also recursive chunking by default. · area: ai-llm
- [Tesseract](https://github.com/tesseract-ocr/tesseract) — Standard OCR engine for clean scanned PDFs. · area: ai-llm
- [pgvector](https://github.com/pgvector/pgvector) — Vector similarity search inside Postgres. · area: databases-orms
- [Pinecone](https://www.pinecone.io) — Managed vector database. · area: databases-orms
- [Turbopuffer](https://turbopuffer.com) — Managed vector and full-text search built on object storage. · area: databases-orms
- [Weaviate](https://github.com/weaviate/weaviate) — Open-source vector database, also offered as a cloud service. · area: databases-orms
- [Qdrant](https://github.com/qdrant/qdrant) — Open-source vector database with metadata filtering. · area: databases-orms
- [Milvus](https://github.com/milvus-io/milvus) — Open-source vector database for large-scale similarity search. · area: databases-orms
- [RAGAS](https://github.com/explodinggradients/ragas) — Framework of RAG evaluation metrics, used in the paid section. · area: ai-llm

## Worth learning next

- Hybrid search (BM25 plus vectors) and reranking in Postgres with pgvector and full-text search.
- Building a small RAG test set and tracking RAGAS-style metrics in CI.
- Access control at retrieval time (filtering chunks by the user's permissions).

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/ai-based-knowledge-management-system
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e9257b4f3cb381)
