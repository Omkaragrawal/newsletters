---
title: "SNE vs. tSNE Algorithm"
source: "Daily Dose of Data Science"
date: 2026-01-14
topic: ml-fundamentals
tags: [tsne, dimensionality-reduction, clustering, embeddings]
link: "https://blog.dailydoseofds.com/p/sne-vs-tsne-algorithm"
gmail_thread: "19bb9845d3ff97db"
---

## Summary

The issue explains how Stochastic Neighbor Embedding (SNE) projects high-dimensional data into 2D and why its successor t-SNE separates clusters so much better. SNE turns distances around each point into a Gaussian neighbour distribution in both the original space and a random 2D layout, then moves the 2D points with gradient descent to minimise the KL divergence between the two. Because a Gaussian's tails fall off fast, moderately distant points get squashed together in 2D (the "crowding problem"); t-SNE swaps the low-dimensional Gaussian for a heavy-tailed Student t-distribution so those points can spread out. It opens with a short plug for OpenPipe's ART agent-training framework.

## Key takeaways

- t-SNE's one key change from SNE is a heavy-tailed Student t-distribution in the low-dimensional space, which lets moderately distant points sit far apart in 2D and fixes SNE's crowding problem.
- SNE/t-SNE minimise the KL divergence between the high-dimensional neighbour distribution P and the low-dimensional one Q; the loss is zero only when P equals Q.
- The goal is to preserve local neighbourhood structure, not global distances, so distances between far-apart clusters in a t-SNE plot carry little meaning.
- The t-distribution is also cheaper to evaluate than a Gaussian because it avoids exponentials.
- Perplexity (the effective neighbourhood size) is the hyperparameter that matters most when using t-SNE.

## Links

- [ART (Agent Reinforcement Trainer)](https://github.com/OpenPipe/ART) — OpenPipe's Apache-2.0 framework for training multi-step LLM agents with GRPO; a client runs your agent while a server handles inference and training, and it supports Qwen, GPT-OSS and Llama.
- [Formulating and Implementing the t-SNE Algorithm From Scratch](https://www.dailydoseofds.com/formulating-and-implementing-the-t-sne-algorithm-from-scratch/) — The full lesson: PCA's limits, the SNE background (neighbour probabilities, KL loss, gradients), then perplexity and a NumPy implementation; only the opening is free (not read: paywall).
- [Formulating the PCA Algorithm From Scratch](https://www.dailydoseofds.com/formulating-the-principal-component-analysis-algorithm-from-scratch/) — Builds PCA as an optimisation problem from projections, mean and variance; the later Lagrange-multiplier solution is paywalled (not read: paywall).

## Packages and tools

- [ART](https://github.com/OpenPipe/ART) — Open-source GRPO trainer for multi-step LLM agents, local or serverless · area: ai-llm

## Worth learning next

- t-SNE vs UMAP for visualising embeddings (for example checking RAG chunk clusters before choosing a chunking strategy).
- KL divergence and why its asymmetry makes t-SNE keep local structure over global structure.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/sne-vs-tsne-algorithm
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bb9845d3ff97db)
