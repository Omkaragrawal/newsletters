---
title: "AI Agent Engineering Interview #19 - The Rejection Sampling Trap"
source: "AI Interview Prep"
date: 2026-10-08
topic: ai-engineering
tags: [reinforcement-learning, coding-agents, fine-tuning, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-19"
gmail_thread: "1a11bf7793272edb"
---

## Summary

An interview scenario: a lead wants to skip RL and just sample rollouts, keep the ones that pass tests, fine-tune and repeat (ReST-EM). The answer: with binary rewards this already is policy gradient (offline REINFORCE) but without a baseline, which is a fine first step and has a predictable ceiling that advantage-based methods like GRPO break through.

## Key takeaways

- Run the filter-and-fine-tune loop first when rewards are binary and verifiable, the base model already solves a fair share of tasks, and you want to reuse your SFT stack.
- Ceiling A: failures carry zero weight, so the model is never told what not to do.
- Ceiling B: no sense of difficulty, so a lucky 1-in-16 success counts the same as a trivial 16-in-16 one, and easy problems flood the data.
- Ceiling C: the growing dataset trained for several epochs fits old policies, shrinking diversity and exploration. Ceiling D: 9/10 tests passed scores the same as 0/10.
- Advantage = reward minus a baseline (in GRPO, the group's mean reward): rare failures on easy tasks get pushed down hard, rare successes on hard tasks pushed up, trivial successes get about zero.
- Switch to on-policy GRPO when pass rate plateaus, pass@k starts dropping, or failures become your most informative data.

## Links

- [AI Agent Engineering Interview #19](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-19) — The post itself; it has no outbound links.

## Worth learning next

- GRPO and REINFORCE baselines explained from first principles.
- Partial-credit reward design (per-test scores) for coding-agent training and evals.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-19
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11bf7793272edb)
