---
title: "Kimi K3: How an Open Weights Model Made Claude Fable Level Intelligence Cheap"
source: "Artificial Intelligence Made Simple"
date: 2026-08-29
topic: ml-fundamentals
tags: [model-architecture, attention, mixture-of-experts, long-context, open-weights, post-training]
link: "https://www.artificialintelligencemadesimple.com/p/kimi-k3-how-an-open-weights-model"
gmail_thread: "1a049ba8f8d18e9b"
---

## Summary

Devansh breaks down the architecture of Moonshot's open-weights Kimi K3 (2.8T total parameters, 104B active, 1M-token context, 60 on the Artificial Analysis Intelligence Index) and argues its real story is how it attacks four places where transformers lose signal or get expensive. Across tokens, Kimi Delta Attention (a linear-attention recurrent state) replaces most of the growing KV cache, with one global attention layer every three KDA layers and no RoPE. Across depth, Attention Residuals let later layers attend to earlier block outputs. Across experts, Stable LatentMoE routes compressed latents to 16 of 896 experts. Across long tasks, RL post-training in live tool environments makes it persistent but costly per task.

## Key takeaways

- Hybrid attention: K3's 93 layers run three Kimi Delta Attention layers (fixed-size recurrent state, delta-rule updates that correct existing associations, per-channel forget rates) per one global Multi-Head Latent Attention layer; the earlier 48B Kimi Linear version beat full MLA with up to 75% less KV cache and up to 6x decoding throughput at 1M context.
- Dropping RoPE from the global layers works because the recurrent KDA layers already encode order; context was extended from 8K to 64K to 1M tokens without retuning frequency bases or interpolation (as YaRN-style fixes need).
- Attention Residuals replace the plain residual sum with softmax attention over earlier outputs, grouped into 12-layer blocks to stay affordable; in Moonshot's 48B run Block AttnRes matched a baseline trained with 1.25x more compute and kept hidden-state norms and gradients more even across depth.
- MoE at 896 experts (3.5x DeepSeek-V3) is mainly a communication problem: projecting tokens from 7,168 to 3,584 dimensions before routing halves all-to-all traffic, two shared experts handle the full representation, and Quantile Balancing, pre-reconstruction normalisation and a bounded SiTU-GLU activation prevent routing collapse and activation spikes.
- Long-horizon RL in terminals, codebases, browsers and simulated tools makes the model act, check and fix until a verifier passes, but it also makes it over-proactive with ambiguous intent and sensitive to dropped reasoning history; on AA-Briefcase it averaged 83 turns, 120K output tokens, 56 minutes and $10.57 per task.
- The author's forecast: interconnect bandwidth will matter more than peak FLOPS, serving runtimes will need hybrid memory managers for recurrent state plus paged KV blocks, and verified execution trajectories will be the valuable post-training data.

## Links

The email carries Substack tracking redirects; clean URLs were found by search where possible. The fetch budget was used up, so summaries come from the issue text. Subscription, social and contact links are left out.

- [Kimi K3 repository (tech blog and full report)](https://github.com/MoonshotAI/Kimi-K3) — Moonshot's release page for K3, linking the tech blog and report, which also state its limits (over-proactive behaviour, sensitivity to missing thinking history). (not read: fetch limit)
- [Attention Residuals (arXiv 2603.15031)](https://arxiv.org/abs/2603.15031) — Paper replacing fixed residual accumulation with learned softmax attention over earlier layer outputs, tested at 48B/3B-active on 1.4T tokens. (not read: fetch limit)
- [Kimi Linear: An Expressive, Efficient Attention Architecture](https://arxiv.org/abs/2510.26692) — The earlier KDA plus MLA hybrid that K3 scales up, with the quoted KV cache and throughput results. (not read: fetch limit)
- MuonClip convergence comparison — A visual of why Moonshot's MuonClip optimiser converges faster. (not read: link not resolved)
- How much a token actually costs — The author's earlier piece on KV cache memory and bandwidth costs at long context. (not read: link not resolved)
- How long-context inference is rewriting the future of transformers — The author's earlier piece on linear attention's lossy compression trade-off. (not read: link not resolved)
- How attention is evolving — The author's overview of attention variants. (not read: link not resolved)
- How bad is architectural complexity — Study finding that architectural complexity can mean 50% lower productivity, three times the defect density and far higher staff turnover. (not read: link not resolved)

## Packages and tools

- [Kimi K3](https://github.com/MoonshotAI/Kimi-K3) — Moonshot's open-weights 2.8T-parameter MoE model with 1M context. · area: ai-llm

## Worth learning next

- Linear attention and state-space style recurrences versus full attention: what is lost in compression and why hybrids interleave a global layer.
- How MoE expert parallelism and all-to-all communication drive serving cost, useful when choosing a self-hosted open model.
- Why RoPE fails beyond training length and what YaRN-style scaling does.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/kimi-k3-how-an-open-weights-model
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a049ba8f8d18e9b)
