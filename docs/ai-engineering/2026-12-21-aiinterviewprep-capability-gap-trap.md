---
title: "AI Agent Engineering Interview #75 - The Capability-Gap Trap"
source: "AI Interview Prep"
date: 2026-12-21
topic: ai-engineering
tags: [model-distillation, small-models, agent-evals, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-75"
gmail_thread: "1a297d4b9510cf9f"
---

## Summary

An interview-style question: when distilling a frontier agent into a 3B model with SFT on teacher trajectories, which is more worrying, picking the strongest available teacher or skipping trajectory verification? The free part argues the teacher choice is the bigger risk, because skipped verification is a visible, cheaply fixable data bug while a teacher far beyond the student's capability is a bug that hides behind a falling loss curve. The detailed explanation of what goes wrong and what to do instead is behind the paywall. Paid post: only the free preview is covered.

## Key takeaways

- Rank the risks: unverified trajectories are a bug you can measure and fix in an afternoon; too large a teacher-student capability gap silently trains a confidently wrong student.
- Verification is cheap rejection sampling when tasks have a verifier (unit tests, an expected output file, exact match); without one, use an LLM judge.
- Skipping verification still hurts in a specific way: agent teachers fail plausibly (for example saying "task complete" without checking), and the student learns to declare victory.
- The strongest teacher can be the worst: like a 1200-rated chess player learning only from a world champion's games, the moves are perfect but the student can't learn from them at its level.

## Links

- [AI Agent Engineering Interview #75 - The Capability-Gap Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-75) — The post itself; the free preview stops before the explanation of what happens with a too-strong teacher.

## Worth learning next

- Rejection sampling with verifiers (tests, exact match) to filter agent trajectories before fine-tuning.
- How teacher choice and on-policy distillation affect small-model agents.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-75
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a297d4b9510cf9f)
