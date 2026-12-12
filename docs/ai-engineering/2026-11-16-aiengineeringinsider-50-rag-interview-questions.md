---
title: "50 RAG Interview Questions Reported From Real Loops (2026)"
source: "AI Engineering Insider"
date: 2026-11-16
topic: ai-engineering
tags: [rag, interview-prep, retrieval, evals, caching, access-control]
link: "https://aiengineeringinsider.substack.com/p/50-rag-interview-questions-reported"
gmail_thread: "1a1e4b2a6edc0411"
---

## Summary

A collection of 50 RAG interview questions reported from candidate loops at large AI and tech companies, with short model answers for the first 25 and hints for the rest. The answers double as a practical checklist for building production RAG: evaluation first, hybrid retrieval with reranking, permission-aware retrieval, incremental freshness pipelines, layered caching and latency budgets.

## Key takeaways

- Plan backward from evaluation: 100-200 real questions with labelled sources and a target (e.g. 85% accuracy at p95 under 3 s); if recall@10 is under 80%, fix retrieval before prompts.
- Authorization belongs in retrieval, not the prompt: store principal ids on chunks, expand groups at query time, re-check cited docs before display, and include user identity and ACL version in cache keys.
- Freshness: change events into a queue, hash chunks and re-embed only what changed, swap a document's chunks atomically, invalidate cached answers that cite it, and alert on edit-to-searchable lag (e.g. p95 under 5 minutes).
- Hybrid retrieval: BM25 wins on exact codes and names, dense on paraphrase; fuse with reciprocal rank fusion (k = 60), then rerank 20-100 candidates down to 5-10 with a cross-encoder.
- Never mix embeddings from two models in one index; build a new index, dual-write, shadow-test, shift reads gradually and keep the old one for rollback.
- Prompt caches hit only on an exact token prefix, so put dynamic values (dates, user names) after the cache point.
- Example 1.5 s p99 budget: 50 ms gateway, 80 ms hybrid retrieval, 100 ms rerank, about 450 ms to first token and 670 ms to decode a short answer.

## Links

- [50 RAG Interview Questions Reported From Real Loops (2026)](https://aiengineeringinsider.substack.com/p/50-rag-interview-questions-reported) — The post itself; it names its question sources (Glassdoor, 1point3acres, Exponent, PracHub, DataInterview, techinterview.org) without linking them, and its only links go to the author's paid guide.

## Packages and tools

- [ColBERT](https://github.com/stanford-futuredata/ColBERT) — Late-interaction retrieval model, named as one reranker option between a cross-encoder and an LLM. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine with continuous batching and a paged KV cache, suggested for speeding up RAG inference. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's LLM inference library, the other serving option named for continuous batching and paged KV cache. · area: ai-llm

## Worth learning next

- Building a permission-aware RAG ingestion pipeline in Node.js with Kafka or SQS for change events.
- Retrieval evaluation metrics (recall@k, NDCG) and building a golden set.
- HNSW parameters (M, ef_construction, ef_search) and their memory/latency trade-offs.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/50-rag-interview-questions-reported
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e4b2a6edc0411)
