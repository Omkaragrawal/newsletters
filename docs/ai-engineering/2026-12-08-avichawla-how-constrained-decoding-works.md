---
title: "How Constrained Decoding Works"
source: "Daily Dose of Data Science"
date: 2026-12-08
topic: ai-engineering
tags: [structured-output, llm-inference, vllm, rag]
link: "https://blog.dailydoseofds.com/p/how-constrained-decoding-works"
gmail_thread: "1a252bbc42fa5518"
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

## Links

- [How Constrained Decoding Works](https://blog.dailydoseofds.com/p/how-constrained-decoding-works) — The issue itself: explains token masking against a compiled grammar at each decoding step, where enforcement runs (serving engine vs post-hoc validator), what the server can cache across requests, and why schema-valid output still needs semantic checks. It links out only to the sponsor and to the author's own course, so no other links are listed.

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine; its structured-output options accept a JSON schema or grammar with the request and apply it during decoding. · area: ai-llm
- [XGrammar](https://github.com/mlc-ai/xgrammar) — Grammar engine for structured generation that compiles a grammar against the tokenizer so compiled grammars can be shared across requests. · area: ai-llm
- [MongoDB Atlas Vector Search](https://www.mongodb.com/products/platform/atlas-vector-search) — Sponsored item: runs vector search, keyword search, rank fusion and a Voyage AI powered `$rerank` stage in one query, with automated embedding so query and document embeddings use the same model. · area: databases-orms
- [Voyage AI](https://www.voyageai.com/) — Embedding and reranking models (voyage-4-large, rerank-3) used by the MongoDB pipeline in the sponsored section. · area: ai-llm

## Worth learning next

- Structured outputs / JSON schema modes in the LLM APIs you call from Node.js, and validating with Zod.
- Hybrid search with reciprocal rank fusion plus reranking.
- vLLM serving basics for self-hosted models.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-constrained-decoding-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a252bbc42fa5518)
