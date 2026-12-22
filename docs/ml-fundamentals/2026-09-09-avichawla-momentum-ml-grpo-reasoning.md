---
title: "Momentum in ML, Explained Visually and Intuitively!"
source: "Daily Dose of Data Science"
date: 2026-09-09
topic: ml-fundamentals
tags: [optimization, gradient-descent, grpo, fine-tuning, reinforcement-learning]
link: "https://blog.dailydoseofds.com/p/momentum-in-ml-explained-visually-342"
gmail_thread: "1a082e8ff1f6c938"
---

## Summary

Three parts: a sponsor-style intro to Strix, an open-source AI pentesting agent; a visual explanation of why momentum fixes the oscillation problem of plain gradient descent; and a walkthrough of turning a base model (Qwen3-4B-Base) into a reasoning model with GRPO using Unsloth and Hugging Face TRL, with deterministic reward functions instead of labelled data.

## Key takeaways

- Plain gradient descent updates only from the current gradient, so it zig-zags across steep directions and can stall short of the optimum.
- Momentum adds a moving average of past gradients: oscillating components cancel out and consistent ones accumulate, giving a smoother, faster path. The momentum rate is a hyperparameter; too high overshoots the minimum, too low removes the benefit.
- GRPO (Group Relative Policy Optimization) samples several answers per prompt, scores them with deterministic reward functions (exact format, approximate format, correct answer, numbers present) and uses the group-relative scores as the training signal, so no human labels are needed.
- The GRPO recipe: load a base model, attach LoRA adapters, format a math dataset (Open R1 Math) with a reasoning system prompt, define rewards, then run TRL's `GRPOConfig`/`GRPOTrainer`.
- Use reinforcement fine-tuning when outputs can be checked automatically (math, code); use supervised fine-tuning when you have good labelled examples.
- Security note from the intro: AI-built apps leaked tokens and IDs through open databases and missing access control while tests passed; automated attacker-style scanning before releases catches what unit tests don't.

## Links

- [Momentum in ML, Explained Visually and Intuitively!](https://blog.dailydoseofds.com/p/momentum-in-ml-explained-visually-342) — The issue itself; links to the Strix repo, earlier posts (distributed training with PySpark MLlib, Bayesian optimization, 15 ways to optimize neural network training), a momentum demo tool and the GRPO notebook are tracking redirects only (not read: from issue text).

## Packages and tools

- [Strix](https://github.com/usestrix/strix) — Open-source AI pentesting agent that crawls a running app, probes abuse paths and reports findings with proofs of concept · area: security
- [Unsloth](https://github.com/unslothai/unsloth) — Library for fast, memory-efficient LLM fine-tuning with LoRA · area: ai-llm
- [TRL](https://github.com/huggingface/trl) — Hugging Face library with `GRPOConfig` and `GRPOTrainer` for reinforcement fine-tuning · area: ai-llm

## Worth learning next

- Adam vs SGD with momentum, and why Adam is the default for transformers.
- When reinforcement fine-tuning with verifiable rewards is worth it compared with prompting or SFT.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/momentum-in-ml-explained-visually-342
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a082e8ff1f6c938)
