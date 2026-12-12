---
title: "AI Agent Engineering Interview #65 - The Proposer Prompt Trap"
source: "AI Interview Prep"
date: 2026-12-08
topic: ai-engineering
tags: [self-play, reward-hacking, evals, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-65"
gmail_thread: "1a255726ccc3dd3a"
---

## Summary

An interview-style question about proposer-solver-verifier self-improvement loops that claim "zero human input". The answer: zero labelled data is not zero human intent, because a human wrote the proposer prompt that defines what the model practises. The issue explains why that prompt is where misalignment creeps in and what to audit before adopting such a loop in a new domain. (The free part of the post, on the web and in the email, stops where it starts explaining why fuzzier domains are riskier than math and code.)

## Key takeaways

- Audit three hidden human inputs: the proposer prompt (defines the task distribution), the verifier's definition of "correct" (defines the reward), and seed context such as examples or templates (anchors what a good problem looks like).
- The proposer prompt compresses a messy goal into a short instruction, and every loop iteration amplifies its gaps: proxy objective drift, i.e. Goodhart's law compounding.
- Math and code work well because verifiers are crisp; fuzzier domains have proxies far from the real goal, so drift bites harder.
- A weak answer stops at "check verifier accuracy"; a strong one traces the objective back to the prompt that set it.

## Links

- [AI Agent Engineering Interview #65 - The Proposer Prompt Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-65) — The post itself, which cites no outside sources in its free part. It shows that self-improvement loops sold as needing no human input still encode human intent in the proposer prompt, verifier and seed examples, and stops at the point where it contrasts crisp math and code verifiers with fuzzier domains (not read: paywall)

## Worth learning next

- Designing evals that check the target behaviour directly, not just the proxy a loop optimises.
- Reward hacking patterns in agent harnesses and how to detect them in logs.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-65
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a255726ccc3dd3a)
