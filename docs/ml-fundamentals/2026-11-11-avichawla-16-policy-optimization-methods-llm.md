---
title: "16 Policy Optimization Methods for LLM Training"
source: "Daily Dose of Data Science"
date: 2026-11-11
topic: ml-fundamentals
tags: [reinforcement-learning, rlhf, grpo, kv-cache, llm-training]
link: "https://blog.dailydoseofds.com/p/16-policy-optimization-methods-for"
gmail_thread: "1a1c7f1820e322cd"
---

## Summary

Maps 16 RL methods used to post-train LLMs (PPO, VAPO, VinePPO, REINFORCE, RLOO, ReMax, REINFORCE++, OPO, GRPO, Dr. GRPO, DAPO, LitePPO, GSPO, GMPO, CISPO, SAPO) into four families based on two dials: what baseline the reward is compared against, and how drifting importance ratios are clipped. A second section explains how hybrid LLMs (mostly linear-attention/state-space layers plus a few attention layers) shrink the KV cache.

## Key takeaways

- All methods share one loop: sample responses, score with a reward model or verifier, compute an advantage, update the policy weighted by the new/old probability ratio.
- Value-based (PPO, VAPO, VinePPO) train or replace a critic; critics are expensive and often inaccurate on reasoning tasks. VinePPO uses Monte Carlo rollouts from intermediate steps instead.
- REINFORCE-style methods drop the critic: RLOO uses the mean of the other samples as baseline, ReMax uses the greedy response's reward (cutting ~46% GPU memory on 7B).
- Group-relative (GRPO and fixes): Dr. GRPO removes length/std normalization biases; DAPO adds asymmetric clipping (0.2/0.28), dynamic sampling, token-level loss and overlong shaping.
- Ratio redesigns (GSPO, GMPO, CISPO, SAPO) stabilise training, especially for Mixture-of-Experts models, by working at sequence level, using geometric means or soft gates.
- Hybrid models only cache KV for attention layers: Qwen3.5-35B-A3B (10 of 40 layers attention) needs ~5 GiB instead of ~20 GiB at 262K tokens. Pure linear stacks lose exact recall, so labs keep roughly 1 attention layer per 3 to 9 linear layers.

## Links

- [16 Policy Optimization Methods for LLM Training](https://blog.dailydoseofds.com/p/16-policy-optimization-methods-for) — The issue itself; apart from a sponsor slot it links only to the newsletter's own RL course and KV cache article, so there are no separate references. It groups 16 RL post-training methods by baseline and ratio-clipping choices and explains how hybrid attention/linear models shrink the KV cache.

## Packages and tools

- [Speechmatics](https://www.speechmatics.com) — Speech-to-text API whose Linden model is pitched for voice agents (sponsored opener) · area: ai-llm
- [LiveKit](https://livekit.io) — Realtime audio and video platform with an agents framework, listed as a Speechmatics integration · area: ai-llm
- [Pipecat](https://github.com/pipecat-ai/pipecat) — Open-source Python framework for voice and multimodal conversational agents, listed as an integration · area: ai-llm
- [Jambonz](https://www.jambonz.org) — Open-source voice and telephony platform for building voice apps, listed as an integration · area: http-networking
- [verl](https://github.com/volcengine/verl) — Open-source RL training library for LLMs, named as the place where the OPO method was merged · area: ai-llm

## Worth learning next

- KV cache sizing and its effect on self-hosted LLM inference cost and concurrency.
- RLHF vs DPO vs GRPO at a conceptual level, for evaluating fine-tuning vendors.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/16-policy-optimization-methods-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c7f1820e322cd)
