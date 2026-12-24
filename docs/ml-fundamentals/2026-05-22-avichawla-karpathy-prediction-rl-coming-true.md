---
title: "Karpathy's Prediction About RL is Coming True Now!"
source: "Daily Dose of Data Science"
date: 2026-05-22
topic: ml-fundamentals
tags: [reinforcement-learning, grpo, reward-models, llm-as-judge, ai-agents]
link: "https://blog.dailydoseofds.com/p/karpathys-prediction-about-rl-is"
gmail_thread: "19e4c9e04ef4fa8e"
---

## Summary

A short issue on the reward-function bottleneck in reinforcement learning for LLM agents. It starts from Karpathy's point that a single scalar reward is too low-dimensional to teach an agent what "good" means on complex tasks, notes that GRPO worked for math and code because those give binary, verifiable signals, and presents RULER in OpenPipe's ART as the fix: describe the reward in plain English and let an LLM judge each trajectory. The authors trained a small Qwen3 agent to play 2048 with GRPO and RULER this way.

## Key takeaways

- For agent tasks without a verifier, hand-coded scoring functions take days to write and break whenever the pipeline changes; that, not compute, is the usual RL bottleneck.
- RULER replaces the scoring function with an LLM judge that reads a natural-language rubric and ranks a group of trajectories against each other, which is exactly the relative signal GRPO needs.
- The lineage: RLHF replaced manual rankings with a reward model, GRPO dropped the separate critic model, and natural-language rewards now replace hand-written reward code, so "reward engineering becomes prompt engineering".
- Per the linked walkthrough, GRPO with verifiable rewards took DeepSeek R1-Zero from about 15.6% to 77.9% on AIME 2024, and RULER ranks groups of 4 to 8 trajectories at a time.

## Links

- [OpenPipe ART on GitHub](https://github.com/OpenPipe/ART) — Agent Reinforcement Trainer, an Apache-2.0 framework (about 10.8k stars) that trains LLM agents with GRPO from their own experience; RULER is its automatic reward generator.
- [How top AI labs are building RL agents in 2026](https://www.dailydoseofds.com/p/how-top-ai-labs-are-building-rl-agents-in-2026/) — Free walkthrough tracing RLHF (reward model plus PPO, four large models in memory) to GRPO with verifiable rewards and then to RULER's relative LLM-judge rankings for tasks like RAG and summarisation.

## Packages and tools

- [ART (Agent Reinforcement Trainer)](https://github.com/OpenPipe/ART) — Open-source GRPO training for agents, with the RULER LLM-judge reward. · area: ai-llm
- [Qwen3](https://github.com/QwenLM/Qwen3) — Open-weight model family; a small Qwen3 model is the agent trained here to play 2048. · area: ai-llm

## Worth learning next

- Read how GRPO computes group-relative advantages and why it removes the critic model.
- Write a natural-language rubric for one of your own agent tasks and test how consistently an LLM judge ranks sample trajectories.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/karpathys-prediction-about-rl-is
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e4c9e04ef4fa8e)
