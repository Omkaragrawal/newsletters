---
title: "Continuous Batching vs Speculative Decoding"
source: "The AI Engineer"
date: 2026-10-17
topic: ai-engineering
tags: [inference, continuous-batching, speculative-decoding, vllm, gpu]
link: "https://theaiengineer.substack.com/p/continuous-batching-vs-speculative"
---

## Summary

Both techniques spend the same resource: GPU arithmetic that sits idle during decode, because each step is dominated by copying the model's weights from memory. Continuous batching spends it on more users per step (throughput), speculative decoding spends it on more tokens per user (latency). Speculation therefore helps a quiet server and does almost nothing for a busy one. Using the EAGLE-3 authors' own vLLM numbers on Llama 3.1 8B, the speedup was 1.75x at batch 2, 1.36x at 32 and 1.01x at 56.

## Key takeaways

- Decode is memory-bound: for one user, over 99% of a step is copying 16 GB of weights; extra users in the step cost only their own multiplications until the "ridge" (about 295 users on an H100 for this model).
- Continuous batching refills a slot as soon as its reply ends. In Anyscale's test it was about 2x faster than a well-tuned static batch; it is the default in vLLM, SGLang and TensorRT-LLM.
- Long contexts change the picture: every user's KV cache is read every step with almost no compute, so the GPU idles again and speculation can pay even at larger batches.
- Speculation maths: with a 10 ms model step and 1 ms drafter, four guesses with two accepted give three tokens in about 15 ms, roughly halving time per token.
- Low acceptance makes it slower than no drafter: n-gram drafting accepted only 23 to 36% in one benchmark and lost on chat and summaries at every load.
- Measure four things before enabling it: peak concurrency, TPOT target, traffic shape (output spread, predictability, decode share) and context length. Enable chunked prefill and prefix caching first.
- "Lossless" is only true in the maths: one engine matched its own non-speculative output on only 47.7% of prompts, so diff outputs with the flag on and off.

## Worth learning next

- vLLM scheduler limits, chunked prefill and prefix caching settings
- The roofline model for GPU inference (memory-bound vs compute-bound)
- Measuring TPOT and peak batch size from a vLLM /metrics endpoint
