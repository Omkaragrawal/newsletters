---
title: "Markov Decision Processes and Value Functions in RL"
source: "Daily Dose of Data Science"
date: 2026-05-03
topic: ml-fundamentals
tags: [reinforcement-learning, markov-decision-process, value-functions, rlhf]
link: "https://blog.dailydoseofds.com/p/markov-decision-processes-and-value"
gmail_thread: "19deee92a376a841"
---

## Summary

A short issue announcing Part 2 of Daily Dose of Data Science's hands-on reinforcement learning course. Part 2 introduces the formal language RL algorithms are built on: the Markov property, the MDP as a 5-tuple, episodic versus continuing tasks, returns and discounting with worked numbers, the reward hypothesis and reward hacking, deterministic and stochastic policies, state-value functions, and a from-scratch Monte Carlo policy evaluation on a 4x4 gridworld. The issue argues RL matters to engineers because every recent frontier LLM uses it in post-training and agentic systems are RL problems at heart.

## Key takeaways

- An MDP is the 5-tuple (states, actions, transition probabilities, rewards, discount factor); the Markov property (the next state depends only on the current state and action) is what makes RL tractable.
- Discounting turns an infinite stream of rewards into a finite return and encodes how much the agent prefers reward now over later.
- The reward hypothesis has limits: optimising a proxy reward invites reward hacking, which is the same failure mode seen in RLHF-trained LLMs.
- Monte Carlo policy evaluation estimates a state's value by averaging returns from many sampled episodes, with no model of the environment needed.
- Pre-training gives an LLM knowledge while RL post-training (RLHF for ChatGPT, GRPO for DeepSeek-R1, constitutional AI with RL for Claude) shapes its behaviour.

## Links

- [RL course, Part 2: MDPs and value functions](https://www.dailydoseofds.com/rl-course-part-2/) — The full lesson on the Markov property, MDPs, returns, policies, value functions and a gridworld Monte Carlo implementation. (not read: fetch limit)
- [RL course, Part 1](https://www.dailydoseofds.com/rl-course-part-1/) — The opening lesson on the agent-environment loop, exploration versus exploitation and multi-armed bandits. (not read: fetch limit)

## Worth learning next

- Bellman equations and how dynamic programming (policy and value iteration) builds on state-value functions.
- How GRPO and PPO post-training relate to the policy and value concepts here, for understanding why LLMs behave as they do.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/markov-decision-processes-and-value
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19deee92a376a841)
