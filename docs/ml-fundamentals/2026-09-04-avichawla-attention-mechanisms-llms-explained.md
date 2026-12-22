---
title: "Attention Mechanisms in LLMs, clearly explained"
source: "Daily Dose of Data Science"
date: 2026-09-04
topic: ml-fundamentals
tags: [transformers, kv-cache, llm-serving, vllm, prefix-caching]
link: "https://blog.dailydoseofds.com/p/attention-mechanisms-in-llms-clearly"
gmail_thread: "1a068e45ad17c8a2"
---

## Summary

Walks through the attention variants listed on model cards and argues they all answer one constraint: KV cache memory. It covers self, causal and cross attention, then Multi-Head (MHA), Multi-Query (MQA), Grouped-Query (GQA) and Multi-Head Latent Attention (MLA), FlashAttention as a memory-access optimisation, sparse attention (sliding window and DeepSeek's Native Sparse Attention), and the serving-layer answers PagedAttention (vLLM) and RadixAttention (SGLang). A sponsored opener pitches InsForge, an open-source backend that exposes auth, database and storage to coding agents as structured capabilities.

## Key takeaways

- A 70B model at BF16 with a 128K-token context holds about 40 GB of KV cache per request, comparable to the 4-bit weights themselves; memory, not math, is the limit.
- MHA keeps a KV head per query head (32 layers x 32 heads = 1,024 KV tensors per token); MQA shares one KV head across all query heads (big savings, some quality loss); GQA shares one KV head per group (32 query heads, 8 groups = 4x smaller cache) and is now the default in Llama 3, Mistral, Gemma and Qwen.
- MLA (DeepSeek-V2 onwards) caches a low-rank latent instead of full K and V, cutting cache to roughly 5 to 13% of MHA at similar quality, at the cost of extra decompression compute, which is usually cheaper than memory bandwidth.
- FlashAttention computes the same result but tiles it in on-chip SRAM and never writes the full N x N matrix to HBM; it is the default kernel in every major serving engine.
- Sparse attention is the only approach that scales to million-token contexts: sliding windows keep local context, and NSA trains sparsity in with compressed, selected and windowed branches.
- PagedAttention allocates KV cache in fixed blocks on demand, cutting memory waste from 60 to 80% to under 4%; RadixAttention reuses KV blocks for shared prefixes (like a common system prompt) via a radix tree, reaching 75 to 95% cache hits on multi-turn workloads.
- Keep long shared system prompts identical and at the start of requests so prefix caching can reuse them.

## Links

- [Attention Mechanisms in LLMs, clearly explained](https://blog.dailydoseofds.com/p/attention-mechanisms-in-llms-clearly) — The article on the web; the sponsor's repo link is a tracking redirect that could not be resolved.

## Packages and tools

- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — IO-aware exact attention kernel used by serving engines by default · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — Serving engine built on PagedAttention · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Serving engine with RadixAttention prefix reuse · area: ai-llm

## Worth learning next

- Calculate KV cache size per token from a model config (layers, KV heads, head dimension, dtype).
- How prompt caching in hosted APIs maps to RadixAttention-style prefix reuse, and how to structure prompts to benefit.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/attention-mechanisms-in-llms-clearly
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a068e45ad17c8a2)
