---
title: "K-means vs. E-means, clearly explained"
source: "Daily Dose of Data Science"
date: 2026-11-21
topic: ml-fundamentals
tags: [clustering, vector-search, agents, agent-memory]
link: "https://blog.dailydoseofds.com/p/k-means-vs-e-means-clearly-explained"
gmail_thread: "1a1fb5c19e93629c"
---

## Summary

Explains Meta FAIR's e-means, which reaches the same clustering quality as Lloyd's k-means up to 45x faster on GPUs by moving centroids after every small batch instead of once per full pass. The issue also covers a Google paper on why self-improving agent harnesses lose their gains when the underlying model changes, and a sponsored note on image-aware agent memory.

## Key takeaways

- Lloyd's k-means assigns every point before moving centroids, so one pass over the data buys one centroid update; e-means updates after each batch (e.g. 100 moves per pass instead of 1).
- e-means keeps centroids as exponential moving averages with a cosine step schedule (big moves early, small late), and revives empty clusters every 5 batches by splitting a crowded one.
- It reaches k-means' 25-epoch loss in about 1.4-2.6 epochs (the newsletter's figure; the paper's abstract reports about 0.7-1.6 epochs and 12-102x GPU speedups), with scaling rules that remove hyperparameter tuning; it ships in Faiss.
- This matters wherever k-means hides inside bigger systems: IVF index building for vector search, embedding quantization, data curation.
- Self-improving harnesses: when an optimizer agent evolves prompts and checks on one model, the edits transfer poorly to another model unless the reasons behind each edit are kept; a "self-improvement memory" log of problem, fix, prediction and result roughly tripled improvement after a model switch.
- Store images in agent memory by embedding a short description and loading raw bytes only when a step needs them, to avoid paying image tokens every turn.

## Links

- [e-means: outperforming k-means (in one-tenth the epochs)](https://arxiv.org/abs/2611.09501) — Paper introducing e-means, a mini-batch k-means with an exponential-moving-average update and scaling rules that set decay rate and batch size without a sweep; the abstract reports beating Lloyd's 25-epoch loss after about 0.7 to 1.6 epochs, or 12-102x GPU wall-clock speedups, numbers that differ from the newsletter's.
- [Self-Improvement Memory Enables Continual Recursive Self-Improvement](https://arxiv.org/abs/2611.18856) — Paper proposing SIM, a log of the harness optimizer's edits with rationale, predicted and observed outcomes and evaluation context, so optimization can continue after the benchmark or model changes; it beat harness-only continuation in four domains, by 2.36 points on average in coding over ten runs.

## Packages and tools

- [Faiss](https://github.com/facebookresearch/faiss) — Meta's vector search and clustering library; e-means ships in it (faiss.contrib.e_means, CPU runs need only faiss-cpu and NumPy) · area: ai-llm
- [NumPy](https://numpy.org) — Array library used for the e-means CPU example · area: utilities
- [PyTorch](https://pytorch.org) — Deep learning framework that runs e-means on GPUs · area: ai-llm
- [Triton](https://github.com/triton-lang/triton) — GPU kernel language, one of the e-means assignment backends · area: ai-llm
- [CUTLASS (CuTe)](https://github.com/NVIDIA/cutlass) — NVIDIA CUDA templates whose CuTe layer provides the other e-means GPU backend · area: ai-llm
- [Oracle AI Database](https://www.oracle.com/database/) — Database that backs Oracle AI Agent Memory, which stores image bytes next to an embedded description so agents fetch pixels only when needed (sponsored) · area: databases-orms

## Worth learning next

- How IVF and product quantization indexes use k-means in vector databases (pgvector, Faiss).
- Keeping a decision log for prompt and harness changes in LLM features.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/k-means-vs-e-means-clearly-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1fb5c19e93629c)
