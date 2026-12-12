---
title: "Issue #147 - Reinforcement Learning Explained with a Practical Python Example"
source: "Machine Learning Pills"
date: 2026-11-09
topic: ml-fundamentals
tags: [reinforcement-learning, q-learning, rlhf, reward-design]
link: "https://mlpills.substack.com/p/issue-147-reinforcement-learning"
gmail_thread: "1a1c1174b6de4cb9"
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

## Links

- [Spinning Up: Key Concepts in RL](https://spinningup.openai.com/en/latest/spinningup/rl_intro.html) — Part 1 of OpenAI's Spinning Up introduction, defining the core RL vocabulary of agent, environment, observations, actions and rewards, then policies, trajectories and return, value and advantage functions, Bellman equations and the MDP formalism.
- [Poole and Mackworth on discounted rewards](https://www.cs.ubc.ca/~poole/aibook/2e/html2e/ArtInt2e.Ch9.S5.html) — A section of Poole and Mackworth's AI textbook on Markov decision processes and their partially observable form, comparing total, average and discounted reward and adopting discounted reward, with a party-or-relax example and a grid-world robot.
- [Poole and Mackworth on exploration](https://www.cs.ubc.ca/~poole/aibook/2e/html2e/ArtInt2e.Ch12.S5.html) — The textbook section on balancing exploration and exploitation in Q-learning, covering epsilon-greedy choice, soft-max selection with a temperature parameter and optimistic initial Q-values, along with their drawbacks.
- [Poole and Mackworth on Q-learning](https://www.cs.ubc.ca/~poole/aibook/2e/html2e/ArtInt2e.Ch12.S4.html) — The textbook section on Q-learning, showing how an agent learns a table of action values from experience with a temporal-difference update and acts while learning, with a two-state healthy-or-sick worked example and notes on step size and convergence.
- [Gymnasium Env API](https://gymnasium.farama.org/api/env/) — Gymnasium's API reference for the Env base class, covering step(), reset(), render() and close(), attributes such as action_space and observation_space, seeding, return formats and creating environments with make() and make_vec().
- [Spinning Up: Kinds of RL Algorithms](https://spinningup.openai.com/en/latest/spinningup/rl_intro2.html) — Part 2 of OpenAI's Spinning Up, a taxonomy of deep RL algorithms by whether they use a model and what they learn, contrasting policy optimisation with Q-learning, placing hybrids like DDPG and SAC between them and surveying model-based approaches such as AlphaZero-style expert iteration.
- [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) — The 2022 InstructGPT paper from OpenAI, which fine-tunes GPT-3 on human demonstrations and then applies reinforcement learning from human rankings, finding people preferred a 1.3B-parameter InstructGPT over the 175B GPT-3 and that it was more truthful and less toxic.
- [Concrete Problems in AI Safety](https://arxiv.org/abs/1606.06565) — The 2016 paper by Amodei, Olah and colleagues setting out five practical ML safety problems: negative side effects, reward hacking, scalable supervision, safe exploration and robustness to distribution shift, with research directions for each.

## Packages and tools

- [NumPy](https://numpy.org/) — Array library and the only dependency of the issue's grid-world Q-learning example · area: utilities
- [Gymnasium](https://gymnasium.farama.org/) — Standard Python API and collection of RL environments, suggested as the next step beyond a hand-built environment · area: ai-llm

## Worth learning next
- Implement the grid-world Q-learning agent yourself in a few lines of NumPy or JavaScript and change the rewards to see behaviour shift.
- Read about reward hacking and how it relates to evaluating LLM agents with automated scorers.

## Source

- Issue on the web: https://mlpills.substack.com/p/issue-147-reinforcement-learning
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c1174b6de4cb9)
