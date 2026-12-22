---
title: "Build an AI Software Factory with Claude Code and Codex"
source: "Daily Dose of Data Science"
date: 2026-12-22
topic: ai-engineering
tags: [software-factory, coding-agents, agent-harness, grpo, reinforcement-learning]
link: "https://blog.dailydoseofds.com/p/build-an-ai-software-factory-with"
gmail_thread: "1a29afa87b48db5c"
---

## Summary

Two parts. First, a software factory where different coding agents (Claude Code, Codex and others) plan, implement, review each other and resolve merge conflicts, built on the open-source HarnessRouter and its Unified Harness Protocol (UHP), a common interface over agent harnesses. Second, a visual walk-through of GRPO and five variants (Dr. GRPO, DAPO, GSPO, CISPO, GDPO) using a toy "capital of France" reward example.

## Key takeaways

- A common protocol over agent harnesses (sessions, tools, files, execution) lets you pick a different agent per factory step (plan, build, review) without rewriting the workflow.
- GRPO uses the group's mean reward as the baseline (no critic model) and normalises by the group's standard deviation; a group where every answer scores the same teaches nothing and can be skipped.
- Dr. GRPO fixes a length bias: averaging loss per reply's tokens means a longer wrong answer gets a smaller per-token penalty, so it uses a fixed token divisor and drops the std division.
- DAPO's dynamic sampling keeps only prompt groups that contain both right and wrong answers and refills the batch until it is full of useful comparisons.
- GSPO clips once on the geometric mean of per-token ratios for the whole reply; CISPO caps the ratio weight instead of zeroing the gradient, so tokens past the clip limit still teach.
- GDPO normalises each reward (for example correctness and JSON format) separately before summing, so a rarer success counts for more instead of all points being equal.

## Links

- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) — Open-source router that runs several coding-agent harnesses through the Unified Harness Protocol; used to build the factory from one chat message. (not read: from issue text)
- [Anatomy of an AI Software Factory](https://www.dailydoseofds.com/p/anatomy-of-an-ai-software-factory/) — Full guide to the eight components of an agent software factory and how a ticket moves from spec to merge. (not read: from issue text)

### RL series

- [RL course part 1](https://www.dailydoseofds.com/rl-course-part-1/) — Foundations, the agent-environment loop and the reward hypothesis. (not read: from issue text)
- [RL course part 2](https://www.dailydoseofds.com/rl-course-part-2/) — MDPs and value functions. (not read: from issue text)
- [RL course part 3](https://www.dailydoseofds.com/rl-course-part-3/) — Bellman equations and dynamic programming. (not read: from issue text)
- [RL course part 4](https://www.dailydoseofds.com/rl-course-part-4/) — Model-free learning, Q-learning and SARSA. (not read: from issue text)
- [RL course part 5](https://www.dailydoseofds.com/rl-course-part-5/) — Function approximation and what breaks when states can't be enumerated. (not read: from issue text)
- [RL course part 6](https://www.dailydoseofds.com/rl-course-part-6/) — Deep RL and DQN. (not read: from issue text)
- [RL course part 7](https://www.dailydoseofds.com/rl-course-part-7/) — Policy gradients and actor-critic. (not read: from issue text)
- [RL course part 8](https://www.dailydoseofds.com/rl-course-part-8/) — PPO and why it became the default for LLM post-training. (not read: from issue text)
- [RL course part 9](https://www.dailydoseofds.com/rl-course-part-9/) — RLHF, preference data and reward model training. (not read: from issue text)
- [RL course part 10](https://www.dailydoseofds.com/rl-course-part-10/) — Verifiable rewards and GRPO, the rule-based path R1 took. (not read: from issue text)
- [RL course part 11](https://www.dailydoseofds.com/rl-course-part-11) — The reward signal problem for agents. (not read: from issue text)
- [RL course part 12](https://www.dailydoseofds.com/rl-course-part-12) — Environments, trajectories and the training loop. (not read: from issue text)
- [RL course part 13](https://www.dailydoseofds.com/rl-course-part-13) — How AI teams use RL in production, including Cursor's five-hour checkpoint loop. (not read: from issue text)

## Packages and tools

- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) — Open-source multi-harness router implementing the Unified Harness Protocol (UHP) for coding agents. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent used for planning or implementation steps in the factory. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI coding agent used alongside Claude Code in the factory. · area: ai-llm

## Worth learning next

- Wire a plan/implement/review pipeline of two coding agents on a Node.js repo with CI as the gate, and measure how often the reviewer catches real bugs.
- GRPO-style reward design for verifiable tasks (tests pass, JSON valid) and why per-reward normalisation matters.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-an-ai-software-factory-with
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29afa87b48db5c)
