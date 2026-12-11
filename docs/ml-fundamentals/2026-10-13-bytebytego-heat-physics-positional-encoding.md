---
title: "How the Math Used in 19th-Century Heat Physics Helps LLMs Understand Sentences"
source: "ByteByteGo"
date: 2026-10-13
topic: ml-fundamentals
tags: [transformers, positional-encoding, llm-fundamentals, embeddings]
link: "https://blog.bytebytego.com/p/how-the-math-used-in-19th-century"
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

## Worth learning next

- How RoPE scaling (e.g. YaRN, NTK-aware scaling) extends context windows, which explains the context limits you hit when calling LLM APIs from a Node.js service.
- Why long prompts degrade ("lost in the middle") and how that should shape how you order retrieved chunks in a RAG backend.
