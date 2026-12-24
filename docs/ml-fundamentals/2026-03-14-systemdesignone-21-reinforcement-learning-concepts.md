---
title: "21 Reinforcement Learning (RL) Concepts Explained Simply"
source: "The System Design Newsletter (Neo Kim)"
date: 2026-03-14
topic: ml-fundamentals
tags: [reinforcement-learning, ml-basics, llm-training, agents]
link: "https://newsletter.systemdesign.one/p/what-is-reinforcement-learning"
gmail_thread: "19cec4b467aa17c7"
---

## Summary

Issue #130, by guest author Ashish Bamania, promises 21 reinforcement learning concepts in plain language with no maths, framed around why RL is back in the mainstream (robots, game-playing AIs and the post-training of the LLMs people use daily). The free part defines RL and the first four building blocks (agent, environment, state, and the lead-in to action), using a deer foraging in a forest and then an LLM agent as running examples. The remaining concepts are behind the paywall. Free preview only.

## Key takeaways

- RL is the third family of machine learning beside supervised and unsupervised learning: an agent improves at a task in an environment through trial and error, guided by rewards and penalties rather than labelled answers.
- For an LLM agent, the "environment" is everything outside the model: user input, system prompt, the tools and APIs it can call, their results and error messages, and the context (documents, history, files).
- The environment does three jobs: it is affected by the agent's action, it updates (or keeps) its state, and it returns a reward or punishment the agent uses to adjust its next action.
- A state is the snapshot the agent can see at a moment and decide from; for an LLM that is exactly the context available at that step, which is why context engineering shapes agent behaviour.

## Links

- [21 Reinforcement Learning (RL) Concepts Explained Simply](https://newsletter.systemdesign.one/p/what-is-reinforcement-learning) — The article itself; the free part explains RL, agent, environment and state, and the other concepts (actions, rewards, policies and so on) are paywalled. (not read: fetch limit)

## Worth learning next

- The rest of the RL vocabulary (action, reward, policy, value function, exploration vs exploitation) and how RLHF and RL with verifiable rewards use it to post-train LLMs.
- Viewing a tool-calling agent as an RL loop: what counts as state and reward when you design evals for an agent you build in Node.js.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/what-is-reinforcement-learning
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cec4b467aa17c7)
