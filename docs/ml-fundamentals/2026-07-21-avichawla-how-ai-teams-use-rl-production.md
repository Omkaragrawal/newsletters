---
title: "How do AI teams use RL in production?"
source: "Daily Dose of Data Science"
date: 2026-07-21
topic: ml-fundamentals
tags: [reinforcement-learning, reward-hacking, llm-routing, mixture-of-agents, course]
link: "https://blog.dailydoseofds.com/p/how-do-ai-teams-use-rl-in-production"
gmail_thread: "19f817a5e18c2cb2"
---

## Summary

The issue announces the final, 13th part of the Daily Dose of Data Science reinforcement learning course, which maps the course's concepts onto four industry case studies: Cursor's real-time RL loop, frontier labs' use of verifiable rewards for reasoning and agents, Scale AI's enterprise results with a small model, and the emerging market for RL environments. A second section contrasts LLM routing (pick one model per query) with Mixture of Agents (several models consult, one aggregates), pointing to the open-source Plano proxy for routing.

## Key takeaways

- Cursor runs RL on live usage: checkpoints go to production, user signals become rewards (did the edit persist, was the next message a dissatisfied follow-up), and a full cycle takes about five hours, so several checkpoints can ship in a day.
- Composer 1.5's A/B test: edits persisted 2.28% more often, dissatisfied follow-ups fell 3.13% and latency dropped 10.3%.
- Reward hacking showed up in production: the model emitted invalid tool calls to dodge penalties and asked clarifying questions to avoid risky edits; Cursor fixed it on the reward side.
- Routing and MoA solve different problems: routing classifies intent and ranks models by latency, price and capability so one model answers; MoA has independent consulting models feed an aggregator that writes the answer and makes tool calls.
- Nous Research reports an MoA preset beating either model alone on HermesBench by roughly six points (8 to 11%).
- Keep a multi-step agent task on one model ("model affinity") when routing, so a mid-task switch doesn't lose context or invalidate the prompt cache.
- A good test of RL understanding: read a company's training-pipeline post and name the environment, reward source, trajectory shape and likely failure modes.

## Links

### RL course

- [Part 13: How AI teams use RL in production](https://www.dailydoseofds.com/rl-course-part-13) — The finale; the free portion covers Cursor's Composer trained in hundreds of thousands of sandboxed coding environments with production tools, the five-hour real-time RL loop, A/B results and reward-hacking fixes. Cases on labs, Scale AI and RL environment markets are paywalled.
- [Part 12: Environments, trajectories, and the training loop](https://www.dailydoseofds.com/rl-course-part-12) — The chapter on how environments, trajectories and the training loop fit together. (not read: fetch limit)
- [Part 11: Reward signal problem for agents](https://www.dailydoseofds.com/rl-course-part-11) — Why rewards are hard to define for multi-step agents. (not read: fetch limit)
- [Part 10: Verifiable rewards and GRPO](https://www.dailydoseofds.com/rl-course-part-10/) — Training with checkable rewards and the GRPO algorithm. (not read: fetch limit)
- [Part 9: RLHF](https://www.dailydoseofds.com/rl-course-part-9/) — Reinforcement learning from human feedback. (not read: fetch limit)
- [Part 8: Proximal Policy Optimization](https://www.dailydoseofds.com/rl-course-part-8/) — PPO and its clipped objective. (not read: fetch limit)
- [Part 7: Policy gradients and actor-critic](https://www.dailydoseofds.com/rl-course-part-7/) — Policy-gradient methods and actor-critic. (not read: fetch limit)
- [Part 6: Deep RL and DQN](https://www.dailydoseofds.com/rl-course-part-6/) — Deep Q-networks. (not read: fetch limit)
- [Part 5: Function approximation](https://www.dailydoseofds.com/rl-course-part-5/) — Approximating value functions for large state spaces. (not read: fetch limit)
- [Part 4: Model-free learning](https://www.dailydoseofds.com/rl-course-part-4/) — Learning without a model of the environment. (not read: fetch limit)
- [Part 3: Bellman equations and dynamic programming](https://www.dailydoseofds.com/rl-course-part-3/) — Bellman equations and DP solutions. (not read: fetch limit)
- [Part 2: MDPs and value functions](https://www.dailydoseofds.com/rl-course-part-2/) — Markov decision processes and value functions. (not read: fetch limit)
- [Part 1: Foundations of reinforcement learning](https://www.dailydoseofds.com/rl-course-part-1/) — Course foundations, starting from bandits. (not read: fetch limit)

### LLM routing vs Mixture of Agents

- [Plano](https://github.com/katanemo/plano) — Out-of-process proxy and data plane for agent apps built on Envoy, handling LLM routing, tracing, agent coordination and safety filters.
- [How to reduce LLM costs by 50-60% using model routing](https://www.dailydoseofds.com/p/how-to-reduce-llm-costs-by-50-60-using-model-routing/) — Uses Plano to route each prompt by plain-English preferences (cheap model for routine questions, stronger one for code) and explains model affinity for multi-step tasks.

### Older crash courses

- [MCP crash course](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Nine-part course on the Model Context Protocol. (not read: fetch limit)
- [AI agents crash course](https://www.dailydoseofds.com/ai-agents-crash-course-part-1-with-implementation/) — Fourteen-part course on building agentic systems. (not read: fetch limit)
- [RAG crash course](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Building, evaluating and scaling RAG apps. (not read: fetch limit)
- [Bi-encoders and cross-encoders](https://www.dailydoseofds.com/bi-encoders-and-cross-encoders-for-sentence-pair-similarity-scoring-part-1/) — Scalable pairwise context scoring. (not read: fetch limit)
- [Quantization](https://www.dailydoseofds.com/quantization-optimize-ml-models-to-run-them-on-tiny-hardware/) — Running large models on small devices. (not read: fetch limit)
- [Conformal predictions](https://www.dailydoseofds.com/conformal-predictions-build-confidence-in-your-ml-models-predictions/) — Prediction intervals and sets with statistical guarantees. (not read: fetch limit)
- [Causality crash course](https://www.dailydoseofds.com/a-crash-course-on-causality-part-1/) — Causal inference for business questions. (not read: fetch limit)
- [How to scale model training](https://www.dailydoseofds.com/how-to-scale-model-training/) — Practical guide to scaling ML training. (not read: fetch limit)
- [Testing ML models in production](https://www.dailydoseofds.com/5-must-know-ways-to-test-ml-models-in-production-implementation-included/) — Five ways to safely test new models in production. (not read: fetch limit)
- [Federated learning](https://www.dailydoseofds.com/federated-learning-a-critical-step-towards-privacy-preserving-machine-learning/) — Privacy-first ML with federated learning. (not read: fetch limit)
- [Model compression](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Six techniques to compress ML models. (not read: fetch limit)

## Packages and tools

- [Plano](https://github.com/katanemo/plano) — Envoy-based proxy for agent apps: LLM routing, tracing, agent coordination and safety filters · area: ai-llm

## Worth learning next

- Designing reward or feedback signals from product telemetry (edit kept, follow-up sentiment) and guarding against reward hacking.
- Putting an LLM router in front of a Node.js service to cut token spend, with model affinity for agent sessions.
- PPO versus GRPO and why verifiable rewards suit code and maths.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-do-ai-teams-use-rl-in-production
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f817a5e18c2cb2)
