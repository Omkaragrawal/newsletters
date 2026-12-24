---
title: "The New American AI Model Designed to be Customized"
source: "ByteByteGo"
date: 2026-08-18
topic: ml-fundamentals
tags: [mixture-of-experts, long-context, positional-encoding, open-weights, multimodal, attention]
link: "https://blog.bytebytego.com/p/the-new-american-ai-model-designed"
gmail_thread: "1a01583bea566724"
---

## Summary

ByteByteGo walks through the architecture of Inkling, Thinking Machines Lab's first model trained from scratch, released with Apache-2.0 open weights on July 15, 2026. It covers the Mixture-of-Experts design (975B total, about 41B active), how the router stays balanced without an auxiliary loss, the 5:1 mix of sliding-window and full attention behind a one-million-token context, the choice of relative position encoding over RoPE, short convolutions, encoder-free image and audio input, and a trained "thinking effort" setting. It ends with the trade-offs of each choice.

## Key takeaways

- Total parameters set memory, active parameters set per-token compute: Inkling has 66 layers of 256 experts with 6 routed plus 2 shared experts per token, so about 4% of 975B runs at a time, but the full-precision checkpoint still needs about 2 TB of GPU memory (8 B300s or 16 H200s); the quantised one about 600 GB.
- Auxiliary-loss-free load balancing: each expert has a bias that is added only when choosing the top experts, never when weighting their outputs, and is nudged by a counting rule outside backprop. Busy experts get picked less, without a balance loss fighting the next-token objective (which otherwise trades text quality against routing collapse).
- Long context through mostly-local layers: 55 sliding-window layers and 11 full-attention layers (5:1), so cost grows roughly linearly; far-away facts travel through the one-in-six global layers. Expect good gist over long documents but possible misses on a single buried detail.
- Relative position (Shaw-style) instead of RoPE: a learned bias per token distance, clipped beyond a cutoff, means a pair 900,000 tokens apart uses a value seen constantly in training, so nothing is extrapolated. The cost: serving frameworks built around RoPE needed new code.
- Encoder-free multimodality: audio becomes a mel spectrogram rounded to fixed levels (dMel), images become 40x40 patches through a small hMLP stem, both trained jointly with the model.
- Thinking effort (0 to 1) is learned in RL by varying a system message and the per-token cost; sweeping it gives a score-vs-tokens curve, and Inkling matches Nemotron 3 Ultra on Terminal Bench 2.1 with about a third of the tokens. Benchmarks then become a point on a curve.

## Links

- [Introducing Inkling](https://thinkingmachines.ai/news/introducing-inkling/) — Thinking Machines' launch post covering the MoE design, the local/global attention mix, relative position, convolutions, encoder-free inputs and effort curves. (not read: fetch limit)
- [Inkling model card](https://huggingface.co/thinkingmachines/Inkling) — Weights under Apache 2.0, hardware requirements for full and quantised checkpoints, data provenance in general terms and advice to add external moderation. (not read: fetch limit)
- [The Future Worth Building Is Human](https://thinkingmachines.ai/blog/the-future-worth-building-is-human/) — The company's mission essay on AI that extends human will and judgment. (not read: fetch limit)
- [Tinker](https://tinker-docs.thinkingmachines.ai/tinker/) — Thinking Machines' hosted service for fine-tuning open models. (not read: fetch limit)
- [Interaction Models: A Scalable Approach to Human-AI Collaboration](https://thinkingmachines.ai/blog/interaction-models/) — The earlier real-time interaction system that first used dMel audio, 40x40 hMLP image patches and jointly trained components. (not read: fetch limit)
- [Thinking effort](https://tinker-docs.thinkingmachines.ai/cookbook/inkling/thinking-effort/) — Tinker cookbook page on the effort presets (0 to 0.99), the system-message mechanism, and why effort and max tokens are separate settings. (not read: fetch limit)
- [thinkingmachines/Inkling vLLM recipe](https://recipes.vllm.ai/thinkingmachines/Inkling) — vLLM serving notes describing the 55/11 layer split, the learned relative-position term and the width-4 convolutions. (not read: fetch limit)
- [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437v1) — The MoE design with shared experts and bias-based balancing that Inkling largely follows. (not read: fetch limit)
- [Auxiliary-Loss-Free Load Balancing Strategy for Mixture-of-Experts](https://arxiv.org/abs/2408.15664v1) — Wang et al.'s per-expert bias on routing scores that balances load without a competing loss. (not read: fetch limit)
- [Self-Attention with Relative Position Representations](https://arxiv.org/abs/1803.02155v2) — Shaw et al. (2018) on encoding pairwise distances, clipped beyond a maximum, instead of absolute positions. (not read: fetch limit)
- [dMel: Speech Tokenization made Simple](https://arxiv.org/abs/2407.15835v3) — Discretising mel-filterbank energies into bins as a training-free speech tokenizer. (not read: fetch limit)
- [Three things everyone should know about Vision Transformers](https://arxiv.org/abs/2203.09795v1) — Includes the hMLP patch stem, which adds under 1% compute over a linear patch projection. (not read: fetch limit)

## Packages and tools

- [Inkling](https://huggingface.co/thinkingmachines/Inkling) — Thinking Machines' 975B-parameter open-weights MoE model with a 1M-token context. · area: ai-llm
- [Tinker](https://tinker-docs.thinkingmachines.ai/tinker/) — Hosted fine-tuning API for open-weight models. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — Inference engine with a serving recipe for Inkling. · area: ai-llm

## Worth learning next

- MoE serving economics: why memory, not FLOPs, sets the hardware floor, and how expert parallelism spreads hot experts across GPUs.
- Long-context architectures (sliding-window plus global layers, GQA) and how to test retrieval of a single buried fact before trusting a long-context model in a RAG pipeline.

## Source

- Issue on the web: https://blog.bytebytego.com/p/the-new-american-ai-model-designed
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a01583bea566724)
