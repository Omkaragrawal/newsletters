---
title: "Serverless vs. On-prem vs. Edge Deployment"
source: "Daily Dose of Data Science"
date: 2026-07-29
topic: ai-engineering
tags: [inference-serving, gpu, agent-evals, agent-observability, ai-hardware, cold-start]
link: "https://blog.dailydoseofds.com/p/serverless-vs-on-prem-vs-edge-deployment"
gmail_thread: "19faa9bff5a12f1a"
---

## Summary

Three short pieces. An interview-style question asks how to pick the 100 most useful of 80,000 production agent trajectories without using an LLM; the answer is DigitalOcean's "signals" approach, which scores trajectories with cheap deterministic rules. The main piece compares serverless, on-prem and edge model deployment and argues on-prem only pays off when several models share one GPU, which common serving engines don't do well. The last explains how CPUs, GPUs, TPUs, NPUs and Groq's LPUs trade flexibility for efficiency.

## Key takeaways

- Rank agent trajectories for review with deterministic signals: user rephrasing or correcting (misalignment), agent repeating itself (stagnation), abandonment, explicit satisfaction, tool calls that don't advance the task, and repeated or drifting identical calls (loops); environment signals (rate limits, context overflow) help debugging but not training.
- On tau-bench, signal-based sampling found informative trajectories 82% of the time vs 74% for a length heuristic and 54% for random, and still found useful issues in 66.7% of successful runs (vs 41.3% random), with no LLM cost.
- Serverless inference scales to zero but cold starts reloading gigabytes of weights can take up to about 90 seconds, so latency-sensitive steps (for example a reranker) force warm instances and you pay for idle GPUs again.
- On-prem gives no cold start, flat cost and data that stays inside your network, but vLLM pre-allocates about 90% of GPU memory and TEI serves one model per process, so four small models often end up on four GPUs; a multi-model server with on-demand loading and LRU eviction (Superlinked SIE) fixes the utilisation.
- Edge runs a shrunken model on the device's NPU or CPU: offline and private, but only for one narrow task.
- Hardware spectrum: CPUs (few strong cores, branching logic), GPUs (thousands of SIMD cores), TPUs (systolic MAC arrays, compiler-scheduled), NPUs (MAC arrays plus SRAM at single-digit watts), LPUs (all weights in on-chip SRAM, deterministic scheduling, so hundreds of chips per large model).

## Links

- [Signals: trajectory sampling and triage for agentic interactions (arXiv)](https://arxiv.org/abs/2604.00356) — DigitalOcean's paper on rule-based behavioural signals for picking which agent trajectories to review. (not read: fetch limit)
- [Superlinked Inference Engine (SIE)](https://github.com/superlinked/sie) — Open-source single server for embeddings, reranking, extraction and generation that loads models on demand and evicts the least recently used one when memory is short. (not read: fetch limit)
- [Implementing massively parallelised CUDA programs from scratch](https://www.dailydoseofds.com/implementing-massively-parallelized-cuda-programs-from-scratch-using-cuda-programming/) — Earlier Daily Dose deep dive on CUDA threads, blocks and grids. (not read: fetch limit)
- The issue also links to a Daily Dose write-up on getting started with SIE and a CPU vs GPU vs TPU vs NPU vs LPU post. (not read: failed; no clean links in the email)

## Packages and tools

- [Plano](https://github.com/katanemo/plano) — Open-source AI-native proxy for routing, orchestration, guardrails and observability, with signal-based trajectory sampling built in. · area: ai-llm
- [SIE](https://github.com/superlinked/sie) — Multi-model inference server that shares one GPU across embedding, reranking and generation models. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine; pre-allocates most GPU memory at start-up. · area: ai-llm
- [Text Embeddings Inference](https://github.com/huggingface/text-embeddings-inference) — Hugging Face's embedding server, one model per process. · area: ai-llm

## Worth learning next

- Cheap, deterministic production monitoring for agents (loop detection, user-correction detection) before LLM-as-judge.
- GPU memory planning for self-hosted models: sharing a card between several small models.
- Cold-start mitigation for serverless inference (warm pools, smaller models, snapshotting).

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/serverless-vs-on-prem-vs-edge-deployment
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19faa9bff5a12f1a)
