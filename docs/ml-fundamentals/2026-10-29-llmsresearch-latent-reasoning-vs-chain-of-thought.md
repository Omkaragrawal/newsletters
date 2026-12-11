---
title: "Latent Reasoning vs. Chain-of-Thought: How Models Think and Learn New Tasks"
source: "LLMs Research"
date: 2026-10-29
topic: ml-fundamentals
tags: [chain-of-thought, looped-models, test-time-compute, reasoning-models, kv-cache]
link: "https://llmsresearch.substack.com/p/latent-reasoning-vs-chain-of-thought"
---

## Summary

The article compares reasoning approaches along two axes: how a model acquires task information (in-context examples, recurrent memory, or gradient-based adaptation) and where intermediate computation happens (language tokens, learned abstract tokens, or continuous hidden states). Verbal chain-of-thought ties reasoning to generated tokens, which costs time, compute and KV-cache memory as traces grow. It walks through Coconut, Abstract-CoT, latent communication, looped/recurrent-depth models and HRM/TRM, then describes Pathway's BDH-CQ. BDH-CQ writes demonstrations into a recurrent memory and solves queries in a separate continuous workspace with fixed weights.

## Key takeaways

- Chain-of-thought gives a token scratchpad, but longer traces mean more decoding, a bigger KV cache and context used up by intermediate steps.
- Coconut feeds the last hidden state back as the next input embedding, trained with a curriculum that replaces verbal steps; it can keep several candidate paths in one state.
- Abstract-CoT compresses reasoning into learned discrete tokens (up to 11.6x fewer reasoning tokens); latent-communication methods pass embeddings or caches between agents instead of text.
- Looped/recurrent-depth models reuse one block repeatedly for more effective depth, giving a dial for inference-time compute.
- HRM/TRM refine latent states recursively, but their ARC pipelines adapt to each new task with gradient updates; BDH-CQ adapts through recurrent memory with no weight updates or task IDs.
- A 150M-parameter BDH-CQ reached 29.5% pass@2 on public ARC-AGI-1 at about $0.0007 per task, with accuracy rising as latent "effort" increases (21% to 29.5%); it is a cost-efficiency result, not an accuracy lead.

## Worth learning next

- How test-time compute scaling works in reasoning LLMs, and its effect on serving cost and latency.
- KV-cache memory growth in transformers and why long reasoning traces stress inference infrastructure.
