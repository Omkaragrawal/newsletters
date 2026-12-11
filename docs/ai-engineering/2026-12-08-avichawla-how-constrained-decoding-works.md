---
title: "How Constrained Decoding Works"
source: "Daily Dose of Data Science"
date: 2026-12-08
topic: ai-engineering
tags: [structured-output, llm-inference, vllm, rag]
link: "https://blog.dailydoseofds.com/p/how-constrained-decoding-works"
---

## Summary

Explains how inference engines force an LLM to follow a JSON schema or grammar by masking disallowed tokens at every decoding step, and what that means for serving and validation. A sponsored opener also covers why multi-service retrieval pipelines (vector search, keyword search, reranker) silently degrade as their pieces drift apart.

## Key takeaways

- The model scores tokens normally; a constraint engine sets forbidden logits to negative infinity before softmax, so only schema-legal tokens can be sampled and the rest are renormalised.
- The mask changes every step: the engine tracks its position in a grammar compiled from the schema, and must handle tokens that span partial values or mix punctuation and text.
- Enforcement during decoding (for example vLLM structured outputs) differs from a post-hoc validator, which can only reject and retry.
- Grammar compilation (for example XGrammar) can be cached and shared across requests using the same schema; each request still needs its own matcher. Mask computation on CPU can overlap GPU inference.
- Load-test repeated vs unseen schemas separately to see compile-cache effects vs per-token constraint cost.
- Valid structure is not correct content: still validate semantically, allow "unknown" values in schemas, and detect truncated outputs and refusals.
- Retrieval pipelines drift silently when indexes go stale, query and document embedding models differ, or score-fusion logic is not retuned.

## Worth learning next

- Structured outputs / JSON schema modes in the LLM APIs you call from Node.js, and validating with Zod.
- Hybrid search with reciprocal rank fusion plus reranking.
- vLLM serving basics for self-hosted models.
