---
title: "Google solved an Old RNN Problem"
source: "Daily Dose of Data Science"
date: 2026-04-16
topic: ml-fundamentals
tags: [transformers, long-context, attention, agent-memory]
link: "https://blog.dailydoseofds.com/p/google-solved-an-old-rnn-problem"
gmail_thread: "19d931b75f66a66e"
---

## Summary

Explains Memory Caching, a Google Research method that gives RNNs a growing memory. Instead of squeezing a whole sequence into one fixed-size state, the model saves its memory state at the end of each segment and lets each token attend over those saved checkpoints. This sits between RNN and Transformer cost and recall. The sponsored intro also sketches five levels of AI agents, from stateless prompt-response to systems that build and deploy their own scheduled workflows.

## Key takeaways

- Cost trade-off: standard RNNs are O(L), Transformers O(L²), Memory Caching O(NL) where N is the number of cached segments, so N is a dial between RNN efficiency and Transformer-like recall.
- Four ways to read the cache: Residual Memory (sum states), Gated Residual Memory (input-dependent gates per segment, the best performer), Memory Soup (interpolate memory parameters per token) and Sparse Selective Caching (MoE-style routing to a few segments).
- Hybrid RNN/attention models can be viewed as a special case of Memory Caching, which explains why hybrids work.
- It closes much of the recall gap and improves Titans, but Transformers still win the hardest retrieval tasks (UUID lookup at long context), and tests stop at 1.3B parameters.
- Agent levels: 1 stateless calls, 2 interactive assistants with memory, 3 delegated execution (Claude Code, Codex), 4 scheduled autonomous agents with persistent state, 5 systems whose output is itself a level-4 agent.

## Links

- [Memory Caching: RNNs with Growing Memory (arXiv 2602.24281)](https://arxiv.org/abs/2602.24281) — The Google Research paper on caching segment-end memory states so tokens can look back over checkpoints. (not read: fetch limit)
- [Titans + MIRAS: Helping AI have long-term memory](https://www.research.google/blog/titans-miras-helping-ai-have-long-term-memory/) — Google Research's earlier memory-augmented sequence models from the same team. (not read: fetch limit)

## Packages and tools

- [Sim](https://github.com/simstudioai/sim) — Open-source, self-hostable AI workflow builder; its Mothership feature creates tables, integrations and schedules from a description. · area: ai-llm

## Worth learning next

- Linear-attention and state-space models (Mamba, RWKV) versus Transformers for long-context inference cost.
- How agent "memory" in products (session state, vector stores) differs from model-level memory like this.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/google-solved-an-old-rnn-problem
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d931b75f66a66e)
