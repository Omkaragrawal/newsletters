---
title: "AI Agent Engineering Interview #45 - The Online Softmax Trick"
source: "AI Interview Prep"
date: 2026-11-16
topic: ml-fundamentals
tags: [softmax, flash-attention, numerical-stability, gpu, inference]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-45"
---

## Summary

An interview-style explainer on why the max-subtraction in softmax matters and why it makes a single-pass softmax hard. Dropping the max is mathematically equivalent but overflows or underflows in low-precision formats on real attention logits. The fix used by FlashAttention is online softmax: keep a running max and running sum, and rescale earlier work when a larger max appears.

## Key takeaways

- exp() overflows in FP16 once x passes about 11 (about 88 in BF16/FP32); inf/inf and 0/0 both produce NaN, which then propagates through every later layer.
- Subtracting the max makes the largest term exp(0) = 1, so the denominator is at least 1 and cannot overflow.
- These failures do not show up in unit tests with small random inputs; they appear on long contexts or outlier logits in production.
- The max is a global property, so naive softmax needs three passes (max, sum, normalize); at long context each pass is a round trip to HBM, and attention is memory-bound.
- Online softmax streams chunks with running max m and sum l, updating l = l * exp(m - m') + sum(exp(a - m')) when a new max m' appears, so nothing is re-read.
- FlashAttention applies the same rescaling to the output accumulator, so the full attention matrix is never materialised.

## Worth learning next

- How FlashAttention and paged KV caches affect LLM serving cost and latency.
- Floating-point formats (FP16, BF16, FP8) and their range/precision trade-offs.
- Memory-bound versus compute-bound workloads, which also applies to backend performance work.
