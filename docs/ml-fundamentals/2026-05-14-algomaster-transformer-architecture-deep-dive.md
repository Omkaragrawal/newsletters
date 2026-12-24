---
title: "A deep dive into the Transformer architecture"
source: "AlgoMaster"
date: 2026-05-14
topic: ml-fundamentals
tags: [transformers, attention, llm-architecture, deep-learning]
link: "https://blog.algomaster.io/p/transformer-architecture"
gmail_thread: "19e24b27d6caf91c"
---

## Summary

A plain-language walk through the decoder-only Transformer that sits under today's LLMs. It starts from the 2017 encoder-decoder translation model, explains why text generation dropped the encoder, and then covers the four parts of each decoder block: causal multi-head self-attention, the feed-forward network, layer normalisation and residual connections. It closes with the end-to-end path from tokens to logits to a decoded next token, and points to the modern variants (GQA, MLA, RMSNorm, SwiGLU, hyper-connections) that current models use.

## Key takeaways

- A decoder block has four parts: causal multi-head self-attention (relations between tokens), a feed-forward network (per-token representation, expand then project back), normalisation, and residual connections that keep gradients flowing.
- Causal masking lets each training token attend only to itself and earlier tokens, so training matches generation, where future tokens don't exist yet.
- Modern models put normalisation before each sublayer (Pre-LN, from GPT-2 on) for more stable gradients, and many use RMSNorm instead of LayerNorm because it is cheaper with similar quality.
- Attention has evolved to cut KV-cache cost: grouped-query attention (Llama), multi-head latent attention (DeepSeek-V3), and compressed sparse attention (DeepSeek-V4).
- Inference path: tokenise and embed (with positions) -> stack of decoder blocks -> final norm -> linear layer on the last token's vector gives logits -> probabilities -> a decoding strategy picks the next token.

## Links

- [Attention Is All You Need (2017)](https://arxiv.org/abs/1706.03762) — The paper that introduced the encoder-decoder Transformer for translation. (not read: fetch limit)
- [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245) — Grouped-query attention, where groups of query heads share key/value heads to shrink the KV cache; used in Llama models. (not read: fetch limit)
- [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437) — DeepSeek's MoE model report, cited for multi-head latent attention, which compresses keys and values into a latent vector. (not read: fetch limit)
- [GLU Variants Improve Transformer](https://arxiv.org/abs/2002.05202) — Paper showing gated activations such as SwiGLU improve Transformer feed-forward layers. (not read: fetch limit)
- [Root Mean Square Layer Normalization](https://arxiv.org/abs/1910.07467) — RMSNorm, which drops mean-centring from LayerNorm to save compute; used by Qwen 3 and others. (not read: fetch limit)
- [Hyper-Connections](https://arxiv.org/abs/2409.19606) — A learnable generalisation of residual connections with multiple weighted paths. (not read: fetch limit)
- [mHC: Manifold-Constrained Hyper-Connections](https://arxiv.org/abs/2512.24880) — DeepSeek's constrained version of hyper-connections that keeps training stable at scale, cited as used in DeepSeek-V4. (not read: fetch limit)
- Also referenced in the issue without a clean link available: the GPT-1 paper (2018), a diagram of causal multi-head attention internals, Meta Llama, multi-head latent attention, DeepSeek-V4, LayerNorm, Qwen 3, residual connections and ResNet, decoding strategies, and the author's LLM-from-scratch article series. (not read: fetch limit)

## Worth learning next

- KV cache sizing and how GQA/MLA change memory per request when serving LLMs.
- Decoding strategies (greedy, top-k, top-p, temperature) and how they show up in API parameters.
- Build a tiny decoder-only Transformer in code to see masking and Pre-LN in practice.

## Source

- Issue on the web: https://blog.algomaster.io/p/transformer-architecture
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e24b27d6caf91c)
