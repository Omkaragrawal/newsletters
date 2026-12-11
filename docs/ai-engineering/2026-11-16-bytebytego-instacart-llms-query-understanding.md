---
title: "How Instacart Uses LLMs to Make People Buy More"
source: "ByteByteGo"
date: 2026-11-16
topic: ai-engineering
tags: [llm, search, query-understanding, fine-tuning, distillation, caching]
link: "https://blog.bytebytego.com/p/how-instacart-uses-llms-to-make-people"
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

## Worth learning next

- Caching strategies for LLM outputs in a Node.js service (precompute head traffic, fall back to a model).
- LoRA fine-tuning and knowledge distillation basics.
- Output validation guardrails using embeddings and catalog/schema checks.
