---
title: "4 Stages of Training LLMs from Scratch"
source: "Daily Dose of Data Science"
date: 2026-12-12
topic: ml-fundamentals
tags: [llm-training, pre-training, instruction-tuning, rlhf, grpo]
link: "https://blog.dailydoseofds.com/p/4-stages-of-training-llms-from-scratch-f5e"
---

## Summary

A visual overview of how a randomly initialised model becomes a useful assistant in four stages: pre-training, instruction fine-tuning, preference fine-tuning (RLHF) and reasoning fine-tuning (RL with verifiable rewards). The issue also carries two sponsored items on agent tooling: turning repeated agent "skills" into code-driven workflows to save tokens, and enforcing support-agent rules in an engine instead of a system prompt.

## Key takeaways

- Stage 0, random weights: the model outputs gibberish. Stage 1, pre-training: next-token prediction on huge corpora teaches grammar and facts, but the model only continues text rather than answering.
- Stage 2, instruction fine-tuning on instruction-response pairs makes it follow prompts, answer, summarise and write code. By here the raw internet and the human-labelling budget are mostly used up.
- Stage 3, preference fine-tuning: humans pick between two responses, a reward model learns to predict the preference, and the LLM is updated with RL (RLHF, classically with PPO). It aligns behaviour where there's no single correct answer.
- Stage 4, reasoning fine-tuning: for maths and logic the reward is correctness against a known answer (RL with verifiable rewards), with GRPO as the popular algorithm. No human preference data is needed.
- Sponsored but useful idea: when an agent skill repeats daily, moving coordination from the model into code (typed steps, model calls only where judgment is needed) cut one code-review run from about 4.6M to about 506K tokens in the vendor's own test.
- Sponsored but useful idea: business rules in a system prompt can be overridden by a confident user message; enforcing rules as policies checked against the draft reply before it is sent is sturdier.

## Worth learning next

- Compare SFT, DPO and GRPO by the data and machinery each needs.
- Where RLVR applies to backend work: unit tests and type checks as verifiable rewards for code models.
- Guardrails outside the prompt: validating LLM replies against policies before they reach users.
