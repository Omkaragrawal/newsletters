---
title: "Why An LLM's Memory Gets Expensive and How to Fix It"
source: "ByteByteGo"
date: 2026-08-04
topic: ai-engineering
tags: [kv-cache, llm-inference, prompt-caching, quantization, attention]
link: "https://blog.bytebytego.com/p/why-an-llms-memory-gets-expensive"
gmail_thread: "19fcd6d9ffe0399c"
---

## Summary

Explains why long prompts cost so much more than short ones on the same model and hardware: the KV cache. It walks through why the cache exists (to avoid recomputing keys and values for earlier tokens), why decoding is memory-bound because every new token reads the whole cache, and the formula that sets its size. It then groups the fixes by which term of the formula they shrink: grouped-query and latent attention (per-token footprint), quantization (bytes per number), eviction (token count), and paged attention plus prefix caching (wasted and duplicated memory), and closes with the quality and engineering cost of each.

## Key takeaways

- KV cache size = 2 × layers × KV heads × head dimension × bytes per value × tokens × batch size; it grows linearly with both context length and concurrent requests. Llama 3 70B (80 layers, 8 KV heads, head dim 128, 2 bytes) needs about 40 GB for one 128K-token request, half an 80 GB GPU.
- Prefill is compute-bound (all input tokens in parallel); decode is memory-bound because each output token sweeps the entire cache, so a big cache is a bandwidth cost as much as a storage one, and requests can be slow even when they fit.
- Grouped-query attention (several query heads share one KV head; Llama 2/3 70B and Mistral 7B use 8) cuts the cache about 8x for little quality loss and is the default; multi-query attention saves more but hurts quality and training stability.
- DeepSeek's multi-head latent attention caches a compressed latent, about 70 KB per token versus 192-328 KB for comparable GQA models, at the cost of extra work on every read; it pays off for big models and long contexts.
- KV-cache quantization: 8-bit costs well under 1% accuracy; 4-bit shows losses on hard tasks such as multi-needle retrieval. Eviction (recent window plus a few "attention sink" tokens from the start) frees memory but can drop the fact a later question needs.
- PagedAttention cut fragmentation waste from 60-80% to under 4% and raised throughput 2-3x; shared blocks enable prefix (prompt) caching, which OpenAI and Anthropic report saves 50-90% on cost and latency for repeated prefixes. Shared caches across users can leak prompts through timing side channels.

## Links

- References in the post, linked only through redirects (not read: fetch limit): Meta's Llama 3.1 announcement; The Llama 3 Herd of Models; GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints; Fast Transformer Decoding: One Write-Head Is All You Need (multi-query attention); Mistral 7B; DeepSeek-V2 (introduces multi-head latent attention); DeepSeek-V3 Technical Report; vLLM: Easy, Fast, and Cheap LLM Serving with PagedAttention; Efficient Memory Management for Large Language Model Serving with PagedAttention; SGLang: Efficient Execution of Structured Language Model Programs; OpenAI prompt caching documentation; Anthropic prompt caching; Efficient Streaming Language Models with Attention Sinks.

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine that introduced PagedAttention for block-based KV cache management · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Serving framework with prefix-sharing (RadixAttention) for structured LLM programs · area: ai-llm

## Worth learning next

- Work out the KV cache for the model you call most (layers, KV heads, head dim) at your typical context and concurrency, and check how close you are to the GPU limit.
- Structure agent prompts so the long, stable system prompt and tool list come first and hit provider prompt caching.

## Source

- Issue on the web: https://blog.bytebytego.com/p/why-an-llms-memory-gets-expensive
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fcd6d9ffe0399c)
