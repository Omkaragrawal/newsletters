---
title: "AI Agent Engineering Interview #18 - The Harness Overfitting Trap"
source: "AI Interview Prep"
date: 2026-10-07
topic: ai-engineering
tags: [coding-agents, fine-tuning, agent-evals, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-18"
gmail_thread: "1a115361d9cc2cca"
---

## Summary

An interview scenario: an agent fine-tuned on 50K trajectories from one agent harness collapses when a customer runs it in a different harness on the same task. The answer is that SFT learns the recorded trajectory, including the harness's tool syntax, action space, observation format and habits, so the fix belongs in the training data rather than the prompt.

## Key takeaways

- SFT copies every assistant action in the recording, so the model also learns one harness's tool-call schema, file-edit primitives, observation format (truncation, HTML vs accessibility tree) and context conventions.
- It collapses rather than degrading because of teacher forcing: training only graded actions on Harness A prefixes, so the first unfamiliar observation pushes it off-distribution and errors compound.
- Collect trajectories across several harnesses so the model can separate the task from the conventions.
- Store data harness-neutral (e.g. the Agent Data Protocol interlingua) and render out per harness: N+M converters instead of N x M.
- Evaluate in harnesses you didn't train on, read published scores carefully (some are best-of across harnesses), and match the serving chat template exactly, since template drift is the same bug at token level.

## Links

- [AI Agent Engineering Interview #18](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-18) — The post itself; it names the Agent Data Protocol but has no outbound links.

## Worth learning next

- How agent harnesses (Claude Code, Codex, OpenHands-style tools) differ in tool schemas and observations.
- Building cross-harness evals for an internal agent before fine-tuning it.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-18
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a115361d9cc2cca)
