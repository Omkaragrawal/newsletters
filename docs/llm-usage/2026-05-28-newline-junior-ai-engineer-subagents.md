---
title: "I hired a junior AI engineer for $20 a month"
source: "newline"
date: 2026-05-28
topic: llm-usage
tags: [claude-code, subagents, coding-agents, parallel-agents]
link: ""
gmail_thread: "19e6ef265b303452"
---

## Summary

A short newline email on running Claude Code as a "tech lead" session that dispatches subagents in parallel, one per slice of a ticket. The author describes having 20 sessions working on separate tickets at once and gives a worked prompt that splits a "share button" feature into API route, React component and analytics event subagents, then runs the test suite. It explains why this works (each subagent gets a fresh context window and works in separate files) and where it breaks (overlapping work, quota burn). The second half promotes newline's course and an in-person Miami event.

## Key takeaways

- Subagents work because each gets its own fresh context window for a small slice, which keeps it focused and cheap; the main session only collects results.
- The real skill is writing tickets that genuinely split: two agents editing the same component produce merge conflicts you resolve by hand.
- Each subagent consumes subscription quota at the same rate as the main session, so 10 in parallel burn usage 10x faster; worth it only for real work.
- Start with a CLAUDE.md in the repo root holding what a new teammate needs on day one: build command, conventions, what not to touch.
- Watch for the subagent that confidently ships the wrong abstraction; reviewing and knowing when to throw work away is the remaining human job.

## Worth learning next

- Practise splitting a backend ticket (route, service, test, migration) into independent slices and dispatching them as parallel subagents.
- Read Claude Code's subagent docs to see how to scope tools and context per subagent.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e6ef265b303452)
