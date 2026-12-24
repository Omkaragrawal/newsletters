---
title: "The Sequence Chat #814: Z.ai's Zixuan Li Talks About GLM"
source: "TheSequence"
date: 2026-02-26
topic: ml-fundamentals
tags: [open-weight-models, mixture-of-experts, model-architecture, ai-industry, interview]
link: "https://thesequence.substack.com/p/the-sequence-chat-814-zais-zixuan"
gmail_thread: "19c99c867a837996"
---

## Summary

An interview with Zixuan Li, head of Z.ai's global ecosystem, about the GLM model family from Zhipu AI. He explains GLM's original bet on "autoregressive blank infilling" to unify BERT-style understanding and GPT-style generation, why Z.ai treats Mixture-of-Experts as a better path to reasoning rather than only an efficiency trick, and why it keeps releasing open weights. He also covers the bottlenecks for device-control agents, the role of vision data, what is new in GLM-5, and a contrarian prediction on AI pricing.

## Key takeaways

- GLM-5 grows from 355B parameters (GLM-4.5) to 744B total with about 40B active per token via MoE, and adds DeepSeek Sparse Attention to keep long context affordable in memory and compute.
- Post-training uses "slime", an asynchronous RL infrastructure that decouples rollout (data generation) from gradient updates to remove throughput bottlenecks in large-scale RL.
- For device/UI agents, error recovery and graceful degradation matter more than raw latency: users accept a slower agent that reliably finishes, not a fast one that fails unpredictably.
- Agents also need speed comparable to a human (a 2-second delay per action compounds) and context that persists across sessions.
- Open weights are framed as "expand the cake before taking a bite": accessibility, ecosystem fine-tunes (e.g. Intellect-3), shaping standards; demand for GLM reportedly exceeds available compute, so open release doesn't cannibalise the managed API.
- Prediction: token-based pricing may give way to pricing by value delivered (tasks completed), as agents become outcome-oriented.

## Links

- [Z.ai](https://z.ai) — Zhipu AI's global platform for GLM chat and API services (not read: failed).

## Packages and tools

- [GLM-5](https://z.ai) — Z.ai's 744B-total / 40B-active MoE open-weight model aimed at long-horizon agentic tasks. · area: ai-llm
- [slime](https://github.com/THUDM/slime) — Asynchronous reinforcement-learning post-training framework used to train GLM models. · area: ai-llm
- [AutoGLM](https://z.ai) — Z.ai's agent that operates phone UIs on a user's behalf. · area: ai-llm

## Worth learning next

- How Mixture-of-Experts routing works and what "active parameters" means for serving cost and GPU memory.
- Sparse attention approaches (DeepSeek Sparse Attention) and how they cut long-context cost.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-chat-814-zais-zixuan
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c99c867a837996)
