---
title: "EP229: 8 Chunking strategies for RAG-based agents"
source: "ByteByteGo"
date: 2026-10-17
topic: ai-engineering
tags: [rag, chunking, agent-skills, postgresql, mysql]
link: "https://blog.bytebytego.com/p/ep229-8-chunking-strategies-for-rag"
---

## Summary

This weekly refresher's main item lists eight chunking strategies for RAG, from simple fixed-size splitting to late chunking and agentic chunking. Other items sketch how neural machine translation works (language detection, BPE tokenization, a target-language token, encoder-decoder Transformer and beam search) and explain agent skills as small playbooks loaded into context only when the model asks for them. It closes with the architectural difference between PostgreSQL (process per connection) and MySQL (threads plus pluggable storage engines).

## Key takeaways

- Fixed-size (with overlap) and recursive splitting (paragraphs, then lines, then words) are cheap defaults; document-based splitting follows headings, chapters or HTML tags.
- Semantic chunking embeds each sentence and starts a new chunk when similarity to the previous sentence drops, so boundaries follow topic shifts rather than length.
- LLM-based (proposition) chunking gives high quality but is expensive on a large corpus; agentic chunking lets an agent pick a method per document type (code, contract, table).
- Late chunking embeds the whole document first and then mean-pools token embeddings within each chunk boundary, so every chunk keeps document-level context.
- Agent skills keep prompts short: the runtime sends a lightweight skills index, the model picks a skill, and only then is its SKILL.md loaded into context.
- PostgreSQL forks a process per connection (coordinated by the postmaster), which is why connection pooling matters so much; MySQL serves connections on threads over swappable engines such as InnoDB.

## Worth learning next

- Late chunking vs contextual retrieval for long documents
- PgBouncer and connection pooling for Node.js services talking to PostgreSQL
