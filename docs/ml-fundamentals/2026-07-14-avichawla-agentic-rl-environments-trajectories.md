---
title: "Agentic RL: Environments, Trajectories, and the Training Loop"
source: "Daily Dose of Data Science"
date: 2026-07-14
topic: ml-fundamentals
tags: [reinforcement-learning, agents, llm-as-judge, grpo, course, agent-skills]
link: "https://blog.dailydoseofds.com/p/agentic-rl-environments-trajectories"
gmail_thread: "19f5d2675489a587"
---

## Summary

Announcement of Part 12 of Daily Dose of Data Science's reinforcement learning course, which turns the earlier chapters (GRPO, verifiable rewards, LLM-as-a-judge) into a full training loop for an agent that takes several tool-using steps. It defines what an RL environment means when the agent is an LLM with tools, treats the multi-step trajectory as the unit of training, contrasts outcome scoring with process-informed scoring, introduces RULER as a packaged judge, and discusses credit assignment over long episodes. The hands-on part trains a 3B model to answer database questions purely through tool calls on a free Colab GPU with ART and RULER. A second section explains skill bundles in the Hermes agent.

## Key takeaways

- Prompt engineering alone can't reward wanted behaviour and penalise unwanted behaviour across thousands of rollouts; RL on trajectories can, which is the case for training agents rather than only prompting them.
- The training object for an agent is the whole trajectory (every tool call and observation in an episode), scored and fed back in a rollout-score-update cycle.
- Environments range from ones the agent changes (state-changing worlds) to static ones it only reads; scoring can look only at the final outcome or also at the process that got there.
- RULER acts as a ready-made LLM judge with prefix deduplication, so the reward needs little hand-written code (the SQL demo uses only a one-line correctness bonus on top).
- Long-horizon episodes raise the credit assignment problem: a single end score says little about which step helped or hurt.
- Hermes skill bundles group several skills under one slash command in a YAML file; missing skills are skipped rather than failing, bundles win name collisions, and they load as a fresh user message so the prompt cache is not invalidated. Teams can share them by symlinking a Git repo into the bundle folder.

## Links

- [RL course Part 12: Environments, trajectories and the training loop](https://www.dailydoseofds.com/rl-course-part-12) — This chapter: RL environments for LLM agents, trajectories, outcome vs process scoring, RULER, credit assignment and a hands-on SQL agent trained with ART on Colab. (not read: fetch limit)
- [RL course Part 11: The reward signal problem for agents](https://www.dailydoseofds.com/rl-course-part-11) — The previous chapter on where rewards come from when tasks have no answer key. (not read: fetch limit)
- [RL course Part 1: Foundations of Reinforcement Learning](https://www.dailydoseofds.com/rl-course-part-1/) — The series opener; Parts 2 to 10 cover MDPs, Bellman equations, model-free learning, function approximation, DQN, policy gradients, PPO, RLHF and GRPO. (not read: fetch limit)
- [Hermes Agent Masterclass](https://www.dailydoseofds.com/p/hermes-agent-masterclass/) — The publication's deep dive on Hermes agent: self-evolving skills, three-tier memory, GEPA optimisation and running several specialised agents. (not read: fetch limit)

## Packages and tools

- [ART](https://github.com/OpenPipe/ART) — OpenPipe's Agent Reinforcement Trainer for training multi-step LLM agents with GRPO; used for the SQL agent demo. · area: ai-llm
- [RULER](https://github.com/OpenPipe/ART) — ART's packaged LLM-as-judge reward function with prefix deduplication. · area: ai-llm
- [Hermes Agent](https://hermes-agent.nousresearch.com/) — Nous Research's open-source agent; skill bundles group skills under one command. · area: ai-llm

## Worth learning next

- Run the ART + RULER SQL-agent notebook end to end and inspect a few scored trajectories.
- Credit assignment in long-horizon RL: step-level (process) rewards versus a single outcome reward.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/agentic-rl-environments-trajectories
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f5d2675489a587)
