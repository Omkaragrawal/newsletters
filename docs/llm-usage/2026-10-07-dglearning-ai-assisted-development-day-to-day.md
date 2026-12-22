---
title: "What \"AI-Assisted Development\" Actually Looks Like Day-to-Day"
source: "Cracking the Tech Interview"
date: 2026-10-07
topic: llm-usage
tags: [coding-agents, ai-workflow, code-review, debugging, testing]
link: "https://dglearning.substack.com/p/what-ai-assisted-development-actually"
gmail_thread: "1a11374e5129df09"
---

## Summary

A walk through one engineer's day on a realistic ticket (cancel a scheduled report before it runs) to show where AI actually helps: exploring the codebase, turning the ticket into constraints, planning, bounded implementation, self-review, test generation, hypothesis-driven debugging, PR write-ups and pre-ship failure analysis. The point is that code generation is only one step; the engineer still owns the requirement, the trade-offs and the evidence that it works.

## Key takeaways

- Start with an investigative prompt ("explain the current flow, list files and fields, don't modify anything") before asking for code; context gathering is the first useful AI skill.
- Hand the model the constraints you found (only PENDING -> CANCELLED, atomic transition because the worker races, reuse existing auth, touch no unrelated files); better context beats clever prompts.
- Don't let one model be author and only reviewer: it repeats its own assumptions. Review the diff yourself, then run focused AI reviews (concurrency, then auth, then compatibility).
- Decide the test cases yourself (valid/invalid transitions, idempotent cancel, other user's report, concurrent start/cancel) and let AI write them in the repo's style.
- When a test fails, ask for a diagnosis before a fix, and test one hypothesis at a time: observe, hypothesise, test, narrow, fix.
- Sort tasks by "if AI gets this wrong, how easily will I notice?": delegate freely (boilerplate), delegate with review (features, SQL, migrations), keep human-led (architecture, security boundaries, production data).
- Before shipping, you should be able to explain what the code does, why this approach, and how you know it works.

## Links

- [What "AI-Assisted Development" Actually Looks Like Day-to-Day](https://dglearning.substack.com/p/what-ai-assisted-development-actually) — The post itself; it has no outbound content links.

## Worth learning next

- Compare-and-set state transitions in SQL for job/worker races (e.g. `UPDATE ... WHERE status = 'PENDING'`).
- Writing repository context files and task briefs for coding agents in a Node.js service.

## Source

- Issue on the web: https://dglearning.substack.com/p/what-ai-assisted-development-actually
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11374e5129df09)
