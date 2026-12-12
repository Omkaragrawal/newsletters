---
title: "How LLM Inference Actually Works: KV Cache, Batching, Quantization"
source: "The Coding Gopher"
date: 2026-11-27
topic: ai-engineering
tags: [llm-inference, kv-cache, quantization, batching, vllm]
link: "https://thecodinggopher.substack.com/p/how-llm-inference-works"
gmail_thread: "1a219aa1d78432ef"
---

## Summary

An explainer on the two phases of LLM inference: a compute-bound parallel prefill over the prompt and a memory-bandwidth-bound token-by-token decode. It sizes the KV cache, then covers the serving tricks (paged KV memory, prefix caching, continuous batching, chunked prefill, quantization, speculative decoding) that engines like vLLM and TensorRT-LLM use to cut bytes read per token.

## Key takeaways

- Prefill sets time to first token (TTFT); decode sets time per output token and is limited by reading weights. An 8B FP16 model (16 GB) on an H100 (~3.35 TB/s) caps a single stream near 200 tokens/s.
- KV cache for Llama 3 8B is about 128 KB per token, so an 8K conversation holds ~1 GB; the cache, not the weights, usually limits concurrency.
- Grouped-query attention, PagedAttention (fragmentation waste from 60-80% down to under 4%), prefix caching and FP8 KV cache all shrink KV memory.
- Continuous batching refills a finished request's slot on the next decode step; chunked prefill interleaves long prompts so streams don't stall.
- FP8 weights are close to free in quality; INT4 (GPTQ/AWQ) fits 70B in ~35-40 GB but needs evaluation on your workload.
- Speculative decoding lets a draft model propose tokens that the big model verifies in one pass, giving 2-3 tokens per expensive pass with the same output distribution.
- Track TTFT, time per output token and total tokens/s per GPU; batch size trades latency for throughput.

## Links

- [How LLM Inference Actually Works: KV Cache, Batching, Quantization](https://thecodinggopher.substack.com/p/how-llm-inference-works) — The article itself; it has no outbound links (it mentions the vLLM and Orca papers without linking them, and the web copy is cut for paid readers while the email is complete). It explains compute-bound prefill versus memory-bound decode, sizes the KV cache, and covers paged KV memory, prefix caching, continuous batching, chunked prefill, quantization and speculative decoding.

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Open-source LLM serving engine that introduced PagedAttention and does continuous batching and prefix caching. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's library for optimised LLM inference on its GPUs, the article's other example engine. · area: ai-llm
- [Llama 3](https://www.llama.com/) — Meta's open-weight model family; the 8B and 70B models are used to size weights and KV cache. · area: ai-llm
- [GPTQ](https://github.com/IST-DASLab/gptq) — Post-training method and reference code for quantizing model weights to about 4 bits. · area: ai-llm
- [AWQ](https://github.com/mit-han-lab/llm-awq) — Activation-aware weight quantization for 4-bit LLM inference. · area: ai-llm

## Worth learning next

- Running vLLM behind a Node.js API and reading its metrics (TTFT, tokens/s, KV cache usage).
- How provider prompt caching works and how to structure prompts for prefix hits.
- GPU inference autoscaling on Kubernetes.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-llm-inference-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a219aa1d78432ef)
