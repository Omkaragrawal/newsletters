---
title: "Advanced NLP Interview #12 - The Attention Slicing Trap"
source: "AI Interview Prep"
date: 2026-10-27
topic: ml-fundamentals
tags: [transformers, interview-prep, gpu, kv-cache]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-12-the-attention"
---

## Summary

An interview scenario: doubling attention heads from 16 to 32 with `d_model` fixed left quality flat and cut throughput. The answer is that head count doesn't add capacity; it re-slices the same width (`head_dim = d_model / n_heads`), so every head gets narrower, the extra heads are largely redundant, and softmax overhead doubles. Production models treat `head_dim` as the invariant and derive head count from width.

## Key takeaways

- With `d_model = 2048`, 16x128 and 32x64 have identical Q/K/V/O parameter counts, projection FLOPs and KV-cache size: same "pizza", thinner slices.
- Narrow heads are weaker: each head's TxT score matrix has rank at most `head_dim`, the low-rank bottleneck.
- Head-pruning work ("Are Sixteen Heads Really Better than One?") shows many heads can be removed at inference with little loss, so more heads mostly buys near-duplicates.
- Matmul FLOPs stay constant but softmax work scales with heads x T^2, so it doubles; kernels drift from tensor-core-bound towards softmax-bound with smaller, less efficient tiles.
- Rule of thumb: fix `head_dim` around 128 (Llama 3 8B = 4096/32, 70B = 8192/64), pick sizes your attention kernels are optimised for (64 or 128), and get more capacity from width or depth.
- Separate knobs: query heads shape quality; KV heads drive KV-cache size and decode bandwidth (what grouped-query attention tunes).

## Worth learning next

- Grouped-query and multi-query attention and their effect on KV-cache memory when serving models.
- Running iso-params / iso-FLOPs ablations before changing architecture hyperparameters.
