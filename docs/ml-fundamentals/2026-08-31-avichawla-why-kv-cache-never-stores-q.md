---
title: "Why KV Cache Stores K and V Vectors But Never Q?"
source: "Daily Dose of Data Science"
date: 2026-08-31
topic: ml-fundamentals
tags: [kv-cache, attention, transformers, inference, document-parsing]
link: "https://blog.dailydoseofds.com/p/why-kv-cache-stores-k-and-v-vectors"
gmail_thread: "1a05450c3e0cac6a"
---

## Summary

A walk-through of a common LLM interview question: why the KV cache keeps keys and values but never queries. Using a 10-token prompt, it traces prefill (all positions processed in parallel with causal masking, which is why time-to-first-token is mostly prefill), then shows that the next token needs only the last hidden state, which depends on the last query, every key and every value. Because causal masking means a token's key and value never change once computed, each decode step only computes the new position's Q, K and V, reuses all cached K and V, and throws the single query away. The issue notes KV caching is one of four cache layers in LLM serving, and opens with a section on Marker v2, an open-source document parser that batches pages from many CPU workers on one shared GPU model.

## Key takeaways

- Only the last row of the attention matrix matters for generating the next token, and that row uses just the newest query (Q_n against K_1..K_n, then the softmax times V_1..V_n); earlier queries are never needed again, so caching them would waste memory.
- Under causal masking a position's K and V depend only on that token and earlier ones, so appending tokens never changes them: they are computed once and reused bit for bit.
- Prefill is compute-bound and drives time to first token; decode is one new Q, K, V per step plus reads of the whole cache, which is why decode tends to be memory-bandwidth bound.
- LLM serving has four distinct caches: the per-request KV cache, server-side prefix caching, provider-billed prompt caching, and a semantic cache that skips the model entirely.
- From the Marker v2 section: many workers each loading a private model copy and feeding one page at a time waste GPU batching; lightweight CPU workers sharing one inference server let pages batch together, so throughput scales with the server, not with VRAM per process.

## Links

- [KV vs prefix vs prompt vs semantic caching](https://www.dailydoseofds.com/p/kv-vs-prefix-vs-prompt-vs-semantic-caching/) — The full breakdown, with code, of the four caching layers in LLM serving. (not read: fetch limit)

### Further reading from the issue

- [MCP crash course, part 1](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Start of a nine-part course on the Model Context Protocol. (not read: fetch limit)
- [AI agents crash course, part 1](https://www.dailydoseofds.com/ai-agents-crash-course-part-1-with-implementation/) — Start of a 14-part course on building agentic systems. (not read: fetch limit)
- [RAG crash course, part 1](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Building, evaluating and scaling real-world RAG apps. (not read: fetch limit)
- [Bi-encoders and cross-encoders for sentence-pair scoring](https://www.dailydoseofds.com/bi-encoders-and-cross-encoders-for-sentence-pair-similarity-scoring-part-1/) — Scalable approaches to pairwise context scoring. (not read: fetch limit)
- [Quantization](https://www.dailydoseofds.com/quantization-optimize-ml-models-to-run-them-on-tiny-hardware/) — Running large models on small devices. (not read: fetch limit)
- [Conformal predictions](https://www.dailydoseofds.com/conformal-predictions-build-confidence-in-your-ml-models-predictions/) — Prediction intervals and sets with statistical guarantees. (not read: fetch limit)
- [Causality crash course, part 1](https://www.dailydoseofds.com/a-crash-course-on-causality-part-1/) — Causal inference for business questions. (not read: fetch limit)
- [How to scale model training](https://www.dailydoseofds.com/how-to-scale-model-training/) — Practical guide to scaling ML training. (not read: fetch limit)
- [Testing ML models in production](https://www.dailydoseofds.com/5-must-know-ways-to-test-ml-models-in-production-implementation-included/) — Five ways to test new models safely in production. (not read: fetch limit)
- [Federated learning](https://www.dailydoseofds.com/federated-learning-a-critical-step-towards-privacy-preserving-machine-learning/) — Privacy-preserving training across devices. (not read: fetch limit)
- [Model compression](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Six techniques, with code, to compress ML models. (not read: fetch limit)

## Packages and tools

- [Marker](https://github.com/datalab-to/marker) — Open-source PDF, image, DOCX and PPTX to Markdown/JSON/HTML parser; v2 shares one Surya inference server across CPU workers and offers balanced, fast and no-OCR modes (fast mode reads equations from the text layer, so math accuracy drops). · area: ai-llm
- [Surya](https://github.com/datalab-to/surya) — Single 650M-parameter model for OCR, layout, reading order and tables in 90+ languages, used by Marker v2. · area: ai-llm
- [MinerU](https://github.com/opendatalab/MinerU) — Document parser Marker is benchmarked against on olmOCR-bench (72.7% vs Marker balanced 76.0%). · area: ai-llm
- [Docling](https://github.com/docling-project/docling) — Document conversion toolkit, also in the comparison (50.3%). · area: ai-llm

## Worth learning next

- Work out KV cache memory per token for a model you use (layers x heads x head dim x 2 x bytes) and see how it limits batch size.
- Compare prefix caching on your own server with a provider's prompt caching for a long, repeated system prompt.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/why-kv-cache-stores-k-and-v-vectors
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a05450c3e0cac6a)
