---
title: "Loop Engineering, Clearly Explained!"
source: "Daily Dose of Data Science"
date: 2026-06-24
topic: llm-usage
tags: [agent-loop, context-engineering, agent-harness, agent-tools, agent-evals, idempotency]
link: "https://blog.dailydoseofds.com/p/loop-engineering-clearly-explained"
gmail_thread: "19ef723ef0e6a876"
---

## Summary

Every agent framework runs the same tiny loop: send context to the model, run any tool calls, append results,
repeat until the model answers without a tool call. Because that loop is a commodity, the real engineering has moved
outward: prompt, context, harness and loop engineering, each wrapping the previous layer. The post walks through
four places loops break (premature stopping, context rot, tool design, self-grading) and a step-by-step way to
build up to an unattended loop.

## Key takeaways

- The loop only stops when the model stops calling tools, so the model judges its own completion; add brakes it doesn't control: max iterations, token/money/time budgets, no-progress detection (same call, same args) and an objective completion check such as "tests pass".
- Context rot turns into a doom loop: stale tool output degrades decisions, which adds more noise. Treat context as a budget with compaction, offloading big outputs to files, and sub-agents that return only clean results.
- Fewer, non-overlapping tools beat many: if a human can't say which tool fits, neither can the agent; Vercel saw success rates rise after cutting an agent's tools.
- In a loop, write tools must be idempotent (a retried "create customer" must not double-bill) and error messages must say what to do next, because they become the next turn's input.
- Separate maker from checker: a failing test, type error or a second model with different instructions must be able to say no, otherwise the agent just agrees with itself.
- The user's job becomes three artifacts: a checkable success criterion, a loop with brakes, and a verifier.

## Links

- [The Anatomy of an Agent Harness](https://blog.dailydoseofds.com/p/the-anatomy-of-an-agent-harness) — The newsletter's earlier deep dive on harness engineering, linked for further reading; the issue links it via a redirect, so this match is by title. (not read: fetch limit)

## Packages and tools

- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent framework whose core loop matches the generic one; LangChain added middleware to detect doom loops. · area: ai-llm
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) — Agent SDK running the same model/tool loop. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Its /goal command keeps looping until a verifiable condition holds, confirmed by a separate model. · area: ai-llm
- [autoresearch](https://github.com/karpathy/autoresearch) — Karpathy's agent that edits a training script, measures, and keeps only improvements without human edits between rounds. · area: ai-llm
- [Doc Holiday](https://doc.holiday/) — Sponsor: generates changelogs and docs from merged PRs in CI. · area: devops-infra

## Worth learning next

- Designing idempotent tool endpoints (idempotency keys) for agent-facing Node.js APIs.
- Context compaction and offloading strategies for long-running agents.
- Building an automated verifier (tests, type checks, judge model) as the loop's stop condition.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/loop-engineering-clearly-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ef723ef0e6a876)
