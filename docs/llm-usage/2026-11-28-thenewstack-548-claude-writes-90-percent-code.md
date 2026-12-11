---
title: "Claude writes 90% of its team's code"
source: "The New Stack"
date: 2026-11-28
topic: llm-usage
tags: [coding-agents, code-review, ai-assisted-development, streaming]
link: ""
---

## Summary

The New Stack weekly update #548 centres on verifying AI-written code: how the Claude Code team lets the model write and review about 90% of its code while relying on automated checks rather than humans reviewing every change, and what reviewers should read if they stop reading most agent code. Other items compare a cheaper OpenAI model against Claude Opus on accuracy, cost and speed, discuss duplicated real-time state across Flink and Redis, AI SRE investigation workspaces, and a CNCF finding on AI adoption among cloud-native developers.

## Key takeaways

- When agents write most of the code, the engineering effort shifts to automated verification (tests, checks, gates) rather than line-by-line human review.
- Reviewers of agent-written code should focus on intent, interfaces, tests and risk areas instead of reading every diff.
- Model choice is a cost/latency/accuracy trade-off: a slightly less accurate model at under a fifth of the cost and half the time can be the better buy for many workloads.
- Real-time stacks often hold overlapping state in both a stream processor and a cache; the copy costs CPU, network hops and freshness, though it is sometimes justified.
- CNCF reports ~21.2M cloud-native developers, with about 75% using AI coding tools versus 55% of other developers.

## Worth learning next

- Building verification gates (contract tests, property tests, CI policies) that make agent-written Node.js changes safe to merge.
- Running a small internal eval to compare models on your own coding tasks by cost, latency and accuracy.
