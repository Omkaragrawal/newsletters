---
title: "K-means vs. E-means, clearly explained"
source: "Daily Dose of Data Science"
date: 2026-11-21
topic: ml-fundamentals
tags: [clustering, vector-search, agents, agent-memory]
link: "https://blog.dailydoseofds.com/p/k-means-vs-e-means-clearly-explained"
---

## Summary

Explains Meta FAIR's e-means, which reaches the same clustering quality as Lloyd's k-means up to 45x faster on GPUs by moving centroids after every small batch instead of once per full pass. The issue also covers a Google paper on why self-improving agent harnesses lose their gains when the underlying model changes, and a sponsored note on image-aware agent memory.

## Key takeaways

- Lloyd's k-means assigns every point before moving centroids, so one pass over the data buys one centroid update; e-means updates after each batch (e.g. 100 moves per pass instead of 1).
- e-means keeps centroids as exponential moving averages with a cosine step schedule (big moves early, small late), and revives empty clusters every 5 batches by splitting a crowded one.
- It reaches k-means' 25-epoch loss in about 1.4-2.6 epochs, with scaling rules that remove hyperparameter tuning; it ships in Faiss.
- This matters wherever k-means hides inside bigger systems: IVF index building for vector search, embedding quantization, data curation.
- Self-improving harnesses: when an optimizer agent evolves prompts and checks on one model, the edits transfer poorly to another model unless the reasons behind each edit are kept; a "self-improvement memory" log of problem, fix, prediction and result roughly tripled improvement after a model switch.
- Store images in agent memory by embedding a short description and loading raw bytes only when a step needs them, to avoid paying image tokens every turn.

## Worth learning next

- How IVF and product quantization indexes use k-means in vector databases (pgvector, Faiss).
- Keeping a decision log for prompt and harness changes in LLM features.
