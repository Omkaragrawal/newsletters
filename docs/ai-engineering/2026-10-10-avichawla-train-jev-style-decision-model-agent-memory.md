---
title: "Train your own Jev-style decision model locally!"
source: "Daily Dose of Data Science"
date: 2026-10-10
topic: ai-engineering
tags: [agent-memory, fine-tuning, decision-models, knowledge-graphs]
link: "https://blog.dailydoseofds.com/p/train-your-own-jev-style-decision"
gmail_thread: "1a122e0cac1a55a0"
---

## Summary

Two items. First, six context types an agent memory system should serve (facts, entities, episodes, thread summaries, observations, user summaries) as different reads over one temporal memory graph, using Zep's open-source Graphiti as the example. Second, a video walkthrough of LoRA-fine-tuning Qwen3.5 0.8B into a Jev-style decision model with Unsloth Studio, lifting accuracy from 37% to 65% in 60 steps (about 10 minutes) on 4 GB of VRAM.

## Key takeaways

- Facts carry validity dates so an outdated truth is closed, not deleted; entities are maintained briefings combining many facts about one thing.
- Episodes keep the original wording (field names, error codes) as evidence; thread summaries capture how a session ended (e.g. service restored but root cause open).
- Observations surface evidence-backed patterns across conversations without claiming causation; user summaries give context when a returning user just says "hi".
- Don't build six stores: store history once in a temporal graph and read it six ways, and evaluate memory by whether it returns the right form of context, not just related text.
- A tiny base model can learn a narrow typed decision task quickly with LoRA on consumer hardware; the video covers setup, dataset choice, training, testing in the app, the same workflow in code, and saving for inference.

## Links

- [Graphiti](https://github.com/getzep/graphiti) — Open-source temporal knowledge graph framework that tracks how facts change while keeping their sources. (not read: from issue text)
- Train your own Jev-style decision model locally — the video walkthrough on the post itself; the Agent Engineering course parts 3-4 (LangGraph + Jev routing, guardrails, planning and stopping) are linked only via redirects. (not read: from issue text)

## Packages and tools

- [Graphiti](https://github.com/getzep/graphiti) — Temporal graph memory for agents that assembles several context types into one fixed-budget block. · area: ai-llm
- [Unsloth](https://github.com/unslothai/unsloth) — Fast LoRA fine-tuning library; Unsloth Studio is its UI used in the video. · area: ai-llm
- [Jev (TypeSafe)](https://typesafe.ai/) — The decision model whose style of typed, probabilistic outputs is reproduced. · area: ai-llm

## Worth learning next

- Bitemporal data modelling (valid time vs record time) for agent memory and audit-friendly backends.
- LoRA fine-tuning a small classifier for a routing step instead of calling a large model.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/train-your-own-jev-style-decision
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a122e0cac1a55a0)
