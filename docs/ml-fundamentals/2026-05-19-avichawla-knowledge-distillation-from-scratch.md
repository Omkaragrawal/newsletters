---
title: "Implement Knowledge Distillation from Scratch"
source: "Daily Dose of Data Science"
date: 2026-05-19
topic: ml-fundamentals
tags: [distillation, model-compression, kl-divergence, inference-latency]
link: "https://blog.dailydoseofds.com/p/implement-knowledge-distillation"
gmail_thread: "19e3d1bb6ff4db59"
---

## Summary

A short hands-on post on knowledge distillation as a way to shrink a model before deployment, when latency, memory and scalability matter as much as accuracy. A CNN teacher trained on MNIST is distilled into a plain feed-forward student by training the student to match the teacher's output probability distribution, using KL divergence as the loss. The student loses 1 to 2 points of accuracy but runs about 35% faster.

## Key takeaways

- Distillation trades a little accuracy for speed and size: here a non-convolutional student was 35% faster at inference for a 1-2% accuracy drop; DistilBERT is about 40% smaller than BERT while keeping about 97% of its capability.
- Response-based distillation trains the student on the teacher's soft probabilities, with KL(P_teacher || Q_student) as the loss, so the student learns how the teacher spreads probability across classes, not just the top label.
- The catch: you still have to train the large teacher first, which may be impossible on a tight compute budget.
- Model choice for production should weigh inference latency, memory footprint and ease of scaling, not only accuracy.

## Links

- [Model Compression: A Critical Step Towards Efficient Machine Learning](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Longer guide covering four compression techniques (knowledge distillation, pruning, low-rank factorisation and quantisation), with a PyTorch implementation of response-based distillation from a CNN teacher to a feed-forward student on MNIST.
- [Formulating and Implementing t-SNE From Scratch](https://www.dailydoseofds.com/formulating-and-implementing-the-t-sne-algorithm-from-scratch) — Linked as another place KL divergence is used as a training objective, here to preserve neighbourhoods when projecting data to 2D. (not read: fetch limit)

## Packages and tools

- [PyTorch](https://github.com/pytorch/pytorch) — Deep learning framework used for the teacher, student and KL-divergence loss. · area: ai-llm

## Worth learning next

- Pruning and quantisation (INT8/INT4) as the other compression levers, and how they combine with distillation.
- Distilling LLMs: logit distillation vs training on a larger model's generated outputs.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/implement-knowledge-distillation
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e3d1bb6ff4db59)
