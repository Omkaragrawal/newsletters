---
title: "Advanced NLP Interview #10 - The Absolute Position Cliff"
source: "AI Interview Prep"
date: 2026-10-24
topic: ml-fundamentals
tags: [transformers, long-context, kv-cache, interview-prep]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-10-the-absolute"
---

## Summary

The interview question: a model trained with learned absolute positional embeddings at 4K context needs 16K, and someone proposes resizing the position table and fine-tuning. The answer explains that a learned position embedding is a lookup table, so row 4,097 has never received a gradient and every token beyond it gets random-init noise, a cliff rather than a gradual decline. Fine-tuning fixes the table but not attention behaviour at long distance, the compute and memory bill or a misleading evaluation. Senior answers warm-start or interpolate positions, use a length-mixed curriculum and choose relative encodings such as RoPE for future models.

## Key takeaways

- Learned absolute positions do not extrapolate; quality falls off at the last trained position.
- New rows trained from scratch get weak or misleading gradients: padding starves far positions, and packing short documents gives them no real long-range dependencies.
- Attention heads only learned patterns for keys under 4K tokens away, and 4x more keys dilute the softmax, so retrieval at distance still breaks.
- Going from 4K to 16K costs about 16x attention compute and 4x KV cache memory per session, cutting concurrency per GPU.
- Long-document perplexity hides the problem because most predictions need only local context; test retrieval at depth (needle-in-a-haystack, RULER).
- Fixes: copy existing rows to warm-start (as Longformer did from RoBERTa), interpolate positions into the trained range, and continue pretraining on mixed lengths.

## Worth learning next

- RoPE and position interpolation methods for context extension
- How context length drives KV cache memory and GPU concurrency in vLLM
- Long-context evaluation with needle-in-a-haystack and RULER-style tests
