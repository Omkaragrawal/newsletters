---
title: "What is (was?) GIL in Python?"
source: "Daily Dose of Data Science"
date: 2026-08-21
topic: ai-engineering
tags: [rag, prompt-caching, kv-cache, inference-optimization, python, embeddings]
link: "https://blog.dailydoseofds.com/p/what-is-was-gil-in-python-d13"
gmail_thread: "1a0214f6137147e5"
---

## Summary

A re-run of the GIL explainer (already filed in [the February issue](../backend-apis/2026-02-12-avichawla-what-is-was-gil-python.md)) with two new pieces around it. The first explains Cache-Augmented Generation (CAG) and a RAG + CAG hybrid, then the catch that prompt caching only reuses an exact prefix, and how CacheBlend in LMCache gets around that for multi-document queries. The last piece explains contrastive learning with Siamese networks through a phone face-unlock example.

## Key takeaways

- Split knowledge into cold and hot layers: cache static, rarely changing, high-value material (policies, reference guides) in the model's KV cache once, and keep retrieving fresh data (recent tickets, live documents) through RAG. Caching everything just hits the context limit.
- Provider prompt caching matches the prefix byte for byte, so cached blocks only hit when they sit at the front in the same order; reordering two cached documents, or querying two documents cached separately, turns into misses, and in practice a few blocks serve almost all hits.
- CacheBlend exploits the fact that tokens mostly attend locally: it recomputes only the few cross-document tokens and reuses the rest of separately cached documents, making multi-document queries 2-4x faster with quality kept and order no longer mattering. It ships in the open-source LMCache.
- GIL recap: only one thread runs Python bytecode at a time, so CPU-bound threading gives no speedup (0.428 s vs 0.432 s) while multiprocessing does; the lock existed for thread safety, and Python 3.14's free-threaded build removes it.
- Contrastive learning with a Siamese network maps two inputs through the same network into one embedding space; contrastive loss pulls same-person pairs together and pushes different-person pairs at least a margin apart.
- For face unlock this means no on-device retraining: store an embedding per enrolled user and unlock when a new embedding is close enough; adding a user is just storing another embedding.

## Links

- [LMCache on GitHub](https://github.com/LMCache/LMCache) — A vendor-neutral KV-cache management layer that stores and reuses cache across requests and serving engines for long-context, multi-turn and RAG workloads; CacheBlend is its non-prefix reuse method that selectively recomputes tokens to keep output quality.
- [Implementing (Massively) Parallelized CUDA Programs From Scratch](https://www.dailydoseofds.com/implementing-massively-parallelized-cuda-programs-from-scratch-using-cuda-programming/) — The newsletter's guide to how CUDA organises GPU threads, blocks and grids, with hands-on kernels. (not read: fetch limit)
- [Model Compression: A Critical Step Towards Efficient Machine Learning](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Argues production models must be judged on latency, throughput and memory as well as accuracy; teaches knowledge distillation with a PyTorch teacher-student MNIST example and names pruning, low-rank factorisation and quantization. (not read: paywall)
- [Federated Learning: A Critical Step Towards Privacy-Preserving Machine Learning](https://www.dailydoseofds.com/federated-learning-a-critical-step-towards-privacy-preserving-machine-learning/) — The newsletter's hands-on guide to training models across devices without centralising user data. (not read: fetch limit)

## Packages and tools

- [LMCache](https://github.com/LMCache/LMCache) — KV-cache reuse layer for LLM inference, with CacheBlend for blending separately cached documents. · area: ai-llm
- [CPython 3.14](https://www.python.org/downloads/) — Python release with a free-threaded build that can run without the GIL. · area: runtime

## Worth learning next

- How prompt caching works at Anthropic and OpenAI (prefix rules, TTLs, pricing) and how to lay out prompts so static context stays first.
- KV-cache management in inference servers (vLLM paged attention, LMCache) if you ever self-host models.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/what-is-was-gil-in-python-d13
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0214f6137147e5)
