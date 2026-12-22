---
title: "AI Agent Engineering Interview #7 - The A Priori Skill Trap"
source: "AI Interview Prep"
date: 2026-09-26
topic: ai-engineering
tags: [agent-skills, context-engineering, interview-prep, agent-evals]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-7"
gmail_thread: "1a0dc574ec294f72"
---

## Summary

An interview question on why letting an agent write its own skills from a task description can make it worse, and what skills should be built from instead. The answer: a skill written before doing the task adds no new information, only the model's assumptions reformatted as a SKILL.md, while costing context. Skills should be induced from verified real runs and proven with an A/B test.

## Key takeaways

- A skill is compressed experience, not compressed intent: build it from past trajectories (skill induction into text workflows or code functions), not from the prompt.
- A priori skills hurt in four ways: no information gain, confident over-specification that later agents follow literally, a context tax because every skill description sits in the system prompt, and they miss the unknowns you only learn by doing (a search box that ORs terms, a form field that silently resets).
- Gate storage on verification: keep skills only from runs a judge or executed test confirms succeeded, or you memorise mistakes.
- Distil failures into short strategies ("use a specific query, raise the page size") instead of storing raw failed traces.
- Feed outcome signals back (for a review skill, which comments humans actually accepted) and ablate: run with and without the skill.
- Keep a human in the loop: the agent proposes from evidence, the human edits for intent.

## Links

- [AI Agent Engineering Interview #7](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-7) — The post itself; no other links.

## Worth learning next

- Writing Claude Code skills from real session transcripts and measuring them with a before/after eval.
- Trace storage and retrieval for agent memory in a Node.js backend.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-7
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0dc574ec294f72)
