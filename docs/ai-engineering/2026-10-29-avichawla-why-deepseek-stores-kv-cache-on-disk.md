---
title: "Why DeepSeek stores its KV cache on disk"
source: "Daily Dose of Data Science"
date: 2026-10-29
topic: ai-engineering
tags: [kv-cache, prefix-caching, llm-inference, deepseek, prompt-caching]
link: "https://blog.dailydoseofds.com/p/why-deepseek-stores-its-kv-cache"
gmail_thread: "1a184bab6aec4155"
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

## Links

- [KV cache engineering for LLM serving](https://www.dailydoseofds.com/p/kv-cache-engineering-for-llm-serving/) — The open-access deep dive behind the DeepSeek section. It groups twelve KV-cache techniques by what they shrink (heads, layers, tokens, bits or duplicated memory), from GQA, MLA and hybrid architectures to quantization, eviction, paging, prefix reuse and offloading.
- [Formulating and Implementing the t-SNE Algorithm From Scratch](https://www.dailydoseofds.com/formulating-and-implementing-the-t-sne-algorithm-from-scratch/) — Builds t-SNE up from PCA's weaknesses for 2D visualization, then SNE's Gaussian pairwise similarities, KL-divergence loss and gradient descent; the derivation after perplexity and the implementation are members-only. (not read: paywall)
- [Formulating the PCA Algorithm From Scratch](https://www.dailydoseofds.com/formulating-the-principal-component-analysis-algorithm-from-scratch/) — Derives PCA as an optimization problem, starting from why dimensionality reduction helps and how projecting data changes its mean and variance; the optimization steps are members-only. (not read: paywall)

## Packages and tools

- [Magnitude](https://github.com/magnitudedev/magnitude) — Open-source Rust engine for local LLMs on Mac that compiles and benchmarks kernel configurations per chip and pairs models with speculative-decoding drafters (2.7x faster decode than Ollama in the author's test). · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — Local LLM runner used as Magnitude's baseline. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Coding agent that can use a local Magnitude model. · area: ai-llm
- [Codex](https://www.npmjs.com/package/@openai/codex) — OpenAI's coding agent, also listed as a Magnitude client. · area: ai-llm
- [OpenCode](https://opencode.ai) — Open-source coding agent, also listed as a Magnitude client. · area: ai-llm
- [DeepInfer](https://github.com/deepseek-ai/DeepInfer) — DeepSeek's newly open-sourced production inference stack, which serves prefix-cache hits from SSD (up to 26x faster time to first token on repeated prefixes). · area: ai-llm
- [3FS](https://github.com/deepseek-ai/3FS) — DeepSeek's distributed file system that stripes KV-cache files across many SSD nodes so their bandwidth adds up. · area: devops-infra
- [NumPy](https://numpy.org) — Used in the t-SNE early-exaggeration example. · area: utilities

## Worth learning next

- Structuring LLM prompts in a Node.js service for provider prompt caching (stable prefix first, variable input last).
- KV-cache management in serving engines like vLLM: paged attention, prefix caching and KV quantization.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/why-deepseek-stores-its-kv-cache
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a184bab6aec4155)
