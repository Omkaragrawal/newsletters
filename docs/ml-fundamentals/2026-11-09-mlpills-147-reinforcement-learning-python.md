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

- [Spinning Up: Key Concepts in RL](https://spinningup.openai.com/en/latest/spinningup/rl_intro.html) — OpenAI's introductory RL page, which the issue cites for the loop of agent, environment, state, action and reward and for the basic vocabulary of the field. (not read: failed)
- [Poole and Mackworth on discounted rewards](https://www.cs.ubc.ca/~poole/aibook/2e/html2e/ArtInt2e.Ch9.S5.html) — A section of the open textbook Artificial Intelligence: Foundations of Computational Agents that the issue uses as the reference for discounted return, where later rewards count for less. (not read: failed)
- [Poole and Mackworth on exploration](https://www.cs.ubc.ca/~poole/aibook/2e/html2e/ArtInt2e.Ch12.S5.html) — The textbook section the issue points to for the epsilon-greedy strategy of mostly taking the best known action and sometimes trying a random one. (not read: failed)
- [Poole and Mackworth on Q-learning](https://www.cs.ubc.ca/~poole/aibook/2e/html2e/ArtInt2e.Ch12.S4.html) — The textbook section the issue gives as the derivation of the Q-learning update rule it works through numerically. (not read: failed)
- [Gymnasium Env API](https://gymnasium.farama.org/api/env/) — Reference docs for the standard environment interface; the issue suggests it as the next step after a hand-built grid and links it where it separates terminated episodes from truncated ones. (not read: failed)
- [Spinning Up: Kinds of RL Algorithms](https://spinningup.openai.com/en/latest/spinningup/rl_intro2.html) — OpenAI's overview of RL algorithm families, cited by the issue when it contrasts model-free and model-based methods. (not read: failed)
- [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) — The InstructGPT paper, which the issue uses to explain RLHF: demonstrations, human rankings of outputs, a reward model and RL fine-tuning. (not read: failed)
- [Concrete Problems in AI Safety](https://arxiv.org/abs/1606.06565) — The paper the issue cites for reward hacking, negative side effects and safe exploration, as a warning that rewards are only proxies. (not read: failed)

## Packages and tools

- [NumPy](https://numpy.org/) — Array library and the only dependency of the issue's grid-world Q-learning example · area: utilities
- [Gymnasium](https://gymnasium.farama.org/) — Standard Python API and collection of RL environments, suggested as the next step beyond a hand-built environment · area: ai-llm

## Worth learning next
- Implement the grid-world Q-learning agent yourself in a few lines of NumPy or JavaScript and change the rewards to see behaviour shift.
- Read about reward hacking and how it relates to evaluating LLM agents with automated scorers.

## Source

- Issue on the web: https://mlpills.substack.com/p/issue-147-reinforcement-learning
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c1174b6de4cb9)
