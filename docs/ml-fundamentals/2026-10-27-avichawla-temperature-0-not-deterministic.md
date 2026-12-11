---
title: "Why Temperature 0 Isn't Deterministic in LLM Inference"
source: "Daily Dose of Data Science"
date: 2026-10-27
topic: ml-fundamentals
tags: [llm-inference, floating-point, batching, vllm, evals]
link: "https://blog.dailydoseofds.com/p/why-temperature-0-isnt-deterministic"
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

## Worth learning next

- How continuous batching in vLLM interacts with reproducibility, and when to pay for deterministic mode in eval pipelines.
- Floating-point reduction order in general (also relevant to aggregations in databases and analytics jobs).
