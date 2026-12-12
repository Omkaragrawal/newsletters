---
title: "How to actually read an LLM's name"
source: "Daily Dose of Data Science"
date: 2026-12-02
topic: ml-fundamentals
tags: [quantization, gguf, mixture-of-experts, rlhf, local-llms]
link: "https://blog.dailydoseofds.com/p/how-to-actually-read-an-llms-name"
gmail_thread: "1a23401cfb32f2a6"
---

## Summary

Decodes a model file name like `Qwen3.8-27B-UD-Q4_K_M.gguf` piece by piece to explain why two downloads of the same 27B model differ so much in size, covering parameter counts, MoE naming, instruct vs base, quantization formats and memory budgeting for local inference. A second section compares RLHF, DPO and GRPO by how much training machinery each needs.

## Key takeaways

- Family, version and size (27B) come first; a date suffix like `-2507` marks the release; `Instruct` means further tuned to follow requests (base models just continue text).
- MoE names such as `2.4T-A95B` give total parameters (drives memory) and active parameters per token (drives compute).
- `Q4` = mostly 4-bit codes; `K` = llama.cpp block quantization with per-block scales (why a 4-bit 27B file is about 16.6 GB, not 13.5 GB); `S/M` = how many sensitive weights get extra bits; `UD` (Unsloth Dynamic) keeps more precision where rounding hurts most; `.gguf` is the container format llama.cpp reads.
- Memory budget = weights + KV cache (grows with context length) + runtime working memory; a 16.6 GB file on 24 GB leaves about 7 GB for context.
- RLHF with PPO runs four models per step (policy, frozen reference, reward model, critic); DPO needs only policy + reference and preference pairs but has no online exploration; GRPO (DeepSeek) drops the critic by using group mean/std of verifier scores as the baseline.

## Links

- [Magnitude](https://github.com/magnitudedev/magnitude) — Open-source (Apache 2.0) inference engine that splits a model across GPU, RAM and SSD so it can run on ordinary Macs and PCs, even without a dedicated GPU; the README also warns that two desktop versions need a manual reinstall to update.

## Packages and tools

- [Magnitude](https://github.com/magnitudedev/magnitude) — Open-source local inference engine that spreads a model across GPU, RAM and SSD; the issue says it profiles your hardware to recommend models that fit, and its CLI installs from npm as `@magnitudedev/cli`. · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — C/C++ LLM inference runtime that reads `.gguf` files and defines the K-quant block formats such as Q4_K_M. · area: ai-llm
- [Unsloth](https://github.com/unslothai/unsloth) — Fine-tuning and quantization project whose Unsloth Dynamic (UD) GGUF variants keep extra precision on the weights most hurt by rounding. · area: ai-llm
- [Hugging Face Hub](https://huggingface.co/) — Model hosting site where the differently sized GGUF downloads of the same model are listed. · area: ai-llm

## Worth learning next

- Running quantized models locally (llama.cpp, Ollama) behind a Node.js service and sizing KV cache for your context length.
- When to self-host vs call an API, based on memory, throughput and quality trade-offs of quantization.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-to-actually-read-an-llms-name
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23401cfb32f2a6)
