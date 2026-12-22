---
title: "AI Agent Engineering Interview #13 - The Functional Correctness Trap"
source: "AI Interview Prep"
date: 2026-10-02
topic: ai-engineering
tags: [reinforcement-learning, reward-hacking, llm-as-judge, code-generation, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-13"
gmail_thread: "1a0f9cb934a17a59"
---

## Summary

An interview question about RL for code generation: the reward is "all tests pass", pass rates rose, but reviewers say the code is slow and over-commented. The post explains that a test-only reward scores functional correctness and nothing else, and why bolting on a readability judge brings new problems.

## Key takeaways

- Tests define "correct", not "good": runtime, memory, maintainability and security earn no reward, so RL never improves them.
- Measure what is measurable instead of asking a judge: execution timeouts, runtime against a reference solution, sandbox resource caps, and static analysis for security and maintainability.
- Gate the reward: quality bonuses count only when the tests pass, otherwise a soft, noisy judge score can be traded against the hard 0/1 correctness signal.
- A learned judge will be reward-hacked over weeks of RL; sample outputs for human review regularly, because a gamed judge does not report itself.
- Excess comments may act as the model's scratchpad; penalise comment spam, not comments, or pass rates can drop. Track non-functional metrics separately (for example NoFunEval).

## Worth learning next

- LLM-as-judge calibration and audit sampling
- Static analysis gates (ESLint, Semgrep) as cheap quality signals for AI-written code

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-13
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f9cb934a17a59)
