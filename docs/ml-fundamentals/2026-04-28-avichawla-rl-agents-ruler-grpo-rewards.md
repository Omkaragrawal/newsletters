---
title: "How Top AI Labs Are Building RL Agents in 2026"
source: "Daily Dose of Data Science"
date: 2026-04-28
topic: ml-fundamentals
tags: [reinforcement-learning, grpo, llm-as-judge, reward-models, fine-tuning]
link: "https://blog.dailydoseofds.com/p/how-top-ai-labs-are-building-rl-agents"
gmail_thread: "19dd12013dcde055"
---

## Summary

A walkthrough of how reinforcement learning for LLMs moved from RLHF with PPO to verifiable rewards with GRPO, and why agents are still hard to train with RL. PPO needed four full-size models in memory (policy, reference, reward model, critic); DeepSeek R1's RLVR plus GRPO cut that to about two by using rule-based verifiers and group-normalised rewards. Most agent tasks (RAG answers, support replies, summaries) have no verifier, so the reward signal is the bottleneck. The post shows RULER from OpenPipe's ART framework, which uses an LLM judge to rank a group of trajectories relatively, with code for a RAG agent's training loop.

## Key takeaways

- GRPO only needs relative quality within a group: generate several responses per prompt, normalise their rewards, and reinforce the above-average ones; no critic model is needed.
- PPO on a 7B model meant about 28B parameters in memory (policy, frozen reference, reward model, critic); GRPO with verifiable rewards collapses this to roughly the policy plus a reference.
- DeepSeek R1-Zero went from 15.6% to 77.9% on AIME 2024 with GRPO and binary verifiable rewards only, and learned to reason step by step on its own.
- For non-verifiable agent tasks, hand-written reward functions are slow to build and brittle (change the retriever or a tool and they break); an LLM judge ranking 4 to 8 trajectories against the system prompt replaces them.
- Relative ranking is easier for a judge than absolute scoring, and tightening the system prompt automatically tightens the judge (a hallucinated answer dropped from 0.45 to 0.20 when the prompt said "only the retrieved context").
- Combine signals where possible: add a deterministic 0/1 correctness check on top of the judge score; a cheaper judge like Qwen3 32B often suffices.

## Links

- [OpenPipe ART](https://github.com/OpenPipe/ART) — Open-source agent reinforcement training framework (GRPO with LoRA) that includes the RULER judge-based reward and Colab notebooks for end-to-end training. (not read: fetch limit)

## Packages and tools

- [ART (Agent Reinforcement Trainer)](https://github.com/OpenPipe/ART) — Trains multi-step agents with GRPO; `ruler_score_group` scores trajectory groups with an LLM judge · area: ai-llm
- [LiteLLM](https://github.com/BerriAI/litellm) — Model gateway RULER uses to call any judge model · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — Runs local models that can act as the judge · area: ai-llm

## Worth learning next

- The PPO vs GRPO training signal (advantage, KL penalty) at a conceptual level.
- Designing rubrics for LLM judges that double as eval criteria and RL rewards.
- When an agent task is verifiable (SQL results, tests) and can use a cheap deterministic reward instead of a judge.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-top-ai-labs-are-building-rl-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dd12013dcde055)
