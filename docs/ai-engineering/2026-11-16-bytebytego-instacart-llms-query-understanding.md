---
title: "How Instacart Uses LLMs to Make People Buy More"
source: "ByteByteGo"
date: 2026-11-16
topic: ai-engineering
tags: [llm, search, query-understanding, fine-tuning, distillation, caching]
link: "https://blog.bytebytego.com/p/how-instacart-uses-llms-to-make-people"
gmail_thread: "1a1e5352e40564d8"
---

## Summary

A case study of how Instacart rebuilt search query understanding with LLMs. Separate legacy models for category classification, query rewriting and tagging were replaced with LLM-based pipelines grounded in catalog data and guarded by validation. For real-time tag extraction, an offline teacher pipeline using a large model generates labelled data and fills a cache, and a LoRA-fine-tuned Llama-3 8B student handles the cache misses within a latency budget.

## Key takeaways

- Query understanding produces three outputs that drive retrieval and ranking: category paths, alternative queries, and structured tags (product, brand, attributes).
- Category pipeline: historical purchase data proposes candidates, the LLM re-ranks them with catalog context, and an embedding-similarity guardrail drops pairs below a threshold.
- Splitting rewriting into synonym, broader and substitute rewrites, each with its own prompt, raised coverage from about 50% to over 95% with over 90% precision.
- Head queries get precomputed tags in a cache; only about 2% of queries need live model inference.
- Teacher-student distillation: a frontier model with rich context generates validated labels offline; a LoRA-tuned 8B model serves the long tail.
- Latency: merging the LoRA adapter into base weights cut about 30%, plus H100s, to reach ~300 ms; FP8 quantization saved another 10% but hurt recall, so it was not shipped.
- Results: 6% less scroll depth on tail queries and 50% fewer complaints about bad tail-query results.

## Links

- [Building The Intent Engine: How Instacart is Revamping Query Understanding with LLMs](https://company.instacart.com/tech-innovation/building-the-intent-engine-how-instacart-is-revamping-query-understanding-with-llms) — Instacart's own post on replacing several separate query-understanding models with LLMs grounded by RAG, guardrails and fine-tuning. It describes an offline teacher model that fills a cache and produces training data for a real-time Llama-3-8B student, and reports over 95% rewrite coverage at 90%+ precision, a student F1 almost equal to the teacher (95.7% vs 95.8%), latency cut from about 700 ms to the 300 ms target, 6% less scroll depth and half as many tail-query complaints.

## Packages and tools

- [fastText](https://fasttext.cc/) — Meta's lightweight text classification library, used by Instacart's older query category classifier. · area: ai-llm
- [Llama 3 8B](https://huggingface.co/meta-llama/Meta-Llama-3-8B) — Open-weight model Instacart fine-tuned as the real-time student for semantic role labeling of queries. · area: ai-llm
- [LoRA](https://github.com/microsoft/LoRA) — Low-rank adaptation for fine-tuning; merging the adapter into the base weights cut serving latency by about 30%. · area: ai-llm

## Worth learning next

- Caching strategies for LLM outputs in a Node.js service (precompute head traffic, fall back to a model).
- LoRA fine-tuning and knowledge distillation basics.
- Output validation guardrails using embeddings and catalog/schema checks.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-instacart-uses-llms-to-make-people
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e5352e40564d8)
