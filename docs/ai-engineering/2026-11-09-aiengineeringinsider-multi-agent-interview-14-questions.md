---
title: "Multi-Agent Systems Interview Prep: 14 Questions and How Senior Engineers Answer Them"
source: "AI Engineering Insider"
date: 2026-11-09
topic: ai-engineering
tags: [multi-agent, interview-prep, ai-agents, evals, prompt-injection]
link: "https://aiengineeringinsider.substack.com/p/multi-agent-systems-interview-prep"
---

## Summary
The post prepares engineers for multi-agent questions in AI interviews, built on one framing: a multi-agent system is a distributed system with non-deterministic components that talk in natural language. It gives 14 questions with suggested answers across architecture, reliability, cost, safety and evaluation, then walks through designing a multi-agent research assistant serving 50k cited reports a day with tenant isolation. It ends with the five mistakes that cost candidates the most and a prep plan for one, four or twelve weeks.

## Key takeaways
- Justify multiple agents by a concrete benefit: parallel subtasks, context larger than one window, different permissions or tools, or different owning teams; otherwise prefer one agent.
- Use a supervisor when results must be merged and a handoff when one specialist should own the conversation; cap handoffs to avoid ping-pong.
- Route with code whenever a rule is deterministic, and give each shared-state field exactly one writer.
- Prevent loops with step and token budgets, hashing repeated tool calls and an explicit "finish" tool; return partial results with a status instead of failing silently.
- Make tools idempotent so retries never double-send, and have workers return statuses like done, partial, failed or needs input.
- Treat every tool result and agent message as data, not instructions; carry the user's identity and permissions through each delegation.
- Evaluate at outcome, trajectory and component levels, starting from 20-50 real tasks run several times each.

## Worth learning next
- Build a small supervisor-worker agent in Node.js with budgets, idempotent tools and OpenTelemetry traces, then write a 20-task eval set for it.
- Back the agent workflow with a durable job queue (Kafka or a workflow engine) so runs can checkpoint and resume after failures.
