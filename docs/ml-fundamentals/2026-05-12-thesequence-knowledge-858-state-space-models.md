---
title: "The Sequence Knowledge #858: How State Space Models Went from Curiosity to Serious Transformer Competitor"
source: "TheSequence"
date: 2026-05-12
topic: ml-fundamentals
tags: [state-space-models, transformers, long-context, model-architecture, inference]
link: "https://thesequence.substack.com/p/the-sequence-knowledge-858-how-state"
gmail_thread: "19e1bc70913c9b00"
---

## Summary

An explainer on state space models (SSMs) as a challenger to transformers. The motivation: self-attention costs O(n²) in sequence length, and at million-token contexts or with a 70B model whose KV cache alone can take around 40 GB of VRAM, that cost becomes the real engineering bottleneck. SSMs offer linear time, constant memory at inference and no KV cache, and the author argues that by March 2026 they increasingly match transformers on perplexity, in-context learning and reasoning. Free preview only: the email stops before the mathematical foundations section.

## Key takeaways

- Attention's quadratic cost and the KV cache's memory footprint (tens of GB for a 70B model) are what limit long-context inference in practice.
- SSMs trade attention for a recurrent state: linear compute in sequence length, constant inference memory and no KV cache to store.
- The open question has been quality, not speed: whether SSMs match transformers on language modelling, in-context learning and reasoning, which the author says they increasingly do.

## Links

- The email links nothing beyond the post itself; the rest of the article is paywalled. (not read: paywall)

## Worth learning next

- Mamba and selective state spaces, and hybrid attention-SSM models.
- How KV-cache size scales with model size and context, and its effect on serving cost.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-knowledge-858-how-state
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e1bc70913c9b00)
