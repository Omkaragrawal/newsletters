---
title: "KV Cache Engineering for LLM Serving"
source: "Daily Dose of Data Science"
date: 2026-09-07
topic: ai-engineering
tags: [kv-cache, llm-inference, vllm, quantization, gpu-memory]
link: "https://blog.dailydoseofds.com/p/kv-cache-engineering-for-llm-serving"
gmail_thread: "1a0787715e959124"
---

## Summary

A long guide that sorts twelve KV cache techniques by which term of the cache-size formula they shrink (KV heads, layers, retained tokens, stored width, bits per value, or duplicate blocks). Each technique gets a tiny runnable Python example plus the trade-off it leaves behind, and the article ends with a decision guide for choosing a model versus serving an existing one.

## Key takeaways

- Size the KV cache before you deploy: Llama 3.1 70B needs about 40 GB of BF16 cache for a single 128K-token sequence, so four long sequences cost 160 GB on top of the weights.
- Cache bytes = 2 (keys and values) x layers x KV heads x head size x tokens x bytes per value; every technique attacks one of these terms.
- Architecture choices (GQA/MQA, cross-layer attention, sliding windows, MLA, hybrid Mamba/DeltaNet layers, compressed sparse attention) must be trained in; a serving flag can't add them to a normal checkpoint.
- Serving-side levers that work on any model: FP8 KV cache (`vllm serve --kv-cache-dtype fp8`), PagedAttention allocation, automatic prefix caching, and CPU offloading (`--kv-offloading-size`).
- Sparse reads (Quest) cut attention work and latency but free no memory, because all entries stay resident.
- Prefix caching needs byte-identical tokenized prefixes: a timestamp in the system prompt or reordered JSON keys in tool schemas kills the hit rate.
- With a fixed cache pool, FP8 doubles tokens that fit while nvidia-smi shows the same allocated memory; check block counts, not total memory.
- Eviction (H2O, SnapKV, PyramidKV) discards context; test it on full agent traces with delayed references, not only needle-in-a-haystack.
- Order for an existing model: try FP8 first, then stable prompt prefixes, and add eviction only after workload-specific quality tests.

## Links

- [KV Cache Engineering for LLM Serving](https://blog.dailydoseofds.com/p/kv-cache-engineering-for-llm-serving) — The issue itself; it cites the GQA, Cross-Layer Attention, DeepSeek-V2 (MLA), Jamba, Quest, KIVI, H2O, SnapKV, PyramidKV and PagedAttention papers by name and the Gemma 3, Qwen3-Next and DeepSeek V4 model designs; its only outbound links are to the publisher's LLMOps course parts (not read: from issue text).

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine; shown with `--kv-cache-dtype fp8`, `--kv-cache-dtype-skip-layers sliding_window`, prefix caching and `--kv-offloading-size`/`--kv-offloading-backend native` · area: ai-llm
- [NumPy](https://numpy.org) — Used for the Quest page-scoring and quantization examples · area: utilities

## Worth learning next

- How PagedAttention and prefix caching work inside vLLM, and how to keep prompt templates stable for cache hits.
- Capacity planning for self-hosted LLMs on Kubernetes: weights plus KV cache per concurrent sequence.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/kv-cache-engineering-for-llm-serving
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0787715e959124)
