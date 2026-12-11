---
title: "Issue #147 - Reinforcement Learning Explained with a Practical Python Example"
source: "Machine Learning Pills"
date: 2026-11-09
topic: ml-fundamentals
tags: [reinforcement-learning, q-learning, rlhf, reward-design]
link: "https://mlpills.substack.com/p/issue-147-reinforcement-learning"
---

## Summary
This issue introduces reinforcement learning through a robot crossing a small grid room. It explains the agent-environment loop, discounted returns, the credit assignment problem, exploration versus exploitation with epsilon-greedy, and the Q-learning update with a worked numeric example. It then connects tabular RL to deep RL and to RLHF in language models, and closes with advice on reward design and on deciding whether a problem really needs RL. The full Python code is for paid subscribers, but the explanation and results are in the free part.

## Key takeaways
- RL learns from experiences (state, action, reward, next state) rather than labelled correct answers.
- The discount factor gamma sets how much future rewards count, letting an agent accept small penalties for a larger later reward.
- Epsilon-greedy exploration starts high and decays; exploration is turned off when evaluating a learned policy.
- The Q-learning update moves Q(s, a) toward reward + gamma * best next value by learning rate alpha, with zero future value at terminal states.
- Distinguish true termination from a step-cap truncation, since truncated transitions keep their future value.
- RLHF fine-tunes language models with a reward model learned from human rankings; using tools in a chat is not the same as RL training.
- Rewards are proxies that can be gamed (for example, closing tickets fast without solving them), so test for strategies that score well but behave badly.

## Worth learning next
- Implement the grid-world Q-learning agent yourself in a few lines of NumPy or JavaScript and change the rewards to see behaviour shift.
- Read about reward hacking and how it relates to evaluating LLM agents with automated scorers.
