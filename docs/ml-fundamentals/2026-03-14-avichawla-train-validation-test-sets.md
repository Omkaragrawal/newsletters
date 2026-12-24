---
title: "How to Actually Use Train, Validation, and Test Sets in ML"
source: "Daily Dose of Data Science"
date: 2026-03-14
topic: ml-fundamentals
tags: [cross-validation, data-leakage, model-evaluation, reinforcement-learning]
link: "https://blog.dailydoseofds.com/p/how-to-actually-use-train-validation-e2a"
gmail_thread: "19ce93dd8dc99126"
---

## Summary

A practical guide to splitting data correctly. Treat the test set as if it doesn't exist until the end; iterate on the train set and judge on validation; and know that heavy tuning against one validation split slowly overfits to it, which k-fold or nested cross-validation fixes. After choosing a model, retrain on train plus validation, then score once on test, and never use the test score for model choices. It covers what to do when the test result disappoints, and four commonly missed cases: time-ordered data, imbalanced classes, preprocessing leakage and grouped samples. An opening section summarises an Unsloth and NVIDIA post on building RL environments for agents with NeMo Gym.

## Key takeaways

- Every decision made from validation scores leaks a little of that set into the model; trying 1,000 configs and picking the best effectively trains on it. Use k-fold (k=5 or 10) cross-validation, and nested CV when tuning hard.
- The test set gives one final unbiased estimate; once its result has shaped a decision, it is no longer unbiased. Keep a separate holdout (for example from production data) for major milestones.
- Fit scalers, encoders, imputers and feature selectors on training data only, then apply them to validation and test; fitting on all data leaks test statistics.
- Time series need chronological splits and walk-forward validation; random splits train on the future.
- Use stratified splits for imbalanced classes and group-aware splits (GroupKFold) when one user or patient has many rows.
- In agentic RL, the environment (state, tool calls, sandboxing, verifiable rewards) is the hard part; the optimiser (GRPO, PPO) just maximises whatever reward you define.

## Links

- [RL environments: what they are and how to build them (Unsloth)](https://unsloth.ai/blog/rl-environments) — Unsloth and NVIDIA's deep dive on decoupling environment logic from training with NeMo Gym: agent servers for rollouts, resource servers for session state, verifiers for rewards, and Unsloth running GRPO on the trajectories. (not read: fetch limit)
- 8 cautionary measures in ML — The newsletter's earlier post on common ML pitfalls, linked as further reading. (not read: link not resolved)
- 11 powerful techniques to supercharge ML models — Another earlier post linked as further reading. (not read: link not resolved)

## Packages and tools

- [scikit-learn](https://scikit-learn.org/) — Provides KFold, StratifiedKFold, GroupKFold, GroupShuffleSplit and TimeSeriesSplit for the split strategies described. · area: ai-llm
- [NeMo Gym](https://docs.nvidia.com/nemo/gym) — NVIDIA library for building RL environments separate from the training loop. · area: ai-llm
- [Unsloth](https://unsloth.ai/) — Fast fine-tuning library used as the GRPO training backend. · area: ai-llm

## Worth learning next

- Apply the same discipline to LLM evals: keep a held-out eval set you never tune prompts against.
- Leakage-safe preprocessing with pipelines (fit on train inside each fold).

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-to-actually-use-train-validation-e2a
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ce93dd8dc99126)
