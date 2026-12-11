---
title: "How to actually read an LLM's name"
source: "Daily Dose of Data Science"
date: 2026-12-02
topic: ml-fundamentals
tags: [quantization, gguf, mixture-of-experts, rlhf, local-llms]
link: "https://blog.dailydoseofds.com/p/how-to-actually-read-an-llms-name"
---

## Summary

Decodes a model file name like `Qwen3.8-27B-UD-Q4_K_M.gguf` piece by piece to explain why two downloads of the same 27B model differ so much in size, covering parameter counts, MoE naming, instruct vs base, quantization formats and memory budgeting for local inference. A second section compares RLHF, DPO and GRPO by how much training machinery each needs.

## Key takeaways

- Family, version and size (27B) come first; a date suffix like `-2507` marks the release; `Instruct` means further tuned to follow requests (base models just continue text).
- MoE names such as `2.4T-A95B` give total parameters (drives memory) and active parameters per token (drives compute).
- `Q4` = mostly 4-bit codes; `K` = llama.cpp block quantization with per-block scales (why a 4-bit 27B file is about 16.6 GB, not 13.5 GB); `S/M` = how many sensitive weights get extra bits; `UD` (Unsloth Dynamic) keeps more precision where rounding hurts most; `.gguf` is the container format llama.cpp reads.
- Memory budget = weights + KV cache (grows with context length) + runtime working memory; a 16.6 GB file on 24 GB leaves about 7 GB for context.
- RLHF with PPO runs four models per step (policy, frozen reference, reward model, critic); DPO needs only policy + reference and preference pairs but has no online exploration; GRPO (DeepSeek) drops the critic by using group mean/std of verifier scores as the baseline.

## Worth learning next

- Running quantized models locally (llama.cpp, Ollama) behind a Node.js service and sizing KV cache for your context length.
- When to self-host vs call an API, based on memory, throughput and quality trade-offs of quantization.
