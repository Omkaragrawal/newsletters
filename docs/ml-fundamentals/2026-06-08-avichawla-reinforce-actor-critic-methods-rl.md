---
title: "REINFORCE and Actor-critic Methods in RL"
source: "Daily Dose of Data Science"
date: 2026-06-08
topic: ml-fundamentals
tags: [reinforcement-learning, policy-gradients, actor-critic, rlhf, course]
link: "https://blog.dailydoseofds.com/p/reinforce-and-actor-critic-methods"
gmail_thread: "19ea3c081b2b332b"
---

## Summary

Announcement of Part 7 of Daily Dose of Data Science's reinforcement learning course, the chapter that moves from value-based methods to learning the policy directly. It covers the log-derivative trick, the REINFORCE algorithm and its high-variance problem, the advantage function, the actor-critic architecture and generalized advantage estimation (GAE), then explains how LLMs are tuned with RL, with a hands-on CartPole comparison of REINFORCE and actor-critic training curves. The email argues that PPO, GRPO, RLHF and DPO all rest on these policy-gradient pieces, so knowing them helps debug reward hacking, instability and mode collapse.

## Key takeaways

- Policy-gradient methods learn the action-choosing function itself instead of scoring actions with a value function and picking the best.
- The log-derivative trick turns the gradient of expected reward into an expectation you can estimate from sampled trajectories, which is what REINFORCE does.
- Plain REINFORCE has high variance; subtracting a baseline and using the advantage (how much better an action is than average) cuts it without adding bias.
- Actor-critic pairs a policy (actor) with a learned value function (critic) that supplies the baseline; GAE tunes the bias-variance trade-off of the advantage estimate.
- PPO, GRPO and RLHF are built from these parts, so problems like reward hacking or training collapse are easier to reason about with this foundation than by tuning hyperparameters blindly.

## Links

- [RL course Part 7: Policy Gradients: REINFORCE and Actor-Critic](https://www.dailydoseofds.com/rl-course-part-7/) — This chapter: log-derivative trick, REINFORCE, variance and baselines, advantage, actor-critic, GAE, RL for LLMs and a CartPole comparison. (not read: fetch limit)
- [RL course Part 1: Foundations of Reinforcement Learning](https://www.dailydoseofds.com/rl-course-part-1/) — The series opener on agents, rewards and the RL framing. (not read: fetch limit)
- [RL course Part 2: Markov Decision Processes and Value Functions](https://www.dailydoseofds.com/rl-course-part-2/) — Formalises RL problems as MDPs and defines state and action values. (not read: fetch limit)
- [RL course Part 3: Bellman Equations and Dynamic Programming](https://www.dailydoseofds.com/rl-course-part-3/) — Solving MDPs with a known model via policy and value iteration. (not read: fetch limit)
- [RL course Part 4: Model-Free Learning in RL](https://www.dailydoseofds.com/rl-course-part-4) — Monte Carlo, TD learning, SARSA and Q-learning. (not read: fetch limit)
- [RL course Part 5: Function Approximation in RL](https://www.dailydoseofds.com/rl-course-part-5/) — Replacing value tables with features and approximators, and where linear methods hit a ceiling. (not read: fetch limit)
- [RL course Part 6: Introduction to Deep RL and DQN](https://www.dailydoseofds.com/rl-course-part-6/) — Neural Q-learning with replay buffers and target networks. (not read: fetch limit)

## Worth learning next

- Derive the REINFORCE gradient once by hand, then read how PPO's clipped objective and GRPO's group baseline modify it.
- Train REINFORCE with and without a baseline on CartPole to see the variance gap.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/reinforce-and-actor-critic-methods
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ea3c081b2b332b)
