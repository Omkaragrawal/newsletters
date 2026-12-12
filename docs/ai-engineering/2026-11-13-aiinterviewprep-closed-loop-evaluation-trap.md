---
title: "AI Agent Engineering Interview #42 - The Closed-Loop Evaluation Trap"
source: "AI Interview Prep"
date: 2026-11-13
topic: ai-engineering
tags: [llm-as-judge, evals, ai-agents, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-42"
gmail_thread: "1a1d1ace4cdc6404"
---

## Summary

An interview-style breakdown of why a low acceptance rate in an agents-write, agents-review loop says nothing about quality. Selectivity measures the threshold, not whether the judge is right. It lists the failure modes of LLM-as-judge in closed loops and the checks needed before trusting such a judge.

## Key takeaways

- Correlated judge error: writer and reviewer share training data and priors, so three AI reviewers are closer to one opinion counted three times.
- Self-preference bias: LLM judges favour text that looks like their own output, rewarding fluent, novel-sounding prose over substance.
- Goodhart's law: once writers iterate against the judge, they optimise for the judge's soft spots.
- Calibrate against humans: score a held-out set with experts and measure agreement (e.g. Cohen's kappa), not acceptance rate.
- Plant known flaws (leaked test data, wrong numbers, unsupported claims) and measure the judge's recall on them.
- Ground in execution (re-run code, recompute numbers) and use a judge from a different model family, with a human making final calls.

## Links

- [AI Agent Engineering Interview #42 - The Closed-Loop Evaluation Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-42) — The post itself, read from the email. It argues that a low acceptance rate in an agents-review-agents loop measures the bar, not whether the judge is right, because writer and reviewer share blind spots, judges prefer text like their own, and writers learn to game the judge. It recommends human calibration with an agreement metric, planted-flaw recall, re-running the code, and a judge from a different model family. The issue's sponsor section is left out here.

## Worth learning next

- Building an eval harness for an LLM feature in a Node.js backend, with human-labelled calibration sets.
- Measuring inter-rater agreement for LLM judges.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-42
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d1ace4cdc6404)
