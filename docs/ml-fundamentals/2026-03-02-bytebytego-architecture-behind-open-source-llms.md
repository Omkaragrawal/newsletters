---
title: "The Architecture Behind Open-Source LLMs"
source: "ByteByteGo"
date: 2026-03-02
topic: ml-fundamentals
tags: [mixture-of-experts, open-weight-models, attention, kv-cache, post-training]
link: "https://blog.bytebytego.com/p/the-architecture-behind-open-source"
gmail_thread: "19caf66c8d57242b"
---

## Summary

A comparison of six open-weight frontier models (DeepSeek V3, Kimi K2, Qwen3, Llama 4, GLM-5, Mistral Large 3) through the engineering bets that define them. All of them share a Mixture-of-Experts transformer skeleton, so the differences lie in how they handle attention and the KV cache, how far they push sparsity, and above all how they are post-trained. It also clarifies what "open source" really means for these models (open weights, not open data) and how their licences differ, and shows how teams openly build on each other's ideas: Kimi K2 started from DeepSeek's architecture and GLM-5 adopted DeepSeek's sparse attention.

## Key takeaways

- Compare MoE models by active parameters, not total: DeepSeek V3 stores 671B but computes 37B per token, Kimi K2 activates 32B of about 1T and Qwen3 22B, so a trillion-parameter model can cost about the same per query as a 235B one; total parameters still decide memory and hardware (Kimi K2 needs a multi-GPU cluster, Llama 4 Scout's 109B fits one high-memory server).
- Three KV-cache strategies: Grouped-Query Attention (simple, the default, used by Qwen3 and Llama 4), Multi-Head Latent Attention (compresses keys and values into a latent space, saves more memory at extra compute, used by DeepSeek V3 and Kimi K2) and sparse attention (attends only to selected tokens, cuts long-context compute; DeepSeek V3.2's DSA, adopted by GLM-5). Pick by whether memory, compute or context length is your bottleneck.
- Sparsity choices vary from 16 to 384 experts; DeepSeek V3, Llama 4 and Kimi K2 keep a shared expert for every token while Qwen3 dropped it, and Llama 4 alternates dense and MoE layers and routes each token to just one larger expert plus the shared one.
- Post-training is now the main differentiator: RL with verifiable rewards (does the code compile, is the maths right), distillation from a big teacher (Llama 4 co-distilled from the 2T-parameter Behemoth), synthetic agentic data from tool-rich simulated environments (Kimi K2), and new RL infrastructure (GLM-5's asynchronous "Slime").
- Training stability is a reusable contribution: Kimi K2's MuonClip optimizer stopped exploding attention logits across 15.5T tokens with no loss spike, and DeepSeek V3 reported no irrecoverable spikes.
- "Open source" models are open weight: you can download, fine-tune and deploy them but not audit the data or reproduce training. DeepSeek V3 and GLM-5 are MIT, Qwen3 and Mistral Large 3 Apache 2.0, Kimi K2 modified MIT, and Llama 4's community licence restricts companies above 700M monthly users and training competing models.

## Links

- [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437) — The report behind the MLA attention, auxiliary-loss-free expert routing and FP8 training that enabled the claimed $5.576M training run. (not read: fetch limit)
- [Qwen3 Technical Report](https://arxiv.org/abs/2505.09388) — Describes the Qwen3 family, its MoE design without a shared expert, training on up to 36T tokens and distillation into smaller models. (not read: fetch limit)
- [Kimi K2: Open Agentic Intelligence](https://arxiv.org/abs/2507.20534) — Moonshot AI's report on scaling DeepSeek's architecture to about 1T parameters, the MuonClip optimizer and its synthetic tool-use data pipeline. (not read: fetch limit)
- [The Llama 4 herd](https://ai.meta.com/blog/llama-4-multimodal-intelligence/) — Meta's announcement of Llama 4 Scout and Maverick, their alternating dense and MoE layers and co-distillation from Behemoth. (not read: fetch limit)

## Worth learning next

- How MoE routing and expert parallelism affect serving cost and GPU memory when you self-host an open-weight model.
- KV-cache sizing for long-context workloads, and when GQA, MLA or sparse attention matters for your inference bill.
- Licence checks (MIT, Apache 2.0, Llama community licence) before shipping an open-weight model in a product.

## Source

- Issue on the web: https://blog.bytebytego.com/p/the-architecture-behind-open-source
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19caf66c8d57242b)
