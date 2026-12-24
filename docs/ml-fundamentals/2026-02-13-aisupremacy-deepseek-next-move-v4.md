---
title: "DeepSeek's Next Move: What V4 Will Look Like"
source: "AI Supremacy"
date: 2026-02-13
topic: ml-fundamentals
tags: [deepseek, open-weights, long-context, kv-cache, model-architecture]
link: "https://www.ai-supremacy.com/p/deepseeks-next-move-what-v4-will-like-model1"
gmail_thread: "19c56b97e1d4cda0"
---

## Summary

A guest preview by journalist Tony Peng, introduced by Michael Spencer, of DeepSeek's expected V4 release around the Lunar New Year 2026, reportedly codenamed MODEL1 and aimed at coding and long-context software-engineering work. The intro frames it within China's fast-moving open-weight ecosystem (Qwen, Zhipu, Moonshot, MiniMax) and lists the research DeepSeek published over the past year that is likely to show up in V4: Engram conditional memory, mHC hyper-connections, DeepSeek Sparse Attention and a tiered KV-cache store. The piece also recounts why V4 and R2 slipped: reports that training on Huawei Ascend chips failed on stability, interconnect and tooling, forcing a return to Nvidia for training. The email cuts off at the paywall, just as the section on sparsity starts.

## Key takeaways

- DeepSeek's design thread is sparsity under hardware limits: mixture-of-experts, sparse attention and separate memory let it compete with far less compute and chip access.
- Reported V4 building blocks: Engram (a lookup-based conditional memory that separates factual recall from reasoning), mHC (constrained hyper-connections that stabilise training at scale), DeepSeek Sparse Attention for 1M+ token context, and a tiered KV-cache store said to cut GPU memory use by about 40%.
- A 1M-token context that can hold a whole repository is the pitch for coding: multi-file debugging and refactoring in one pass, which is where V4 was reportedly tested against Claude and ChatGPT.
- Hardware sovereignty has real costs: per the Financial Times, training on immature accelerators with slow interconnect and young software stacks caused repeated failures, so Huawei chips ended up used only for inference.
- For builders the practical point is the open-weight option: Chinese labs ship strong models with open weights quickly, which matters for self-hosting and cost.

## Links

- [Engram: Conditional Memory via Scalable Lookup (arXiv)](https://arxiv.org/html/2601.07372v1) — DeepSeek's paper on a lookup-based memory module that stores factual knowledge separately from the reasoning layers. (not read: fetch limit)
- [mHC: Manifold-Constrained Hyper-Connections (arXiv)](https://arxiv.org/abs/2512.24880) — DeepSeek's paper on constraining hyper-connections (a residual-connection generalisation) so deep models train stably and scale. (not read: fetch limit)
- [DeepSeek-V3.2 model card](https://huggingface.co/deepseek-ai/DeepSeek-V3.2) — The release that introduced DeepSeek Sparse Attention for cheaper long-context inference. (not read: fetch limit)
- The rest of the issue's links (Silicon Valley's "966" work culture, the January 2025 DeepSeek moment, Chinese AI IPOs, company pages for Qwen, Zhipu, Moonshot, DeepSeek and MiniMax, the MODEL1 KV-cache report and Tony Peng's Recode China AI posts) are tracking redirects that couldn't be resolved. (not read: link not resolved)

## Packages and tools

- [DeepSeek Engram](https://github.com/deepseek-ai/Engram) — DeepSeek's open implementation of the Engram conditional-memory module. · area: ai-llm
- [Qwen](https://github.com/QwenLM) — Alibaba Cloud's open-weight model family. · area: ai-llm

## Worth learning next

- KV cache basics and why long context is memory-bound: how paging, offloading and tiered storage change serving cost.
- Sparse attention variants and what they trade away compared with full attention.
- Self-hosting open-weight models (vLLM, SGLang) for a backend that can't send data to a closed API.

## Source

- Issue on the web: https://www.ai-supremacy.com/p/deepseeks-next-move-what-v4-will-like-model1
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c56b97e1d4cda0)
