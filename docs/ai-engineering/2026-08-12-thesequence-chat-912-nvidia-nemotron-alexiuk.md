---
title: "The Sequence Chat - Issue 912: NVIDIA's Chris Alexiuk Talks About Nemotron, GPUs and Agentic AI"
source: "TheSequence"
date: 2026-08-12
topic: ai-engineering
tags: [open-weights, mixture-of-experts, model-routing, ai-agents, interview]
link: "https://thesequence.substack.com/p/the-sequence-chat-issue-nvidias-chris"
gmail_thread: "19ff5aada2d534c6"
---

## Summary

An interview with NVIDIA's Chris Alexiuk on the Nemotron open model family. It covers why NVIDIA ships open weights, data and recipes, how the Nemotron 3 tiers are sized to fit specific hardware, the hybrid Mamba-2 plus sparse MoE architecture with only a few attention layers, LatentMoE routing, the move into multimodal models and Nemotron 3.5 Lightning, a small fast model meant to do the grunt work inside agent harnesses.

## Key takeaways

- Use a cheap, fast "execution" model for the high-volume work inside an agent (tool calls, subagent delegation) and save the expensive frontier model for planning: Nemotron 3.5 Lightning is a 30B MoE with 3B active parameters built for exactly that, with multi-token prediction for speculative decoding and NVFP4 quantization.
- Nemotron 3 tiers are sized to hardware rather than scaling laws: Nano (~30B, 3B active) for one GPU, Super (~100B, 12B active) for one node, Ultra (~500B, 50B active) for an NVL72 rack; model cards state the intended deployment setup.
- Attention is not all you need, but you need some: hybrid SSM (Mamba-2) and MoE stacks keep a handful of attention layers because attention is what gives reliable long-context recall.
- LatentMoE compresses tokens into a latent space before routing, so about 4x more experts can be used at the same cost; the savings go into a higher top-K and better accuracy. Expert specialisation is real, but human-readable "this expert does X" stories are mostly not.
- Open data matters beyond trust: without the training data you can't fully audit a model, which is why NVIDIA releases tens of trillions of pre-training tokens alongside weights and recipes.
- Prediction: model routing is a stepping stone that will turn into a more general orchestration layer, since routing works inside pipelines but is awkward for end users.

## Links

- [NVIDIA Nemotron 3 Omni technical report](http://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Omni-report.pdf) — Technical report on Nemotron 3 Nano Omni, the first multimodal model built on the Nemotron 3 backbone, where vision and speech encoders were adapted to the hybrid Mamba-MoE stack. (not read: fetch limit)

## Packages and tools

- [Nemotron](https://research.nvidia.com/labs/nemotron/) — NVIDIA's open model family (Nano, Super, Ultra, Omni, 3.5 Lightning) released with weights, data and training recipes. · area: ai-llm

## Worth learning next

- Model tiering in agent systems: routing tool calls and subagent work to a small model and measuring cost and accuracy against a frontier-only setup.
- How state-space models (Mamba) and mixture-of-experts differ from plain transformers, and what that means for inference cost and long context.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-chat-issue-nvidias-chris
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ff5aada2d534c6)
