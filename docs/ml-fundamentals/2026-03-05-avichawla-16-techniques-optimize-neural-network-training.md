---
title: "16 Techniques to Optimize Neural Network Training"
source: "Daily Dose of Data Science"
date: 2026-03-05
topic: ml-fundamentals
tags: [neural-networks, pytorch, gpu-memory, checkpointing, reinforcement-learning, llm-as-judge]
link: "https://blog.dailydoseofds.com/p/16-techniques-to-optimize-neural"
gmail_thread: "19cba7e9929d2528"
---

## Summary

Avi Chawla lists 16 ways to make neural network training faster or lighter on memory, from basics (AdamW, accelerators, large batches, momentum) to mixed precision, distributed training, activation checkpointing and DataLoader tuning, with notes on the trade-off each carries. The issue opens with RULER from OpenPipe's ART framework, which trains LLM agents with RL by having an LLM judge rank a group of trajectories instead of writing a reward function.

## Key takeaways

- RULER works because relative ranking is easier for a judge than absolute scoring, and GRPO normalises rewards within each group anyway, so only the order matters; any LiteLLM-supported model can judge, with optional rubrics and response caching.
- Bayesian optimisation beats grid and random search on large hyperparameter spaces by using past results to skip poor configs; in the issue's comparison it needed the fewest iterations and least time for the best F1.
- Mixed precision (float16 for matmuls and convolutions, float32 elsewhere) and He or Xavier initialisation usually speed convergence.
- Activation checkpointing stores only some activations and recomputes the rest, cutting memory to about the square root of the original at the cost of extra compute time.
- Move integer data (8-bit pixels) to the GPU before normalising, so you transfer bytes rather than 32-bit floats; create tensors directly on the device (`torch.rand(..., device=...)`) instead of `.cuda()` after creating on the CPU.
- Use DistributedDataParallel rather than DataParallel, FSDP or DeepSpeed for large models, gradient accumulation to emulate bigger batches, and `num_workers` plus `pin_memory` in the DataLoader so the CPU prepares the next batch while the GPU trains.

## Links

- [OpenPipe ART](https://github.com/openpipe/ART) — Open-source Agent Reinforcement Trainer that improves LLM agents from their own experience with GRPO; RULER inside it generates rewards automatically so no hand-written reward function is needed.
- [15 ways to optimize neural network training (with implementation)](https://www.dailydoseofds.com/15-ways-to-optimize-neural-network-training-with-implementation/) — The authors' PyTorch implementations of these techniques; the free part covers DataLoader workers and pinned memory and the start of Bayesian tuning, the rest is for members. (partly read: paywall)

## Packages and tools

- [OpenPipe ART](https://github.com/openpipe/ART) — RL framework for training LLM agents, with RULER LLM-judge rewards. · area: ai-llm
- [LiteLLM](https://github.com/BerriAI/litellm) — Unified client for many LLM providers; RULER uses it to call the judge model. · area: ai-llm
- [PyTorch](https://github.com/pytorch/pytorch) — Deep learning framework the tips are written for (DDP, DataLoader, device placement). · area: ai-llm
- [DeepSpeed](https://github.com/deepspeedai/DeepSpeed) — Library for training very large models across GPUs. · area: ai-llm
- [YaFSDP](https://github.com/yandex/YaFSDP) — Yandex's sharded data-parallel training library, an FSDP alternative. · area: ai-llm

## Worth learning next

- How GRPO normalises rewards within a group, and why that makes LLM-judge ranking a workable reward.
- Profiling a training loop to see whether you are GPU-bound or data-loading-bound before tuning.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/16-techniques-to-optimize-neural
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cba7e9929d2528)
