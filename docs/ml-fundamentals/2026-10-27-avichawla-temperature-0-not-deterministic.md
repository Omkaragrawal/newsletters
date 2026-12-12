---
title: "Why Temperature 0 Isn't Deterministic in LLM Inference"
source: "Daily Dose of Data Science"
date: 2026-10-27
topic: ml-fundamentals
tags: [llm-inference, floating-point, batching, vllm, evals]
link: "https://blog.dailydoseofds.com/p/why-temperature-0-isnt-deterministic"
gmail_thread: "1a17a7d3a1b2fb7a"
---

## Summary

Explains why the same prompt at temperature 0 can still give different completions from an inference server. Greedy argmax is deterministic, but the logits it reads are not: floating-point addition is not associative, and inference kernels change how they split sums (split-K matmuls, RMSNorm, split-KV attention) depending on the batch size, which depends on how many other users are on the server. A near-tie between two tokens can then flip, and because decoding is autoregressive the whole rest of the answer diverges. The fix is "batch-invariant" kernels, at a real throughput cost.

## Key takeaways

- fp16 has 11 significant bits; between 1024 and 2048 the spacing is 1.0, so `(1024 + 0.4) + 0.4 = 1024` but `1024 + (0.4 + 0.4) = 1025`. Order of summation changes results.
- A single forward pass is run-to-run deterministic for a fixed batch; the nondeterminism comes from batch size changing how kernels partition reductions, not from random thread completion order.
- Thinking Machines' experiment: 1,000 runs of one prompt on Qwen3-235B gave 80 unique completions; all agreed for 102 tokens, then split at a near-tie and diverged.
- Batch invariance: fix the split size (not the number of splits) and update the KV cache before attention so cached and new tokens reduce in the same order.
- Cost: on Qwen3-8B with 1,000 requests, default vLLM took 26 s, a first deterministic version 55 s, an improved kernel 42 s. vLLM exposes `VLLM_BATCH_INVARIANT=1` (beta); SGLang has `--enable-deterministic-inference` (~34% slower on average).
- It matters for reproducible evals, replaying a bad production output while debugging, and on-policy RL, not for casual chat.

## Links

- [Why Temperature 0 Isn't Deterministic in LLM Inference](https://blog.dailydoseofds.com/p/why-temperature-0-isnt-deterministic) — The issue itself; apart from a sponsor slot and the newsletter's own course links it has no outbound references. It traces nondeterminism at temperature 0 to batch-size-dependent reduction order in GPU kernels and presents batch-invariant kernels as the fix.

## Packages and tools

- [Deepgram Flux](https://deepgram.com) — Deepgram's voice model line; Flux TTS is the sponsored voice-agent item. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — Serving engine whose kernels change reduction strategy with batch size; offers a batch-invariant mode. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Serving framework with a deterministic-inference option built on batch-invariant kernels. · area: ai-llm
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — Attention kernels; split-KV (FlashDecoding-style) attention is one of the batch-dependent reductions. · area: ai-llm
- [NumPy](https://numpy.org) — Used to demonstrate that floating-point addition order changes the result. · area: utilities
- [Qwen3](https://huggingface.co/Qwen) — Model family (Qwen3-235B, Qwen3-8B) used in the nondeterminism examples. · area: ai-llm

## Worth learning next

- How continuous batching in vLLM interacts with reproducibility, and when to pay for deterministic mode in eval pipelines.
- Floating-point reduction order in general (also relevant to aggregations in databases and analytics jobs).

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/why-temperature-0-isnt-deterministic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17a7d3a1b2fb7a)
