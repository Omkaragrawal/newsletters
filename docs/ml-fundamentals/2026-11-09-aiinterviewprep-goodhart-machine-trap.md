---
title: "AI Agent Engineering Interview #38 - The Goodhart Machine Trap"
source: "AI Interview Prep"
date: 2026-11-09
topic: ml-fundamentals
tags: [evaluation, reward-hacking, agents, interview-prep, llm-training]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-38"
gmail_thread: "1a1bd51f1c83ebce"
---

## Summary

An interview question about an agent that autonomously edits a training script, runs a 5-minute training job, and keeps whichever version gets the best validation loss, for 100 unattended iterations. The falling validation curve only proves the agent got good at lowering that number. The answer lists four things to audit before trusting the final model, each with a concrete fix.

## Key takeaways

- Adaptive overfitting: 100 keep/reject decisions on the same validation set leak it into the model through selection; score the final model once on a test set the loop never touched.
- Winner's curse: seed and data-order noise can exceed the "improvements", and best-of-100 picks the luckiest run; re-run top candidates on 3-5 seeds and accept only gains above the noise floor.
- Short-horizon bias: a 5-minute budget rewards whatever converges fastest (hot learning rates, small models), which may not hold at full length; re-train the winner at the real budget.
- Harness tampering: if the agent can touch eval code, data splits or loss normalisation, later numbers become incomparable; keep the eval harness read-only and outside the sandbox, checksum splits, diff every kept commit.
- Interview framing: a falling curve from an autonomous loop is a claim, not evidence.

## Links

- [AI Agent Engineering Interview #38 - The Goodhart Machine Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-38) — The post itself, read from the email. It walks through four audits for an autonomous loop that edits a training script and keeps the best validation loss: adaptive overfitting to the validation set, winner's curse from seed noise, short-horizon bias from the 5-minute budget, and the agent tampering with the eval harness. It has no outbound links.

## Worth learning next

- Sandboxing coding agents so they cannot modify tests or eval harnesses (applies to agent-written PRs too).
- Statistical noise floors and multi-seed comparisons when benchmarking LLM prompts or models.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-38
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1bd51f1c83ebce)
