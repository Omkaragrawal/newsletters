---
title: "Verifiable Rewards and GRPO in RL"
source: "Daily Dose of Data Science"
date: 2026-06-30
topic: ml-fundamentals
tags: [reinforcement-learning, grpo, rlvr, knowledge-graphs, agent-memory, course]
link: "https://blog.dailydoseofds.com/p/verifiable-rewards-and-grpo-in-rl"
gmail_thread: "19f15c28edc7660c"
---

## Summary

Announces Part 10 of Daily Dose of Data Science's reinforcement learning course, on verifiable rewards and GRPO, the algorithm behind DeepSeek-R1. It picks up from the RLHF chapter and asks what happens when a checker (for math, code or formal logic) replaces the learned reward model, making the critic optional too. The chapter covers reward design for verifiable tasks, the GRPO objective with group-relative advantages, a comparison of PPO, DPO and GRPO, trade-offs such as length bias, and a hands-on GRPO run on math problems with Unsloth. A second item compares a standard knowledge graph with Zep's schema-guided temporal knowledge graph (Graphiti) as an agent memory layer.

## Key takeaways

- GRPO with verifiable rewards cuts the RLHF setup from four models (policy, reference, reward model, critic) to two, removing the biggest memory cost of RL post-training at scale.
- GRPO drops the critic by scoring each answer against the other answers in a group sampled for the same prompt (group-relative advantage), which works when rewards are cheap to compute.
- For tasks where correctness can be checked, a verifier gives an exact signal grounded in fact rather than a model's guess at human preference; DeepSeek-R1 developed chain-of-thought behaviour from this RL alone, with no supervised reasoning demonstrations.
- GRPO's limits: it only fits tasks with checkable answers, and it can bias output length.
- A knowledge graph left to an LLM extractor without a schema labels everything generically (Topic, Object, RELATES_TO), so queries degrade into similarity search; define entity and edge types up front (Graphiti uses Pydantic).
- Agent memory needs time: Graphiti detects contradictions, invalidates outdated facts and records when each fact was valid, then filters by validity before similarity search so stale facts aren't served.

## Links

### RL course

- [RL course Part 10: Verifiable rewards and GRPO](https://www.dailydoseofds.com/rl-course-part-10/) — This chapter: verifiers instead of reward models, reward design, the GRPO objective, PPO vs DPO vs GRPO, and GRPO training on math with Unsloth. (not read: fetch limit)
- [RL course Part 9: RLHF](https://www.dailydoseofds.com/rl-course-part-9/) — The previous chapter with the four-model RLHF setup that GRPO simplifies. (not read: fetch limit)
- [RL course Part 1: Foundations of Reinforcement Learning](https://www.dailydoseofds.com/rl-course-part-1/) — Series opener on agents, rewards and the RL framing. (not read: fetch limit)
- [RL course Part 2: Markov Decision Processes and Value Functions](https://www.dailydoseofds.com/rl-course-part-2/) — Formalising RL problems as MDPs. (not read: fetch limit)
- [RL course Part 3: Bellman Equations and Dynamic Programming](https://www.dailydoseofds.com/rl-course-part-3/) — Policy and value iteration with a known model. (not read: fetch limit)
- [RL course Part 4: Model-Free Learning](https://www.dailydoseofds.com/rl-course-part-4/) — Monte Carlo, TD learning, SARSA and Q-learning. (not read: fetch limit)
- [RL course Part 5: Function Approximation](https://www.dailydoseofds.com/rl-course-part-5/) — Parameterised value functions for large state spaces. (not read: fetch limit)
- [RL course Part 6: Introduction to Deep RL and DQN](https://www.dailydoseofds.com/rl-course-part-6/) — Neural Q-learning with replay and target networks. (not read: fetch limit)
- [RL course Part 7: Policy Gradients, REINFORCE, and Actor-Critic](https://www.dailydoseofds.com/rl-course-part-7/) — Learning the policy directly, with a critic to reduce variance. (not read: fetch limit)
- [RL course Part 8: Proximal Policy Optimization](https://www.dailydoseofds.com/rl-course-part-8/) — PPO's clipped objective for stable updates. (not read: fetch limit)

### Temporal knowledge graphs

- [Graphiti on GitHub](https://github.com/getzep/graphiti) — Zep's open-source framework for building temporally aware, schema-guided knowledge graphs for agent memory. (not read: fetch limit)
- Standard KG vs schema-guided KG walkthrough with code (Daily Dose of Data Science) — The earlier hands-on post comparing the two pipelines; the email link is a tracking redirect. (not read: failed)

## Packages and tools

- [Unsloth](https://github.com/unslothai/unsloth) — Fast, memory-efficient fine-tuning library used for the hands-on GRPO run. · area: ai-llm
- [Graphiti](https://github.com/getzep/graphiti) — Temporal knowledge graph framework with typed entities, contradiction handling and validity windows. · area: ai-llm
- [Pydantic](https://github.com/pydantic/pydantic) — Python data validation library used to define Graphiti's memory schema. · area: data-validation

## Worth learning next

- How to write reward functions (verifiers) for code tasks, e.g. running unit tests as the reward.
- Bi-temporal data modelling (valid time vs recorded time) in Postgres, which is the same idea Graphiti applies to agent memory.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/verifiable-rewards-and-grpo-in-rl
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f15c28edc7660c)
