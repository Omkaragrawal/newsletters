---
title: "A Guide to AI Inference Engineering"
source: "ByteByteGo"
date: 2026-06-15
topic: ai-engineering
tags: [inference, kv-cache, quantization, speculative-decoding, batching, llm-serving]
link: "https://blog.bytebytego.com/p/a-guide-to-ai-inference-engineering"
gmail_thread: "19ecbedd42a06b25"
---

## Summary

An explainer on inference engineering, the work of running trained models efficiently in production, which has spread beyond frontier labs as open models closed the gap with closed APIs. It builds everything on one split: prefill (process the whole prompt once, compute-bound, measured by time to first token) and decode (generate tokens one by one, memory-bandwidth-bound, measured by tokens per second). Six techniques are then sorted by which phase they help: batching, prefix caching, quantization, speculative decoding, parallelism and prefill/decode disaggregation. It ends with when self-hosting is worth it.

## Key takeaways

- Prefill and decode have opposite bottlenecks (compute vs memory bandwidth), so a fix for one rarely helps the other; that's why benchmarks report TTFT and TPS separately.
- Batching raises GPU throughput at the cost of per-user latency; every other technique works around that trade-off.
- Prefix caching only saves work up to the first differing token, so put shared content (system prompt, tools, docs) first and variable user input last.
- Quantizing from 16-bit to 8 or 4 bits typically gives 30-50% speed-ups, but sensitivity rises from linear weights to activations to KV cache to attention; most setups keep attention at full precision because errors compound across tokens.
- Speculative decoding (a small draft model proposes tokens, the big model verifies them in one pass) improves TPS but not TTFT, and is switched off at high batch sizes when the GPU has no spare compute.
- Tensor parallelism splits every layer across GPUs and needs NVLink-class bandwidth; expert parallelism spreads MoE experts and suits multi-node setups; production often uses tensor within a node and expert across nodes.
- Disaggregation runs prefill and decode on separate GPU pools and ships the KV cache between them; conditional disaggregation lets short or cached requests skip the hand-off.
- Self-host only when API costs are a real expense line, latency needs exceed what APIs deliver, or reliability needs exceed vendor SLAs; dedicated deployments can reach four nines vs about two for public APIs and cut cost around 80% at scale.

## Links

- [Hugging Face Hub documentation](https://huggingface.co/docs/hub/index) — Docs for the public model registry, cited for the 2M+ open models now hosted. (not read: fetch limit)
- [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437) — Technical report of the open MoE model cited as closing the gap with closed models. (not read: fetch limit)
- [Composer: Building a fast frontier model with RL](https://cursor.com/blog/composer) — Cursor's post on training its fast coding model. (not read: fetch limit)
- [Introducing Composer 2](https://cursor.com/blog/composer-2) — Cursor's follow-up model built on an open base with heavy inference work for low autocomplete latency. (not read: fetch limit)
- [DistServe: Disaggregating Prefill and Decoding for Goodput-optimized LLM Serving](https://arxiv.org/abs/2401.09670) — Paper that runs prefill and decode on separate GPUs to raise goodput under latency targets. (not read: fetch limit)
- [Efficient Memory Management for LLM Serving with PagedAttention](https://arxiv.org/abs/2309.06180) — The vLLM paper that pages the KV cache like virtual memory to cut fragmentation and raise batch sizes. (not read: fetch limit)
- [Anthropic prompt caching documentation](https://docs.claude.com/en/docs/build-with-claude/prompt-caching) — How cached prompt prefixes work and are billed in the Claude API. (not read: fetch limit)
- [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192) — The original speculative decoding paper using a draft model and parallel verification. (not read: fetch limit)
- [Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism](https://arxiv.org/abs/1909.08053) — NVIDIA paper that introduced intra-layer tensor parallelism. (not read: fetch limit)
- [Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer](https://arxiv.org/abs/1701.06538) — The paper behind modern mixture-of-experts routing. (not read: fetch limit)
- [NVIDIA NVLink and NVLink Switch](https://www.nvidia.com/en-us/data-center/nvlink/) — NVIDIA's high-bandwidth GPU interconnect that tensor parallelism relies on. (not read: fetch limit)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Open-source LLM serving engine built on PagedAttention with continuous batching · area: ai-llm
- [TensorRT](https://developer.nvidia.com/tensorrt) — NVIDIA's inference optimisation SDK, cited in the references · area: ai-llm
- [Megatron-LM](https://github.com/NVIDIA/Megatron-LM) — NVIDIA library for tensor and pipeline parallel training and serving (Megatron-Core) · area: ai-llm

## Worth learning next

- Restructure one of your LLM prompts so the static prefix comes first, and measure cached-token savings and TTFT before and after.
- Read the PagedAttention and DistServe papers to understand how KV-cache memory drives serving capacity.
- Work out the three self-hosting signals for your own AI feature: monthly API spend, latency target and required uptime.

## Source

- Issue on the web: https://blog.bytebytego.com/p/a-guide-to-ai-inference-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ecbedd42a06b25)
