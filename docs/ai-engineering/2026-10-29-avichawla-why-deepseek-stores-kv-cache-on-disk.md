---
title: "Why DeepSeek stores its KV cache on disk"
source: "Daily Dose of Data Science"
date: 2026-10-29
topic: ai-engineering
tags: [kv-cache, prefix-caching, llm-inference, deepseek, prompt-caching]
link: "https://blog.dailydoseofds.com/p/why-deepseek-stores-its-kv-cache"
---

## Summary

The issue explains why DeepSeek's newly open-sourced DeepInfer stack serves prefix-cache hits from SSDs rather than GPU memory, which gives up to 26x faster time to first token on repeated prefixes. Reusing KV for a repeated prefix (system prompt, tools, earlier chat turns) skips prefill. Disk works for DeepSeek because Multi-head Latent Attention shrinks the KV cache and the 3FS distributed file system reads chunks from thousands of SSDs in parallel. It also covers Magnitude, an open-source Rust engine that tunes kernels on the local Mac, and how early exaggeration works in t-SNE.

## Key takeaways

- Prefill computes keys and values for every prompt token in every layer; caching them lets a request with the same prefix compute only the new tokens.
- GPU-memory caches are small, so prefixes get evicted fast; a standard model's KV for a long prompt can be many GBs, too slow to read from disk.
- MLA stores one compressed latent vector per token per layer instead of per-head KV, cutting KV size by 93.3% versus DeepSeek's earlier 67B model, so loading from SSD beats recomputing.
- 3FS stripes cache files across many SSD nodes, so bandwidth adds up; blocks stream to the GPU layer by layer while the model runs, and any prefill machine can reach any cached prefix.
- Cheap disk allows long retention (3 days for agent traffic, 7 for chat); in one day 56% of input tokens were served from disk, and a cache hit costs about 50x less than a miss.
- For API users: keep stable content (system prompt, tools, documents) at the front, because only an exact match from the first token is a hit.
- Locally tuned kernels matter: Magnitude compiles and benchmarks kernel configs per chip and pairs each model with a speculative-decoding drafter (2.7x faster decode than Ollama in the author's test).

## Worth learning next

- Structuring LLM prompts in a Node.js service for provider prompt caching (stable prefix first, variable input last).
- KV-cache management in serving engines like vLLM: paged attention, prefix caching and KV quantization.
