---
title: "Build Agents That Can Learn Like Humans"
source: "Daily Dose of Data Science (Avi Chawla)"
date: 2026-01-29
topic: ai-engineering
tags: [reinforcement-learning, grpo, llm-as-judge, fine-tuning, vllm, unsloth]
link: "https://blog.dailydoseofds.com/p/build-agents-that-can-learn-like"
gmail_thread: "19c064464f415f27"
---

## Summary

A hands-on video post on ART (Agent Reinforcement Trainer), an open-source framework for training multi-step, tool-using agents with reinforcement learning without hand-written reward functions. The agent attempts each task several times, an LLM judge ranks the attempts relative to each other, and GRPO (the algorithm behind DeepSeek R1) updates the model from what worked better. The walkthrough fine-tunes a small Qwen model to search through emails, all running locally.

## Key takeaways

- Relative grading removes reward engineering: you don't score outputs on an absolute scale, you only need a judge to say which of several attempts was better, a comparison LLM judges handle well.
- That is GRPO's core idea: sample a group of trajectories per task and push the policy towards the ones that beat the group average.
- Most RL frameworks assume one input and one output; ART supports multi-turn trajectories with tool calls, which is what real agents (search, API calls, multi-step reasoning) produce.
- ART combines vLLM for serving the model and generating trajectories with Unsloth for applying GRPO updates, and integrates with LangGraph, CrewAI and Google ADK.
- The payoff is task-specific: a small open model trained this way can beat larger closed models on one narrow job, such as email search.

## Links

- [OpenPipe/ART on GitHub](https://github.com/OpenPipe/ART) — The framework's repo, with the notebook from the video and more examples. (not read: fetch limit)

## Packages and tools

- [ART (OpenPipe)](https://github.com/OpenPipe/ART) — Open-source agent reinforcement training library using GRPO and LLM-judge rewards for multi-turn, tool-using agents. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — Inference engine ART uses to serve the model and generate rollouts. · area: ai-llm
- [Unsloth](https://github.com/unslothai/unsloth) — Fast fine-tuning library ART uses to apply GRPO training. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent framework ART integrates with. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework ART integrates with. · area: ai-llm
- [Google ADK](https://github.com/google/adk-python) — Google's Agent Development Kit, another supported integration. · area: ai-llm

## Worth learning next

- GRPO versus PPO and DPO: what each needs (reward model, preference pairs, group sampling) and when to use them.
- Designing an evaluation and judge prompt that ranks agent trajectories reliably before using it as a training reward.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-agents-that-can-learn-like
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c064464f415f27)
