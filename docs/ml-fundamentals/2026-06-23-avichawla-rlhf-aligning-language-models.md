---
title: "RLHF: Aligning Language Models with Human Feedback"
source: "Daily Dose of Data Science"
date: 2026-06-23
topic: ml-fundamentals
tags: [reinforcement-learning, rlhf, alignment, reward-modeling, dpo, course]
link: "https://blog.dailydoseofds.com/p/rlhf-aligning-language-models-with"
gmail_thread: "19ef18c0aacef32d"
---

## Summary

Announcement of Part 9 of Daily Dose of Data Science's reinforcement learning course, the chapter where the series' building blocks (value functions, policy gradients, actor-critic, PPO) come together in the pipeline used to align chat models. It covers why instruction fine-tuning alone falls short, turning human comparisons into a reward signal, training a reward model, the four-model RLHF setup, keeping the policy from drifting, reward hacking and over-optimisation, a hands-on reward-model exercise, DPO as a simpler alternative, and when verifiable rewards beat learned ones. The email itself is a short pitch; the chapter holds the detail.

## Key takeaways

- The three stages do different jobs: pre-training gives knowledge, supervised fine-tuning teaches the conversation format, and RLHF turns a text completer into something that follows instructions and avoids harmful output.
- RLHF learns a reward model from human preference comparisons (which of two answers is better) rather than absolute scores, then optimises the policy against it with PPO.
- The classic setup runs four models at once: the policy being trained, a frozen reference copy, the reward model and a value (critic) model; a penalty against the reference keeps the policy from drifting.
- Optimising hard against a learned reward invites reward hacking, which shows up as sycophancy, length bias and over-optimisation.
- DPO skips the separate reward model and RL loop by optimising directly on preference pairs; verifiable rewards (tests, exact answers) work better where correctness can be checked.

## Links

- [RL course Part 9: RLHF](https://www.dailydoseofds.com/rl-course-part-9/) — This chapter: preference data, reward model training, the four-model PPO setup, drift control, reward hacking, DPO and verifiable rewards. (not read: fetch limit)
- [RL course Part 1: Foundations of Reinforcement Learning](https://www.dailydoseofds.com/rl-course-part-1/) — The series opener on agents, rewards and the RL framing. (not read: fetch limit)
- [RL course Part 2: Markov Decision Processes and Value Functions](https://www.dailydoseofds.com/rl-course-part-2/) — Formalises RL problems as MDPs and defines state and action values. (not read: fetch limit)
- [RL course Part 3: Bellman Equations and Dynamic Programming](https://www.dailydoseofds.com/rl-course-part-3/) — Solving MDPs with a known model via policy and value iteration. (not read: fetch limit)
- [RL course Part 4: Model-Free Learning](https://www.dailydoseofds.com/rl-course-part-4/) — Monte Carlo, TD learning, SARSA and Q-learning. (not read: fetch limit)
- [RL course Part 5: Function Approximation](https://www.dailydoseofds.com/rl-course-part-5/) — Replacing value tables with parameterised functions to scale to large state spaces. (not read: fetch limit)
- [RL course Part 6: Introduction to Deep RL and DQN](https://www.dailydoseofds.com/rl-course-part-6/) — Neural Q-learning made stable with experience replay and target networks. (not read: fetch limit)
- [RL course Part 7: Policy Gradients, REINFORCE, and Actor-Critic](https://www.dailydoseofds.com/rl-course-part-7/) — Learning the policy directly, and adding a critic to cut variance. (not read: fetch limit)
- [RL course Part 8: Proximal Policy Optimization](https://www.dailydoseofds.com/rl-course-part-8/) — PPO's clipped objective for stable policy updates, the optimiser RLHF builds on. (not read: fetch limit)

## Worth learning next

- Train a small reward model on preference pairs, then compare a PPO run against DPO on the same data.
- Spot reward hacking in your own LLM features: length bias and sycophancy in LLM-as-judge evals.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/rlhf-aligning-language-models-with
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ef18c0aacef32d)
