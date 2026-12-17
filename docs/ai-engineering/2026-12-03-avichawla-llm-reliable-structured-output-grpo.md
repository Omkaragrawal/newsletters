---
title: "Training an LLM to Generate Reliable Structured Output"
source: "Daily Dose of Data Science"
date: 2026-12-03
topic: ai-engineering
tags: [structured-output, grpo, reinforcement-learning, fine-tuning, json-schema]
link: "https://blog.dailydoseofds.com/p/training-an-llm-to-generate-reliable-897"
gmail_thread: "1a23936d04a948d8"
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

## Links

- [fw-ai/cookbook](https://github.com/fw-ai/cookbook) — Fireworks AI's collection of ready-to-run recipes for training models on its platform (reinforcement learning, preference optimisation and supervised fine-tuning), with Training API recipes, evaluation packages and agent skills for coding assistants; the issue points to it as the Training API docs.
- [grpo-finetuning-qwen3 (ai-engineering-hub)](https://github.com/patchy631/ai-engineering-hub/tree/main/grpo-finetuning-qwen3) — A notebook and agent-skill script that fine-tune Qwen3-8B with GRPO on the Fireworks Training API for structured JSON invoice extraction, reaching 82% schema-valid outputs, ahead of the base model and GPT-4.1.

## Packages and tools

- [Fireworks AI](https://fireworks.ai/) — Managed platform whose Training API runs the GRPO loop (GPU provisioning, forward and backward passes, checkpoints, weight sync to inference) and whose serverless endpoint hosts the tuned model. · area: ai-llm
- [Fireworks cookbook](https://github.com/fw-ai/cookbook) — Recipes for the Fireworks Training API, including the `rl_loop` recipe used for the GRPO run. · area: ai-llm
- [jsonschema](https://pypi.org/project/jsonschema/) — Python JSON Schema validator used inside the reward function to check types, required fields and nested rules. · area: data-validation
- [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B) — Open-weights base model fine-tuned for invoice JSON extraction (62% to 82% schema-valid). · area: ai-llm
- [Beacon](https://github.com/Asymptote-Labs/agent-beacon) — Sponsored item: open-source guardrail tool from Asymptote Labs that learns from risky coding-agent actions (Claude Code, Codex, Cursor) and turns them into blocking rules. · area: security

## Worth learning next

- Provider-side structured outputs / constrained decoding vs fine-tuning, and validating LLM JSON with zod in Node.js.
- Verifiable-reward RL concepts (GRPO vs PPO) at an explainer level.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/training-an-llm-to-generate-reliable-897
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23936d04a948d8)
