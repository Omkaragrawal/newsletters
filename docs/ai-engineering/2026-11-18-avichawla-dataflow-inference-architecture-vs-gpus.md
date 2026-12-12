---
title: "The next AI inference architecture, clearly explained (4x faster than GPUs)"
source: "Daily Dose of Data Science"
date: 2026-11-18
topic: ai-engineering
tags: [llm-inference, gpu, prefill-decode, kv-cache, diffusion-llm]
link: "https://blog.dailydoseofds.com/p/the-next-ai-inference-architecture"
gmail_thread: "1a1ebe2aa2c8a872"
---

## Summary

Explains why single-request LLM decode on GPUs is bound by memory bandwidth rather than compute, and how dataflow chips (SambaNova's RDU) avoid the per-kernel round trips to HBM by laying a whole decoder layer out spatially on the chip. It walks through kernel boundaries, the limits of kernel fusion, memory tiers, multi-chip streaming and disaggregated prefill/decode, with a small OpenAI-SDK script that measures prefill time and decode tokens/s. A second section contrasts autoregressive LLMs with masked diffusion LLMs.

## Key takeaways

- Decode ceiling for one request: tokens/s <= memory bandwidth / bytes of weights read per token (an H100 at 3.35 TB/s with ~40B active BF16 params gives ~42 tokens/s).
- Decode does roughly 1 FLOP per byte read, so it sits ~300x below an H100's compute limit; adding FLOPs does not help, cutting bytes moved does.
- Each GPU kernel writes to HBM and the next reads it back; vLLM/SGLang reach only ~50% of H100 bandwidth on a 1B model, a hand-built megakernel ~78%.
- Agent loops spend 71-98% of runtime in model inference; prefix caching removes most repeated prefill, so decode dominates.
- Disaggregated inference runs prefill and decode on different hardware because they stress it differently.
- Diffusion LLMs can finalise several tokens per step but break standard KV-cache reuse because attention is bidirectional; fewer steps does not automatically mean lower latency.

## Links

- [The next AI inference architecture, clearly explained (4x faster than GPUs)](https://blog.dailydoseofds.com/p/the-next-ai-inference-architecture) — The issue itself; its outbound links go only to the partner (SambaNova) and to the newsletter's own diffusion-model series, so there are no separate references. It explains why single-request decode is memory-bandwidth bound, how a dataflow chip keeps a decoder layer on-chip, and how diffusion LLMs differ from autoregressive ones.

## Packages and tools

- [SambaNova Cloud](https://cloud.sambanova.ai) — Inference service on SambaNova's RDU dataflow chips with an OpenAI-compatible API; the demo measured 179 tokens/s decode on GLM-5.3 (partner content) · area: ai-llm
- [openai-python](https://github.com/openai/openai-python) — Official OpenAI Python SDK, pointed at SambaNova's base URL to stream a request and read server timings · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput open-source LLM inference and serving engine · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Open-source LLM serving framework with its own scheduler and cache-aware router · area: ai-llm

## Worth learning next

- Measure prefill vs decode split (TTFT vs tokens/s) for the LLM calls in your own Node.js services.
- Prefix/prompt caching and KV-cache behaviour in vLLM or your provider's API.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-next-ai-inference-architecture
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ebe2aa2c8a872)
