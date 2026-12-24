---
title: "How Open-Weight Models Changed the AI Landscape"
source: "ByteByteGo"
date: 2026-06-16
topic: ai-engineering
tags: [open-weight-models, mixture-of-experts, attention, kv-cache, distillation, post-training]
link: "https://blog.bytebytego.com/p/how-open-weight-models-changed-the"
gmail_thread: "19ed113053c2800d"
---

## Summary

ByteByteGo explains how published weights plus detailed technical reports let rival labs build on each other: DeepSeek V3's design was scaled by Moonshot into Kimi K2, and Zhipu's GLM-5 adopted DeepSeek's sparse attention. It defines open weight versus open source, explains Mixture-of-Experts (total versus active parameters), and compares where teams diverge: attention strategy (GQA, MLA, sparse attention), how many experts and whether to keep a shared expert, and post-training (RL with verifiable rewards, distillation, synthetic agentic data, plus training infrastructure such as MuonClip and Slime).

## Key takeaways

- For MoE models, compare cost by active parameters, not totals: DeepSeek V3 is 671B total / 37B active, Kimi K2 1T / 32B, Qwen3 235B / 22B, so a 1T and a 235B model can cost about the same per query; total parameters still decide memory (Kimi K2 needs a multi-GPU cluster, Llama 4 Scout's 109B fits one high-memory server).
- KV-cache strategies: GQA shares cached keys/values across head groups (simplest, used by Qwen3 and Llama 4); MLA compresses the cache into a latent and decompresses on use (more memory saved, more compute; DeepSeek, Kimi K2); sparse attention attends only to the most relevant earlier tokens (DeepSeek V3.2, GLM-5) and pays off at very long context.
- MoE experts are routed per token, not per topic; there is no "math expert", and specialisations are mostly not human-interpretable.
- Expert counts range from 16 to 384; more experts lower loss at fixed compute but raise memory. Shared experts are unsettled (DeepSeek V3, Llama 4 and Kimi K2 keep one; Qwen3 dropped it without explanation). Llama 4 alternates dense and MoE layers and routes to one expert plus the shared one.
- Post-training is now where models differ most: RL with verifiable rewards (DeepSeek R1), distillation (Llama 4 co-distilled from the 2T Behemoth teacher), and simulated tool environments for agentic data (Kimi K2).
- Kimi K2's MuonClip optimizer trained 15.5T tokens without a loss spike at trillion scale; Zhipu's Slime is an asynchronous RL framework for higher training throughput. DeepSeek V3 reportedly cost about $5.5M to train on 14.8T tokens.
- "Open weight" means published parameters, usually without training data or full code; licences range from MIT/Apache 2.0 to custom commercial restrictions.

## Links

### References

- [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437) — The MoE design with MLA and auxiliary-loss-free load balancing that others built on. (not read: fetch limit)
- [DeepSeek-V2 (introduces MLA)](https://arxiv.org/abs/2405.04434) — The paper that introduced Multi-Head Latent Attention. (not read: fetch limit)
- [Kimi K2: Open Agentic Intelligence](https://arxiv.org/abs/2507.20534) — Moonshot's trillion-parameter MoE report, including MuonClip and the agentic data pipeline. (not read: fetch limit)
- [Qwen3 Technical Report](https://arxiv.org/abs/2505.09388) — Alibaba's dense and MoE family trained on up to 36T tokens. (not read: fetch limit)
- [The Llama 4 herd (Meta)](https://ai.meta.com/blog/llama-4-multimodal-intelligence/) — Meta's announcement of Scout and Maverick, co-distilled from Behemoth. (not read: fetch limit)
- [GLM-5 model card (Z.ai)](https://huggingface.co/zai-org/GLM-5) — Zhipu's open model adopting DeepSeek sparse attention. (not read: fetch limit)
- [DeepSeek-R1](https://arxiv.org/abs/2501.12948) — RL with verifiable rewards producing reasoning behaviour. (not read: fetch limit)
- [Introducing DeepSeek-V3.2-Exp (sparse attention)](https://api-docs.deepseek.com/news/news250929) — DeepSeek's announcement of DeepSeek Sparse Attention. (not read: fetch limit)

## Packages and tools

- [slime](https://github.com/THUDM/slime) — Zhipu/THUDM's asynchronous RL post-training framework used for GLM models. · area: ai-llm

## Worth learning next

- When choosing a self-hosted model, size GPU memory from total parameters and estimate per-request cost from active parameters plus KV-cache growth at your context length.
- Read the DeepSeek V2 MLA section to understand KV-cache compression before tuning long-context inference.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-open-weight-models-changed-the
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ed113053c2800d)
