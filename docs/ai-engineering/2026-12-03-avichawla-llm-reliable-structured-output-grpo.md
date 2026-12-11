---
title: "Training an LLM to Generate Reliable Structured Output"
source: "Daily Dose of Data Science"
date: 2026-12-03
topic: ai-engineering
tags: [structured-output, grpo, reinforcement-learning, fine-tuning, json-schema]
link: "https://blog.dailydoseofds.com/p/training-an-llm-to-generate-reliable-897"
---

## Summary

Shows why supervised fine-tuning plateaus on structured output (it learns to look like valid JSON, not to be valid) and how GRPO trains against a reward function written in code instead. A Qwen3-8B invoice-extraction model is trained with a JSON-schema reward on a managed training API, raising schema-valid output from 62% to 82%. The issue also covers knowledge distillation basics and an agent guardrail tool.

## Key takeaways

- SFT's token-level loss barely penalises one wrongly typed field, so adding examples improves metrics then flattens; the limit is the objective, not the data.
- GRPO: sample a group (4-8) of completions per prompt, score each with a reward function, normalise within the group, and reinforce above-average answers. No labelled outputs needed, only realistic prompts.
- Reward shaping matters: 0.0 if not JSON, 0.5 if JSON but schema-invalid, 1.0 if schema-valid. The middle score gives a gradient to climb.
- Infra: GRPO is much heavier than SFT and rollout weights must stay in sync with the trainer, otherwise you train on answers from a stale model.
- Qwen3 emits think blocks by default; strip or disable them or the reward scores the reasoning instead of the JSON.
- Pattern generalises to anything checkable in code: SQL that parses, API response shapes, tool calls, linter-passing code.
- Knowledge distillation trains a smaller student to match a teacher's output distribution (KL divergence loss), trading a little accuracy for faster inference.

## Worth learning next

- Provider-side structured outputs / constrained decoding vs fine-tuning, and validating LLM JSON with zod in Node.js.
- Verifiable-reward RL concepts (GRPO vs PPO) at an explainer level.
