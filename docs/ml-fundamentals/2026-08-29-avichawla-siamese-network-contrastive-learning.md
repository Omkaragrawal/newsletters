---
title: "Implementing a Siamese Network with Contrastive Learning"
source: "Daily Dose of Data Science"
date: 2026-08-29
topic: ml-fundamentals
tags: [contrastive-learning, embeddings, pytorch, self-supervised-learning]
link: "https://blog.dailydoseofds.com/p/implementing-a-siamese-network-with"
gmail_thread: "1a04a381eecc823e"
---

## Summary

A hands-on follow-up to an earlier issue on contrastive learning: it builds a Siamese network in PyTorch on MNIST. A custom `Dataset` produces image pairs labelled 0 when both images show the same digit and 1 when they differ; both images go through one shared network to give two embeddings, and a contrastive loss pulls same-class embeddings together and pushes different-class ones at least a margin apart. At test time the distance between embeddings becomes a similarity score, high for matching digits and low for different ones. The issue ties the idea back to CLIP, which uses the same contrastive principle to put text and images in one embedding space for multimodal RAG. A sponsor section on mid-run task changes for agents is left out.

## Key takeaways

- A Siamese network is one encoder applied twice with shared weights; the model learns a distance, not a class, so it can compare inputs from classes it never saw in training (face verification, signature matching, duplicate detection).
- Contrastive loss uses the pair label y and embedding distance D: for same pairs it minimises D squared, for different pairs it penalises only when D is below the margin, so dissimilar pairs that are already far apart cost nothing; the margin is a hyperparameter, usually set above 1.
- Pair construction matters: sampling roughly half same-class and half different-class pairs keeps the loss from collapsing toward one case.
- The same contrastive objective, scaled up to image-caption pairs, is what lets CLIP embed text and images in a shared space used by multimodal retrieval.

## Links

- [A crash course on building RAG systems, part 5](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-5-with-implementation/) — The open-access RAG course chapter on multimodal retrieval, covering contrastive learning and CLIP with an implementation. (not read: fetch limit)

### Further reading from the issue

- [MCP crash course, part 1](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Start of a nine-part course on the Model Context Protocol. (not read: fetch limit)
- [AI agents crash course, part 1](https://www.dailydoseofds.com/ai-agents-crash-course-part-1-with-implementation/) — Start of a 14-part course on building agentic systems. (not read: fetch limit)
- [RAG crash course, part 1](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Building, evaluating and scaling real-world RAG apps. (not read: fetch limit)
- [Bi-encoders and cross-encoders for sentence-pair scoring](https://www.dailydoseofds.com/bi-encoders-and-cross-encoders-for-sentence-pair-similarity-scoring-part-1/) — Scalable approaches to pairwise context scoring in NLP. (not read: fetch limit)
- [Quantization](https://www.dailydoseofds.com/quantization-optimize-ml-models-to-run-them-on-tiny-hardware/) — Running large models on small devices. (not read: fetch limit)
- [Conformal predictions](https://www.dailydoseofds.com/conformal-predictions-build-confidence-in-your-ml-models-predictions/) — Prediction intervals and sets with statistical guarantees. (not read: fetch limit)
- [Causality crash course, part 1](https://www.dailydoseofds.com/a-crash-course-on-causality-part-1/) — Causal inference for business questions. (not read: fetch limit)
- [How to scale model training](https://www.dailydoseofds.com/how-to-scale-model-training/) — Practical guide to scaling ML training. (not read: fetch limit)
- [Testing ML models in production](https://www.dailydoseofds.com/5-must-know-ways-to-test-ml-models-in-production-implementation-included/) — Five ways to test new models safely in production. (not read: fetch limit)
- [Federated learning](https://www.dailydoseofds.com/federated-learning-a-critical-step-towards-privacy-preserving-machine-learning/) — Privacy-preserving training across devices. (not read: fetch limit)
- [Model compression](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Six techniques, with code, to compress ML models. (not read: fetch limit)

## Packages and tools

- [PyTorch](https://github.com/pytorch/pytorch) — Deep learning framework used for the dataset class, shared encoder and training loop. · area: ai-llm
- [CLIP](https://github.com/openai/CLIP) — OpenAI's contrastive text-image model, the issue's real-world example of contrastive learning. · area: ai-llm

## Worth learning next

- Use a contrastively trained embedding model for duplicate or near-duplicate detection in a backend (for example matching support tickets or transactions).
- Compare contrastive loss with triplet loss and InfoNCE, the loss most modern embedding models train with.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/implementing-a-siamese-network-with
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a04a381eecc823e)
