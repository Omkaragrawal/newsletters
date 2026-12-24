---
title: "RLHF vs. DPO vs. GRPO in RL"
source: "Daily Dose of Data Science"
date: 2026-07-18
topic: ml-fundamentals
tags: [reinforcement-learning, rlhf, dpo, grpo, paged-attention, kv-cache]
link: "https://blog.dailydoseofds.com/p/rlhf-vs-dpo-vs-grpo-in-rl"
gmail_thread: "19f72210d59ba292"
---

## Summary

Three parts. A short news item on Moonshot AI's Kimi K3, an open-weights model said to beat Claude Opus 4.8 on four of five major benchmarks at about a third of Fable 5's API price, with 2.8 trillion parameters due for release on July 27. The main piece compares three ways to align a model (RLHF, DPO, GRPO) by how much machinery each needs. The last section explains Paged Attention, the KV-cache memory scheme behind vLLM.

## Key takeaways

- RLHF with PPO keeps four models live per step (policy, frozen reference, reward model, critic), plus a separately trained reward model: expensive and hard to stabilise at scale.
- DPO drops the reward model and critic: it learns from winner/loser pairs using the log-probability ratio between policy and reference as an implicit reward; cheap, but brittle if the preference data misses failure modes, since there is no online exploration.
- GRPO keeps the RL loop but replaces the critic with group statistics: sample several outputs per prompt, score with a verifier, and use the group mean and standard deviation as the baseline.
- Pre-allocated contiguous KV caches waste memory: reserving 2,048 tokens for 200-token answers is 10x over-reservation, and systems used only 20-38% of KV memory effectively.
- Paged Attention splits the KV cache into fixed blocks (about 16 tokens) mapped through a per-request block table, and lets requests with the same system prompt share physical blocks, giving 2-4x throughput at the same latency.
- Open weights remove the "rented intelligence" risk: a provider can reprice, deprecate or (as with a reported 18-day Fable 5 shutdown) switch off an API model.

## Links

- [Kimi K3 launch coverage (VentureBeat)](https://venturebeat.com/2026/07/16/chinas-moonshot-ai-releases-kimi-k3-the-largest-open-source-model-ever-rivaling-top-u-s-systems) — Report on Moonshot's Kimi K3 as the largest open model, with benchmark comparisons to US frontier models; found by search because the email links Moonshot's release through a redirect. (not read: fetch limit)
- [Efficient Memory Management for LLM Serving with PagedAttention](https://arxiv.org/abs/2309.06180) — The original Paged Attention / vLLM paper the issue cites for the 20-38% utilisation and 2-4x throughput figures. (not read: fetch limit)

### RL series

- [RL course part 1](https://www.dailydoseofds.com/rl-course-part-1/) — Foundations of reinforcement learning. (not read: fetch limit)
- [RL course part 2](https://www.dailydoseofds.com/rl-course-part-2/) — MDPs and value functions. (not read: fetch limit)
- [RL course part 3](https://www.dailydoseofds.com/rl-course-part-3/) — Bellman equations and dynamic programming. (not read: fetch limit)
- [RL course part 4](https://www.dailydoseofds.com/rl-course-part-4/) — Model-free learning. (not read: fetch limit)
- [RL course part 5](https://www.dailydoseofds.com/rl-course-part-5/) — Function approximation. (not read: fetch limit)
- [RL course part 6](https://www.dailydoseofds.com/rl-course-part-6/) — Deep RL and DQN. (not read: fetch limit)
- [RL course part 7](https://www.dailydoseofds.com/rl-course-part-7/) — Policy gradients and actor-critic. (not read: fetch limit)
- [RL course part 8](https://www.dailydoseofds.com/rl-course-part-8/) — Proximal Policy Optimization. (not read: fetch limit)
- [RL course part 9](https://www.dailydoseofds.com/rl-course-part-9/) — RLHF. (not read: fetch limit)
- [RL course part 10](https://www.dailydoseofds.com/rl-course-part-10/) — Verifiable rewards and GRPO. (not read: fetch limit)
- [RL course part 11](https://www.dailydoseofds.com/rl-course-part-11) — The reward signal problem for agents. (not read: fetch limit)
- [RL course part 12](https://www.dailydoseofds.com/rl-course-part-12) — Environments, trajectories and the training loop. (not read: fetch limit)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Inference engine built around Paged Attention. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA inference library that adopted similar KV-cache paging. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving framework with paged KV cache and prefix sharing. · area: ai-llm

## Worth learning next

- How prefix sharing in vLLM interacts with long shared system prompts in your own LLM features (cost and latency per request).
- When verifiable rewards make GRPO practical versus collecting DPO preference pairs.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/rlhf-vs-dpo-vs-grpo-in-rl
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f72210d59ba292)
