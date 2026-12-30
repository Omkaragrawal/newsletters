---
title: "AI Agent Engineering Interview #76 - The GRPO Free-Lunch Trap"
source: "AI Interview Prep"
date: 2026-12-24
topic: ml-fundamentals
tags: [grpo, ppo, reinforcement-learning, ai-agents, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-76"
gmail_thread: "1a2a70581176fce7"
---

## Summary

An interview-style question on why switching an 8B tool-using agent from PPO to GRPO fixes GPU memory and what it costs instead. The answer: GRPO drops the trained critic (value model) and its optimizer state by grading a group of rollouts for the same task against each other, but that moves the cost into G times more agent episodes and a coarser, noisier learning signal. It ends with the practices that keep every group informative.

## Key takeaways

- GRPO does not remove cost, it moves it: dropping the critic frees about 128 GB of training state on an 8B model (Adam in mixed precision is about 16 bytes per parameter), but every task now needs G full agent rollouts, each with its own sandbox and tool calls, and each step waits for the slowest one.
- The group-relative advantage is (reward minus group mean) divided by group std, so no value model and no GAE pass are needed.
- Zero-variance groups are wasted spend: if all G rollouts pass or all fail, std is 0, advantage is 0 and the gradient is 0. On hard tasks early in training most groups can be dead.
- Credit assignment gets coarse: one score per trajectory is applied to every token, so 30 good tool calls and one fatal one are all penalised together.
- Dividing by a small std amplifies noise, so a flaky tool, a network timeout or a noisy LLM judge turns into a large advantage and the agent learns that a timeout was its fault.
- Fixes: keep tasks where the pass rate is strictly between 0 and 1 and resample dead groups, warm-start with SFT, give partial credit (for example share of unit tests passed), exclude infra failures instead of scoring them 0, and run rollout workers separately from the trainer.

## Worth learning next

- PPO basics (policy, critic, reference model, KL penalty, GAE) to read RL fine-tuning papers with confidence.
- Reward design for agent RL: partial credit and separating infrastructure errors from task failures, the same idea as classifying retryable errors in a backend job system.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-76
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a70581176fce7)
