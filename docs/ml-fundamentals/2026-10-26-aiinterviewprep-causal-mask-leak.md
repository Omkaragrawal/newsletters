---
title: "Advanced NLP Interview #11 - The Causal Mask Leak"
source: "AI Interview Prep"
date: 2026-10-26
topic: ml-fundamentals
tags: [transformers, interview-prep, numerical-stability, floating-point, testing]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-11-the-causal"
gmail_thread: "1a17735f2bf45c7f"
---

## Summary

The interview question: an autoregressive model reaches a suspiciously low training loss but generates garbage, so what do you check in attention, and how can a -inf mask or a "large negative" mask still give NaNs or leaks under mixed precision? The answer is that this pattern points to a causal mask leak: during training the model can see future tokens, which do not exist at inference. You prove the leak with a future-perturbation test before reading mask code. The dangerous case is a fully masked row, where -inf fails loudly with NaNs and a finite mask fails silently with a leak, and fp16 limits can turn one into the other.

## Key takeaways

- Future-perturbation test: change tokens after position t, re-run the forward pass, and assert the logits at positions up to t do not change; if they move, something sees the future.
- Common causes: tril and triu swapped or an off-by-one diagonal, inverted boolean semantics (nn.MultiheadAttention treats True as blocked, F.scaled_dot_product_attention treats True as allowed), a custom attention that applies only the padding mask, or labels not shifted by one.
- A fully masked row (a query with no valid keys, common with left padding plus a causal mask) with -inf computes -inf - (-inf) = NaN in softmax, and one NaN row poisons the backward pass.
- A finite "large negative" mask avoids NaNs, but the row becomes a near-uniform distribution over all positions, future ones included: a silent leak.
- In fp16 (max about 65,504), -1e9 becomes -inf when cast, and adding finfo.min twice overflows to -inf, so the "safe" mask turns back into the NaN mask.
- What production code does: fused causal kernels (SDPA is_causal=True, FlashAttention causal=True), upcasting logits to fp32 before softmax, masked_fill with a dtype-aware minimum instead of chained additive masks, explicitly zeroing fully masked rows and excluding them from the loss, and running the perturbation test in CI.

## Links

- [torch.nn.MultiheadAttention](https://docs.pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html) — PyTorch's multi-head attention layer. In both its attn_mask and key_padding_mask, a boolean True marks a position that may not be attended to.
- [torch.nn.functional.scaled_dot_product_attention](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html) — PyTorch's functional attention op. Here a boolean True in attn_mask means the position is included, the opposite of MultiheadAttention, and is_causal=True applies a lower-triangular mask and cannot be combined with attn_mask.

## Packages and tools

- [PyTorch](https://pytorch.org/) — Deep learning framework whose two attention APIs use opposite boolean mask conventions, the trap the post describes. · area: ai-llm
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — Fused, memory-efficient attention kernels; its causal=True mode never builds the mask and skips fully masked blocks. · area: ai-llm

## Worth learning next

- Write the future-perturbation test as a small PyTorch unit test for a toy attention layer.
- Mixed-precision training basics (fp16 vs bf16 ranges, loss scaling).

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/advanced-nlp-interview-11-the-causal
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17735f2bf45c7f)
