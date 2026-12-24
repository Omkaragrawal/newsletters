---
title: "New thread from Devansh: Fractal Embeddings"
source: "Artificial Intelligence Made Simple"
date: 2026-02-10
topic: ai-engineering
tags: [embeddings, vector-search, matryoshka-embeddings, retrieval, hnsw]
link: ""
gmail_thread: "19c45b262e901b0b"
---

## Summary

A subscriber-chat post in which Devansh announces "Fractal Embeddings", a training method for embeddings whose short prefixes carry coarse meaning and whose full length carries fine distinctions. It starts from Matryoshka Representation Learning (MRL), where a truncated embedding is just a blurrier copy of the full one, and changes the supervision so that each prefix length is trained on a different level of a label hierarchy. One embedding can then serve fast coarse triage and precise fine-grained search with no router and no extra inference cost. Code, paper and benchmarks are in the author's research repo.

## Key takeaways

- The core trade-off in retrieval: more dimensions give more nuance, fewer give faster search. MRL lets you truncate (say 256d to 64d) and still get usable results, but the short prefix holds the same information, only coarser.
- Fractal embeddings align prefix supervision with a semantic hierarchy: 64d prefixes are trained on coarse labels, the full 256d on fine labels, so truncation becomes "semantic zoom" rather than resolution loss, and the prefix length itself acts as the routing decision.
- Reported results across eight datasets, six domains and three encoder families: the 64d prefix reaches 97.5% coarse accuracy versus 95.8% for a full 256d encoder trained only on coarse labels, searches are 3.7x faster on HNSW indexes, and average compute is 38% lower than MRL at higher mixed accuracy, with one model replacing two specialist encoders.
- The alignment is what matters: training both label levels uniformly at every prefix gives almost no steerability, and inverting the alignment reverses the effect, which the author presents as causal evidence (pooled effect size d = 1.49, p = 0.0003). A capacity-demand result predicts the right prefix length per domain (R² = 0.964).
- These are the author's own early claims from a chat post; check the repo's benchmarks before relying on them.

## Links

- [ai-moonshots (GitHub)](https://github.com/dl1683/ai-moonshots) — The author's research repo holding the fractal-embeddings code, paper and reproducible benchmarks, part of a broader project on using geometry rather than scale to improve AI. (not read: fetch limit)

## Packages and tools

- [ai-moonshots](https://github.com/dl1683/ai-moonshots) — Research code and benchmarks for fractal (hierarchy-aligned Matryoshka) embeddings · area: ai-llm

## Worth learning next

- Read up on Matryoshka Representation Learning and test truncated embeddings (for example OpenAI's `dimensions` parameter) on your own retrieval set to see how recall drops with size.
- Try a two-stage search in a vector store: short-prefix HNSW for candidate filtering, full-length vectors for re-ranking.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c45b262e901b0b)
