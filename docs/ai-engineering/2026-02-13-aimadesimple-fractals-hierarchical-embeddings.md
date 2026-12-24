---
title: "How Fractals Can Improve How AI Models Internally Represent Information"
source: "Artificial Intelligence Made Simple"
date: 2026-02-13
topic: ai-engineering
tags: [embeddings, vector-search, hnsw, retrieval, research-papers]
link: "https://www.artificialintelligencemadesimple.com/p/how-fractals-can-improve-how-ai-models"
gmail_thread: "19c55ff94e358224"
---

## Summary

The author argues that Matryoshka-style (MRL) embeddings, where you truncate a 256-d vector to 64-d to save cost, only give a blurrier version of the same meaning because every prefix is trained on the fine label. Using information theory (total information = coarse bits + refinement bits, the successive-refinement result), he proposes "fractal" embeddings (called V5): train the short prefix on coarse labels (domain) and the full vector on fine labels (intent), with the same architecture and inference cost. Experiments on eight datasets with a small trainable head on a frozen 33M-parameter encoder (about 16 GPU-hours on a laptop GPU) test four predictions, including a sign flip when supervision is inverted and no effect when the model is merely hierarchy-aware. The practical payoff is a usable coarse-to-fine retrieval pipeline from one model. These are the author's own, not peer-reviewed, results; code and data are in a public repo.

## Key takeaways

- With standard MRL truncation, reading the first 64 of 256 dimensions gives roughly a quarter of the signal for every level, so the prefix is a poor coarse filter; aligning prefixes to hierarchy levels makes the 64-d prefix carry nearly all of the coarse signal.
- The fix is only a training-signal change: supervise short prefixes on coarse labels, longer prefixes on blends and the full vector on fine labels; architecture, size and FLOPs are unchanged, so FAISS or HNSW serving stays the same.
- Alignment, not awareness, is the mechanism: training every prefix on both coarse and fine labels equally produced near-zero effect (about 2% of V5), while inverting the alignment flipped the sign.
- Reported numbers on CLINC: 64-d HNSW queries about 3.7x faster than 256-d (39 µs vs 145 µs on 100K vectors); 64-d coarse-stage recall 96-98% vs 89-91% for MRL, i.e. about 2% vs 9% of relevant documents lost in a two-stage retrieve-then-rerank pipeline.
- Adaptive routing (64-d for coarse queries, 256-d for fine) is claimed to beat a plain 256-d model once at least 35% of queries are coarse; the gain should grow with taxonomy depth (product catalogues, ICD-10 codes).
- Capacity must match the coarse level: steerability peaked at about 12-16 coarse groups for a 64-d prefix and fell off with fewer or more groups.

## Links

- [ai-moonshots (GitHub)](https://github.com/dl1683/ai-moonshots) — The author's repo with code, intermediate data and analysis to reproduce the fractal-embedding experiments. (not read: fetch limit)
- Earlier AI Made Simple article on superposition — Background piece on how models pack many features into the same dimensions and why that hurts interpretability. (not read: link not resolved)

## Packages and tools

- [FAISS](https://github.com/facebookresearch/faiss) — Meta's library for vector similarity search; named as serving infrastructure that needs no change. · area: databases-orms
- [Pinecone](https://www.pinecone.io) — Managed vector database, likewise named as unaffected by the change. · area: databases-orms

## Worth learning next

- Matryoshka Representation Learning and how vector stores (pgvector, OpenSearch) use truncated embeddings for cheaper first-stage search.
- Two-stage retrieval: candidate generation with a cheap index, then re-ranking, and how first-stage recall caps final quality.
- HNSW parameters (M, efSearch) and how vector dimension affects latency and memory.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/how-fractals-can-improve-how-ai-models
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c55ff94e358224)
