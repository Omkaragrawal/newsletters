---
title: "Why Thinking More Can Make an LLM Dumb"
source: "ByteByteGo"
date: 2026-11-17
topic: llm-usage
tags: [reasoning-models, chain-of-thought, test-time-compute, overthinking]
link: "https://blog.bytebytego.com/p/why-thinking-more-can-make-an-llm"
---

## Summary

Explains how reasoning models use intermediate "thinking" tokens as a scratchpad, why extra inference-time compute helps on hard problems, and why it can hurt on easy ones. It covers how DeepSeek's R1-Zero learned to revisit its own steps through reinforcement learning with GRPO, and two failure modes: wasted effort after a correct answer, and drift into a different question that changes a right answer into a wrong one.

## Key takeaways

- Each generated token conditions later tokens, so writing down intermediate results (chain of thought) lets a model carry correct partial answers forward.
- Inference-time (test-time) scaling spends more compute per request; one long attempt helps when an idea needs verifying, several independent attempts help when errors are uncorrelated.
- GRPO scores a group of attempts per question and pushes the model toward attempts that beat their peers, with no separate critic model; verifiable rewards (answer keys, tests) make this work.
- Correctness-only rewards don't penalise verbosity, which is one cause of overthinking (e.g. thirteen re-derivations of 2+3).
- A second pass is only useful if it checks something the first pass could have missed.
- Long reasoning can reinterpret the question (scheduled vs actual departure time) and change a correct answer.

## Worth learning next

- Tune reasoning effort/thinking budgets per task type in your LLM calls instead of maxing them everywhere.
- Build small evals comparing low vs high reasoning effort on your own prompts.
