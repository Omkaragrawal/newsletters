---
title: "Function Approximation in RL"
source: "Daily Dose of Data Science"
date: 2026-05-25
topic: ml-fundamentals
tags: [reinforcement-learning, function-approximation, ml-fundamentals, course]
link: "https://blog.dailydoseofds.com/p/function-approximation-in-rl"
gmail_thread: "19e5bc04c1081eb8"
---

## Summary

Announcement of Part 5 of Daily Dose of Data Science's reinforcement learning course. Every method in Parts 1-4 (value functions, Bellman equations, Monte Carlo, TD, SARSA, Q-learning) stored one value per state in a table, which breaks for any realistic state space. This chapter replaces the table with a parameterised function that generalises across similar states, introduces gradient Monte Carlo and semi-gradient TD, looks at what goes wrong when function approximation meets bootstrapping and off-policy learning, and trains an agent on Mountain Car, a continuous-state control task. The email again argues RL fluency now matters because every frontier LLM uses RL in post-training (RLHF, GRPO, constitutional AI with RL).

## Key takeaways

- Tabular RL needs one entry per state, so it cannot handle continuous or huge state spaces; function approximation learns weights of a model (linear features or a neural net) that maps a state to a value and generalises to unseen states.
- Gradient Monte Carlo regresses the value function toward full-episode returns; semi-gradient TD regresses toward a bootstrapped target but ignores the target's own dependence on the weights, which is why it is only a "semi" gradient.
- Combining function approximation, bootstrapping and off-policy learning (the "deadly triad") can make learning unstable or diverge, the core problem later deep RL tricks (target networks, replay) address.
- Mountain Car is a good test: the reward only arrives at the hilltop, so the agent must learn to swing back and forth to build momentum, a long-horizon credit-assignment problem.

## Links

- [RL course Part 1: Foundations of Reinforcement Learning](https://www.dailydoseofds.com/rl-course-part-1/) — The series opener: agents, rewards and the RL framing. (not read: fetch limit)
- [RL course Part 2: Markov Decision Processes and Value Functions](https://www.dailydoseofds.com/rl-course-part-2/) — Formalises RL problems as MDPs and defines state and action values. (not read: fetch limit)
- [RL course Part 3: Bellman Equations and Dynamic Programming](https://www.dailydoseofds.com/rl-course-part-3/) — Solving MDPs when the model is known, via policy and value iteration. (not read: fetch limit)
- [RL course Part 4: Model-Free Learning in RL](https://www.dailydoseofds.com/rl-course-part-4) — MC, TD, SARSA and Q-learning with the Cliff Walking experiment. (not read: fetch limit)

## Worth learning next

- Implement semi-gradient SARSA with tile coding on Mountain Car (Gymnasium) to feel how generalisation changes learning speed.
- Read about the deadly triad and how DQN's replay buffer and target network tame it.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/function-approximation-in-rl
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e5bc04c1081eb8)
