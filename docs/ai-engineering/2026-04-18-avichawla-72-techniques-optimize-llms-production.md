---
title: "72 Techniques to Optimize LLMs in Production"
source: "Daily Dose of Data Science"
date: 2026-04-18
topic: ai-engineering
tags: [inference-serving, kv-cache, quantization, llm-cost, caching, rag]
link: "https://blog.dailydoseofds.com/p/72-techniques-to-optimize-llms-in"
gmail_thread: "19d9d1a43bfc47ef"
---

## Summary

A map of LLM serving optimisations grouped into nine layers: model compression, attention and architecture, decoding, KV cache, batching and scheduling, parallelism and kernels, application caching, input/output shaping, and routing. Every technique answers one of three bottlenecks: prefill compute, decode memory bandwidth, or the cost of everything around the model. A sponsored opener covers Blockify, which replaces raw RAG chunks with small question-answer "IdeaBlocks" to cut retrieval tokens.

## Key takeaways

- Prefill and decode are different workloads on the same GPU: a Llama 70B request on an H100 hits about 92% compute utilisation during prefill and about 28% during decode, because decode re-reads weights and the KV cache from HBM for every token. No single optimisation fixes both.
- Stacking techniques closes a 5-8x cost-per-token gap between a tuned vLLM/TensorRT-LLM deployment and naive FP16 with static batching; each one alone moves the number only a little.
- Memory first: a 70B model in FP16 is 140 GB of weights; INT8 halves that, INT4 quarters it, FP8 adds tensor-core speed on Hopper/Blackwell. MLA cut DeepSeek-V2's KV cache by 93.3%; SnapKV reports 92% KV compression with a 3.6x decode speedup.
- Batching is the big lever for memory-bound decode: continuous batching fills slots mid-flight, batching 32 requests cuts per-token cost about 85%, and prefill-decode disaggregation (used by Perplexity, Meta, Mistral) stops new prefills from freezing in-flight decodes.
- The cheapest call is the one you skip: provider prompt caching cuts cost up to 90% and latency up to 85% on long cached prefixes, semantic caching handles paraphrases, and batch APIs run at about half price for non-realtime jobs.
- Output tokens cost 3-10x input tokens (e.g. $3 vs $15 per million on Claude Sonnet 4), so cap response length, use structured output, compress prompts (LLMLingua reports up to 20x) and prefer RAG over stuffing the context.
- Route and cascade: send easy queries to small models, escalate on low confidence, and push deterministic work to function calls; a task-tuned 7B model can match a 70B model on a narrow domain.
- On RAG payloads: 5 chunks of about 300 tokens is 1,500 input tokens per query before generation; conflicting near-duplicate chunks also make answers confidently wrong. Blockify's ~98-token IdeaBlocks reported 3.09x fewer tokens and 13.55% better vector accuracy on its benchmark.

## Links

The email links are tracking redirects and the post could not be opened, so references are listed by title.

- Blockify GitHub repository — Pre-processing step that turns documents into deduplicated question-answer blocks before indexing (sponsor). (not read: fetch limit)
- 72 techniques visual (Daily Dose of DS) — The one-page grid of all techniques across the nine layers. (not read: fetch limit)
- LLMOps course (Daily Dose of DS), parts 3-8 and 12-14 — Longer write-ups on attention, decoding, input shaping, compression, KV cache, batching and routing. (not read: fetch limit)
- MLOps course (Daily Dose of DS), parts 9, 10 and 15 — Earlier parts on model compression and scheduling. (not read: fetch limit)
- PagedAttention explainer — Paging the KV cache like OS virtual memory to remove fragmentation. (not read: fetch limit)
- KV caching explainer — Why caching keys and values avoids recomputing attention for earlier tokens. (not read: fetch limit)
- Torch compile explainer — Graph-level compilation that fuses kernels automatically. (not read: fetch limit)
- Batch API endpoints — Provider batch modes for async jobs at about half the per-token price. (not read: fetch limit)
- Advisor strategy — A cascade-like pattern where a cheaper model works and a stronger one advises. (not read: fetch limit)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM serving engine with PagedAttention and continuous batching. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's optimised LLM inference library. · area: ai-llm
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — IO-aware exact attention kernels. · area: ai-llm
- [LLMLingua](https://github.com/microsoft/LLMLingua) — Prompt compression, up to about 20x with small quality loss. · area: ai-llm
- [AutoGPTQ](https://github.com/AutoGPTQ/AutoGPTQ) — GPTQ weight quantization. · area: ai-llm
- [AutoAWQ](https://github.com/casper-hansen/AutoAWQ) — Activation-aware weight quantization. · area: ai-llm

## Worth learning next

- Measure cache hit rates (provider prompt caching, semantic cache) on an existing LLM feature before changing models.
- Continuous batching and prefill-decode disaggregation in vLLM, and what they mean for autoscaling inference on Kubernetes.
- Model routing and cascades with a confidence signal, as a cost control in a Node.js API.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/72-techniques-to-optimize-llms-in
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d9d1a43bfc47ef)
