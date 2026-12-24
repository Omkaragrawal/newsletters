---
title: "The Sequence Knowledge #874: Transformers or Not?"
source: "TheSequence"
date: 2026-06-09
topic: ml-fundamentals
tags: [transformers, model-architecture, state-space-models, long-context]
link: "https://thesequence.substack.com/p/the-sequence-knowledge-874-transformers"
gmail_thread: "19eac1652e6b7a53"
---

## Summary

An opinion explainer on whether the Transformer is AI's final architecture. The author credits its dominance to the best scaling story in deep learning: more data, parameters, compute, context and better training recipes keep improving it smoothly, and attention is general enough for text, code, images, audio, proteins and tool traces. The cost is attention itself: full self-attention grows badly with sequence length and the KV cache grows with context, so the model remembers by keeping a large explicit token memory. The author bets Transformers are the first truly scalable architecture that will be absorbed into something richer. Free preview only: the email stops before the section on alternatives.

## Key takeaways

- The Transformer wins on industrial scalability, not elegance or efficiency: it is simple, parallel to train and improves predictably with scale.
- Its memory model is explicit and token-indexed (the KV cache), which is powerful but makes long context expensive in compute and memory.
- The live question is not whether Transformers are good but whether they are final; hybrids and alternatives (such as state space models) target the attention and KV-cache costs.

## Links

- The email links nothing beyond the post itself; the rest of the article is paywalled. (not read: paywall)

## Worth learning next

- Hybrid attention and state-space models, and how they cut KV-cache memory at long context.
- How KV-cache size drives LLM serving cost and batch size.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-knowledge-874-transformers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eac1652e6b7a53)
