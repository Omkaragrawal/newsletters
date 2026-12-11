---
title: "AI Agent Engineering Interview #46 - The Bit-Identical Trap"
source: "AI Interview Prep"
date: 2026-11-17
topic: ml-fundamentals
tags: [flash-attention, floating-point, numerical-testing, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-46"
---

## Summary

An interview-style walkthrough of why a ~1e-7 difference between Flash Attention and naive attention is not a bug. Flash Attention computes the exact same softmax(QK^T)V, only in a different summation order, and floating-point addition is not associative. The post gives a method for telling numerical noise from real kernel bugs.

## Key takeaways

- "Exact" is not "bit-identical": even naive attention differs across GPUs, batch sizes and kernels.
- Judge differences against machine epsilon for the dtype: FP32 ~1.2e-7, FP16 ~1e-3, BF16 ~8e-3.
- Use dtype-aware tolerances (e.g. `torch.testing.assert_close` defaults: FP32 rtol 1.3e-6/atol 1e-5, BF16 rtol 1.6e-2).
- Compare both implementations against an FP64 reference rather than against each other.
- Real bugs are structured: NaN/Inf on large logits, errors at tile boundaries or masked/padded positions, error scaling with input magnitude; noise is small and uniform.
- Validate end to end (perplexity unchanged); a different greedy token on a near-tie is not a regression.

## Worth learning next

- Floating-point determinism and why it matters when testing numeric code (including JS `Number` sums in financial code).
- How Flash Attention's tiling and online softmax work.
