---
title: "A word in an LLM doesn't keep its own meaning"
source: "newline (fullstack.io)"
date: 2026-08-20
topic: ml-fundamentals
tags: [attention, transformers, llm-fundamentals, embeddings]
link: ""
gmail_thread: "1a01c061fcc844a2"
---

## Summary

A short newline mail (promoting a free workshop) that explains the value step of self-attention with a measured GPT-2 example. In "The kids ate the cake because they were hungry", the pronoun "they" puts 70.7% of its attention on "kids" and 1.6% on "cake", and the model then rebuilds "they" by mixing every word's value vector in those same proportions. After that one step, "they" is far closer to what "kids" contributed than to "cake", showing that a word's representation is assembled from its context each time the model reads.

## Key takeaways

- Attention weights are only a measurement; the actual rewrite happens when the model mixes the value vectors in those proportions. Query is what a word searches with, key is the "sign outside" it holds up, value is what it hands over.
- In GPT-2, "they" goes in carrying almost nothing about children and comes out with 0.992 similarity to the value from "kids" versus 0.216 to "cake".
- Every word in the sentence is rebuilt this way at the same time, out of whatever it matched.
- The same unchanged code reaches across sentence boundaries: in a paragraph, "them" attends 62% to "trees" 17 words back across two full stops. GPT-2 runs this 144 times (12 layers x 12 heads).

## Worth learning next

- Rebuild one attention head in a notebook (GPT-2 small via Hugging Face) and print the attention weights and the mixed value vectors for your own sentences.
- How this per-token mixing cost grows with context length, which explains KV caching and long-context pricing in the LLM APIs you call from Node.js.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a01c061fcc844a2)
