---
title: "Bellman Equations and Dynamic Programming in RL"
source: "Daily Dose of Data Science"
date: 2026-05-11
topic: ml-fundamentals
tags: [reinforcement-learning, bellman-equations, dynamic-programming, value-functions]
link: "https://blog.dailydoseofds.com/p/bellman-equations-and-dynamic-programming"
gmail_thread: "19e13d73ca906fd5"
---

## Summary

A short issue announcing Part 3 of Daily Dose of Data Science's hands-on reinforcement learning course. Part 2 defined MDPs and value functions; Part 3 covers the equations and algorithms that compute those values: the Bellman expectation and optimality equations and the dynamic programming methods built on them (iterative policy evaluation, policy improvement, policy iteration and value iteration), with code. The issue repeats the case for engineers learning RL: the post-training methods behind recent LLMs and every multi-step agent are RL problems.

## Key takeaways

- The Bellman expectation equation writes a state's value under a policy as the immediate reward plus the discounted value of the next states, which turns policy evaluation into a set of solvable recursive equations.
- The Bellman optimality equation replaces the average over actions with a max, defining the best achievable value and so the optimal policy.
- Dynamic programming needs a known model of the environment: policy iteration alternates evaluation and greedy improvement, while value iteration folds both into repeated optimality updates.
- RL differs from supervised learning: no labelled data, the agent creates its own data by acting, consequences are delayed, and exploration is part of learning.
- RLHF, GRPO, DPO and constitutional AI are all applications of these RL ideas, so understanding policies and value functions makes LLM post-training papers readable.

## Links

- [RL course Part 3: Bellman Equations and Dynamic Programming](https://www.dailydoseofds.com/rl-course-part-3/) — This chapter: Bellman equations, policy evaluation and improvement, policy and value iteration with implementations. (not read: fetch limit)
- [RL course Part 2: Markov Decision Processes and Value Functions](https://www.dailydoseofds.com/rl-course-part-2/) — The previous lesson on the MDP framework and value functions. (not read: fetch limit)
- [RL course Part 1: Foundations of Reinforcement Learning](https://www.dailydoseofds.com/rl-course-part-1/) — The opener on the agent-environment loop, exploration versus exploitation and multi-armed bandits. (not read: fetch limit)
- [MLOps/LLMOps crash course](https://www.dailydoseofds.com/mlops-crash-course-part-1/) — The earlier course whose format this series follows. (not read: fetch limit)

## Worth learning next

- Model-free methods (Monte Carlo, TD learning, Q-learning) for when the environment model isn't known, the next part of the series.
- How PPO and GRPO in LLM post-training map onto policy improvement.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/bellman-equations-and-dynamic-programming
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e13d73ca906fd5)
