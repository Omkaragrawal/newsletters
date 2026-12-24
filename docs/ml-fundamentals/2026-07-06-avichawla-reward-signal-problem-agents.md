---
title: "The Reward Signal Problem for Agents"
source: "Daily Dose of Data Science"
date: 2026-07-06
topic: ml-fundamentals
tags: [reinforcement-learning, grpo, llm-as-judge, reward-modeling, agents, course]
link: "https://blog.dailydoseofds.com/p/the-reward-signal-problem-for-agents"
gmail_thread: "19f37de465c3d7d8"
---

## Summary

Announcement of Part 11 of Daily Dose of Data Science's reinforcement learning course, on what it calls the hardest open problem in agentic RL: where the reward comes from when there is no answer key. GRPO needs a score for every response; math and code have verifiers, but RAG, support, summarisation and other free-form agent tasks don't. The chapter covers why GRPO doesn't care where rewards come from, verifiable versus non-verifiable tasks, why hand-written reward functions break, Constitutional AI and universal verifiers, LLM-as-a-judge as the main answer and its known biases, plus a hands-on judge scorer for a RAG task. A sponsored second half walks through AWS's Strands Agents SDK, including an MCP-powered agent that renders 3Blue1Brown-style Manim videos and deployment on Bedrock AgentCore.

## Key takeaways

- The bottleneck in training agents with RL is the reward signal, not the optimiser: GRPO, PPO and DPO all work once you have a usable score.
- For non-verifiable tasks, a capable judge model scores the responses in each group relative to one another, and GRPO turns those scores into advantages; strong judges agree with human preferences over 80% of the time, about the rate two humans agree.
- Hand-written reward functions break on free-form output; know the judge's biases (and when not to use one) before trusting it as a training signal.
- Model-driven agent loops (Strands): define the model, the tools and the task, and let the model decide which tool to call and when to stop, instead of hard-coding decision trees and retry paths.

## Links

- [RL course Part 11: The reward signal problem for agents](https://www.dailydoseofds.com/rl-course-part-11) — This chapter: verifiable vs non-verifiable tasks, Constitutional AI, universal verifiers, LLM-as-a-judge, judge biases and a judge scorer for RAG mapped into GRPO signals. (not read: fetch limit)
- [RL course Part 10: Verifiable rewards and GRPO](https://www.dailydoseofds.com/rl-course-part-10/) — The previous chapter on group-relative policy optimisation with programmatic verifiers. (not read: fetch limit)
- [RL course Part 1: Foundations of Reinforcement Learning](https://www.dailydoseofds.com/rl-course-part-1/) — The series opener; Parts 2 to 9 cover MDPs, Bellman equations, model-free learning, function approximation, DQN, policy gradients, PPO and RLHF. (not read: fetch limit)

## Packages and tools

- [Strands Agents](https://github.com/strands-agents/sdk-python) — AWS's open-source SDK for model-driven agent loops and harnesses, with MCP tool support. · area: ai-llm
- [Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-sessions.md) — Serverless runtime for deploying agents built with Strands, LangGraph, CrewAI and others. · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — Runs the local model used in the Strands walkthrough. · area: ai-llm
- [Manim](https://github.com/ManimCommunity/manim) — Python animation engine the MCP tool runs to render math videos. · area: utilities

## Worth learning next

- Build a small LLM-as-judge scorer for one of your own RAG or support flows and check its agreement against a few hand-labelled examples.
- Read up on GRPO's group-relative advantages to see why relative judge scores are enough.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-reward-signal-problem-for-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f37de465c3d7d8)
