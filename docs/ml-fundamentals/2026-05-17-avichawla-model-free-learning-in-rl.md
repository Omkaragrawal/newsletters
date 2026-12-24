---
title: "Model-Free Learning in RL"
source: "Daily Dose of Data Science"
date: 2026-05-17
topic: ml-fundamentals
tags: [reinforcement-learning, q-learning, ml-fundamentals, course]
link: "https://blog.dailydoseofds.com/p/model-free-learning-in-rl"
gmail_thread: "19e37b5e5d0f73a5"
---

## Summary

Announcement of Part 4 of Daily Dose of Data Science's reinforcement learning course. Earlier parts covered MDPs, value functions, Bellman equations and dynamic programming, all of which assume you know the environment's transition probabilities; this part drops that assumption and covers learning purely from interaction. Topics: Monte Carlo prediction and control, the limits of MC that led to temporal-difference (TD) learning, the bias-variance trade-off between MC and DP-style bootstrapping, SARSA, Q-learning and maximisation bias, plus a SARSA vs Q-learning experiment on the Cliff Walking gridworld with code. The email argues RL matters now because LLM post-training (for example GRPO) and multi-step agents are sequential decision problems.

## Key takeaways

- Model-free RL learns from sampled experience instead of a known transition model: Monte Carlo waits for full episode returns (unbiased, high variance), while TD bootstraps from current value estimates (lower variance, some bias).
- SARSA is on-policy (it learns the value of the policy it actually follows, exploration included) while Q-learning is off-policy (it learns the greedy policy's value); Cliff Walking is the classic case where SARSA picks a safer path and Q-learning hugs the cliff edge.
- Taking a max over noisy value estimates overestimates values (maximisation bias), the motivation for fixes such as Double Q-learning.
- LLM post-training methods like GRPO, which sample several attempts and reinforce the better ones, are RL on sequential decisions, so RL basics now matter for understanding modern LLM training.

## Links

- [RL course Part 1: Foundations of Reinforcement Learning](https://www.dailydoseofds.com/rl-course-part-1/) — The series opener: agents, rewards and the RL framing. (not read: fetch limit)
- [RL course Part 2: Markov Decision Processes and Value Functions](https://www.dailydoseofds.com/rl-course-part-2/) — Formalises RL problems as MDPs and defines state and action values. (not read: fetch limit)
- [RL course Part 3: Bellman Equations and Dynamic Programming](https://www.dailydoseofds.com/rl-course-part-3/) — Solving MDPs when the model is known, via policy and value iteration. (not read: fetch limit)
- [RL course Part 4: Model-Free Learning in RL](https://www.dailydoseofds.com/rl-course-part-4) — This chapter: MC, TD, SARSA, Q-learning and the Cliff Walking experiment with code. (not read: fetch limit)

## Worth learning next

- Implement tabular Q-learning and SARSA on Cliff Walking yourself to see the on-policy vs off-policy difference.
- Read how GRPO-style post-training applies these ideas to LLMs.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/model-free-learning-in-rl
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e37b5e5d0f73a5)
