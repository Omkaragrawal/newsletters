---
title: "How to Build an RL Environment"
source: "Daily Dose of Data Science"
date: 2026-07-09
topic: ml-fundamentals
tags: [reinforcement-learning, rl-environments, grpo, reward-design, verifiers]
link: "https://blog.dailydoseofds.com/p/how-to-build-an-rl-environment"
gmail_thread: "19f48a79b46fc002"
---

## Summary

A hands-on walkthrough of building a reinforcement-learning environment for LLMs with Prime Intellect's open-source Verifiers library, using Othello as the example. It frames LLM training eras as text, conversations and now environments, explains state, action, reward and environment, and shows how DeepSeek-R1's GRPO replaced a learned reward model with plain Python reward functions. The issue builds a multi-turn environment where the LLM plays Black against a random or minimax engine, designs a four-part reward, runs evals with `prime eval`, and lays out a data-generation, SFT and RL training path, ending with a generic skeleton for any turn-based task.

## Key takeaways

- With GRPO, the reward can be a plain function: sample several answers to the same prompt, score each, and push the model toward those above the group mean, so no separate preference model is needed.
- The environment is now the scarce piece: it presents the task, accepts actions, enforces rules and produces the final state that the reward scores; labs reportedly considered spending over $1B a year on them.
- Use several reward signals, not a single win/loss bit: win score, piece advantage (separates close losses from blowouts so early training has a gradient), low-weight format compliance, and a capped invalid-move penalty; weights here were 1.0, 1.0, 0.2, 1.0.
- Keep the opponent deterministic (fixed seed per position) so different models are compared under identical conditions; tune difficulty with a randomness parameter on top of depth-3 minimax.
- Invalid actions should return an error and a retry with a penalty, not end the episode, and the model should emit `<think>` then `<move>` so it reasons before committing.
- Train in stages: generate games with a strong model and keep only wins and draws, SFT for format and legal moves first, then RL for strategy.
- The same skeleton (parse, validate, apply, respond, score) fits coding agents (run tests), support agents (check the retrieved record) and research tasks (verify a claim against its source).

## Links

- [Build a Custom RL Environment (Lightning AI Studio template)](https://lightning.ai) — Runnable code, setup and GPUs for the Othello environment in the article; only a tracking link was given, so the exact template URL is unknown. (not read: fetch limit)
- [Verifiers (Prime Intellect)](https://github.com/PrimeIntellect-ai/verifiers) — The open-source library used to define multi-turn environments, rubrics and evals. (not read: fetch limit)

## Packages and tools

- [verifiers](https://github.com/PrimeIntellect-ai/verifiers) — Prime Intellect's RL environment framework (MultiTurnEnv, XMLParser, Rubric) with a hub of 2,500+ open environments and the `prime eval` CLI. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — Serves open-weight models locally behind an OpenAI-compatible endpoint. · area: ai-llm
- [Lightning AI](https://lightning.ai) — Hosted OpenAI-compatible inference and GPU studios used to run the evaluations. · area: ai-llm

## Worth learning next

- Reward design patterns: outcome reward, partial credit, format reward and capped penalties, and how each shapes learning.
- How GRPO differs from PPO and RLHF with a learned reward model.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-to-build-an-rl-environment
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f48a79b46fc002)
