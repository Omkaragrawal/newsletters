---
title: "How the Math Used in 19th-Century Heat Physics Helps LLMs Understand Sentences"
source: "ByteByteGo"
date: 2026-10-13
topic: ml-fundamentals
tags: [transformers, positional-encoding, llm-fundamentals, embeddings]
link: "https://blog.bytebytego.com/p/how-the-math-used-in-19th-century"
gmail_thread: "1a135e945693f61b"
---

## Summary

The issue explains why a transformer needs positional encoding and why the original design used sine and cosine waves, the same tools Fourier used to describe heat spreading through a metal bar. Plain attention has no idea of order: swapping "Alice" and "Bob" just reorders the outputs without the model knowing who trusts whom. Positional encodings turn each position into a bounded vector built from sine/cosine pairs that rotate at different speeds, which is added to the token embedding. Because shifting by a fixed offset always rotates each pair by a fixed angle, the model gets a consistent way to learn relative distance. The article ends with RoPE, learned embeddings, ALiBi and causal masking as other ways models get order information.

## Key takeaways

- Token embeddings are looked up by ID, so the same word gets the same vector at position 2 or 20; order has to be injected separately.
- Array indexes are not features: attention only uses order if position is part of the numbers it computes on.
- A single integer position is a poor input (unbounded, one feature); several sine/cosine pairs give bounded values that vary at multiple scales.
- Using both sine and cosine resolves the ambiguity of one coordinate; several rotation speeds stop positions one full cycle apart from colliding.
- The original transformer simply adds the position vector to the token embedding; training learns to use the mixed signal.
- RoPE rotates query and key pairs by position so the attention score depends on relative distance, and is what most current LLMs use.
- Being able to compute an encoding for position one million does not mean the model handles that context well; long-context quality still depends on training.

## Links

- [The Analytical Theory of Heat](https://www.cambridge.org/core/books/the-analytical-theory-of-heat/F6D4802336FABD1116DDA4AA3FE6EFAA) — Cambridge's reissue of the English translation of Fourier's 1822 treatise, which analysed heat conduction in solids with infinite series of sines and cosines (Fourier series); the article's starting point for sinusoidal encodings.
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — The 2017 paper that introduced the Transformer, an architecture built only on attention with no recurrence or convolution; the article cites it for the fixed sine/cosine position vectors added to token embeddings.
- [Self-Attention and Positional Encoding — Dive into Deep Learning](https://d2l.ai/chapter_attention-mechanisms-and-transformers/self-attention-and-positional-encoding.html) — Textbook chapter that shows why self-attention ignores order and compares learned and sinusoidal absolute embeddings, RoPE, ALiBi and no encoding at all, including how each extrapolates to longer sequences.
- [Self-Attention with Relative Position Representations](https://aclanthology.org/N18-2074/) — The 2018 paper that extends self-attention to use the distance between elements rather than only absolute positions added to inputs, gaining 1.3 and 0.3 BLEU on WMT 2014 English-German and English-French translation.
- [RoFormer: Enhanced Transformer with Rotary Position Embedding](https://arxiv.org/abs/2104.09864) — The paper that introduced RoPE, which encodes each token's absolute position as a rotation so relative distance falls directly out of the attention score; it handles variable lengths, decays attention with distance and works with linear attention.
- [LLaMA: Open and Efficient Foundation Language Models](https://arxiv.org/abs/2302.13971) — Meta's 2023 paper on the 7B to 65B LLaMA models trained only on public data, where the 13B model beats GPT-3 on most benchmarks; the article cites it as a model family that uses RoPE.
- [Train Short, Test Long: Attention with Linear Biases Enables Input Length Extrapolation](https://arxiv.org/abs/2108.12409) — The ALiBi paper: instead of position embeddings it subtracts a distance-proportional penalty from attention scores, so a model trained on 1,024 tokens handles 2,048 at inference while training about 11% faster.
- [The Impact of Positional Encoding on Length Generalization in Transformers](https://arxiv.org/abs/2305.19466) — Finds that ALiBi, rotary and absolute encodings generalise poorly to longer inputs on reasoning and math tasks, while decoder models with no positional encoding do better and can still represent absolute and relative position.

## Worth learning next

- How RoPE scaling (e.g. YaRN, NTK-aware scaling) extends context windows, which explains the context limits you hit when calling LLM APIs from a Node.js service.
- Why long prompts degrade ("lost in the middle") and how that should shape how you order retrieved chunks in a RAG backend.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-the-math-used-in-19th-century
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a135e945693f61b)
