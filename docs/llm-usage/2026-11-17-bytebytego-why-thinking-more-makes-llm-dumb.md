---
title: "Why Thinking More Can Make an LLM Dumb"
source: "ByteByteGo"
date: 2026-11-17
topic: llm-usage
tags: [reasoning-models, chain-of-thought, test-time-compute, overthinking]
link: "https://blog.bytebytego.com/p/why-thinking-more-can-make-an-llm"
gmail_thread: "1a1ea5bc184b7093"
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

## Links

- [Learning to reason with LLMs](https://openai.com/index/learning-to-reason-with-llms/) — OpenAI's announcement of o1, a model trained with reinforcement learning to write a long internal chain of thought before answering. It reports that accuracy keeps rising with both more training-time RL and more thinking time at test time, and that the model learns to spot and fix its own mistakes and to switch approaches when one fails.
- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) — DeepSeek's paper showing that reasoning ability can be drawn out with pure reinforcement learning, without human-written reasoning traces. The resulting models beat supervised baselines on verifiable math, coding and STEM tasks, and their reasoning can be distilled into smaller models.

## Packages and tools

- [OpenAI o1](https://openai.com/o1/) — OpenAI's first reasoning model, trained to produce intermediate work before the final answer even when only the answer is asked for. · area: ai-llm
- [DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1) — Open-weight reasoning model; R1-Zero went straight from pretraining to GRPO reinforcement learning, while R1 added supervised fine-tuning first to fix readability and language mixing. · area: ai-llm

## Worth learning next

- Tune reasoning effort/thinking budgets per task type in your LLM calls instead of maxing them everywhere.
- Build small evals comparing low vs high reasoning effort on your own prompts.

## Source

- Issue on the web: https://blog.bytebytego.com/p/why-thinking-more-can-make-an-llm
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ea5bc184b7093)
