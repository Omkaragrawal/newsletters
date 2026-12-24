---
title: "RAG & Fine-tuning in LLMs"
source: "Daily Dose of Data Science"
date: 2026-07-11
topic: ai-engineering
tags: [rag, fine-tuning, ann-search, vector-search, lora]
link: "https://blog.dailydoseofds.com/p/rag-and-fine-tuning-in-llms-102"
gmail_thread: "19f4e154ad1c5715"
---

## Summary

Two visual explainers. The first separates RAG from fine-tuning: RAG adds knowledge at inference time without touching weights, while fine-tuning changes weights offline so the model behaves differently by default; many production systems use both. The second explains the inverted file index (IVF), one of the simplest approximate nearest neighbour techniques, with its complexity maths and its accuracy trade-off. The issue opens with a MongoDB sponsor slot on free AI skill badges.

## Key takeaways

- RAG answers "what should the model know?"; fine-tuning answers "how should the model behave?" They are complementary layers, not alternatives.
- Pick RAG for content that changes often or must be cited (documents, catalogues); pick fine-tuning for internal jargon, house style, response structure or domain reasoning.
- Example: a model that can't summarise meeting transcripts full of internal jargon is a fine-tuning problem, not a retrieval one; a support bot may need RAG for docs plus fine-tuning for brand voice.
- IVF indexing: cluster vectors with k-means, keep a map from each centroid to its points, then at query time compare against the K centroids and search only the nearest partition.
- Cost drops from O(ND) for exhaustive kNN to about O(KD + ND/K); with N = 10M and K = 100 that is roughly 100x less work.
- The price is recall: true neighbours that sit just across a partition boundary are missed, a trade-off accepted for latency.

## Links

### RAG crash course

- [RAG fundamentals](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Part 1 of the authors' RAG crash course, with implementation. (not read: fetch limit)
- [RAG evaluation](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-2-with-implementations/) — Part 2, on measuring retrieval and answer quality. (not read: fetch limit)
- [RAG optimization](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-3-with-implementation/) — Part 3, on improving a working pipeline. (not read: fetch limit)
- [Multimodal RAG](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-5-with-implementation/) — Part 5, retrieval over images and text. (not read: fetch limit)
- [Graph RAG](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-7-with-implementation/) — Part 7, retrieval over a knowledge graph. (not read: fetch limit)
- [Multivector retrieval using ColBERT](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-8-with-implementation/) — Part 8, late-interaction retrieval with ColBERT. (not read: fetch limit)
- [RAG over complex real-world docs ft. ColPali](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-9-with-implementation/) — Part 9, retrieving from visually complex documents with ColPali. (not read: fetch limit)

### Fine-tuning

- [Implementing LoRA From Scratch for Fine-tuning LLMs](https://blog.dailydoseofds.com/p/implementing-lora-from-scratch-for) — Builds low-rank adapters by hand to show how LoRA trains a small number of extra weights. (not read: fetch limit)
- [Implementing DoRA (an Improved LoRA) from Scratch](https://blog.dailydoseofds.com/p/implementing-dora-an-improved-lora) — Implements DoRA, which splits weights into magnitude and direction before applying low-rank updates. (not read: fetch limit)

## Packages and tools

- [ColBERT](https://github.com/stanford-futuredata/ColBERT) — Late-interaction multivector retrieval model. · area: ai-llm
- [ColPali](https://github.com/illuin-tech/colpali) — Retrieval over document page images with a vision language model. · area: ai-llm
- [MongoDB Atlas Vector Search](https://www.mongodb.com/products/platform/atlas-vector-search) — Vector search inside MongoDB, the subject of the sponsor's badges. · area: databases-orms
- [Voyage AI](https://www.voyageai.com/) — Embedding and reranking models, used in the sponsor's two-step retrieval track. · area: ai-llm

## Worth learning next

- Compare IVF with HNSW in a vector database you might use with Node.js (pgvector, MongoDB Atlas) and how each trades recall for latency.
- When a fine-tuned small model beats RAG plus a large model on cost.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/rag-and-fine-tuning-in-llms-102
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f4e154ad1c5715)
