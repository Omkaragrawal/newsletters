---
title: "AI Agent Engineering Interview #44 - The Context Masking Trap"
source: "AI Interview Prep"
date: 2026-11-15
topic: ai-engineering
tags: [context-engineering, ai-agents, token-cost, tool-calls]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-44"
gmail_thread: "1a1dcd81810670d1"
---

## Summary

An interview-style question about agents that mask old tool outputs to save tokens and then keep re-running the same expensive tool calls. The answer is that masking is fine; the problem is leaving an empty placeholder that tells the model nothing. The emailed version is a preview that covers the diagnosis and the first part of the fix before the paywall.

## Key takeaways

- A bare "[tool output omitted]" placeholder is a tombstone: the model knows a call happened but not what it returned, so it rationally calls the tool again.
- This "trajectory elongation" shrinks each prompt but adds steps, so cost per task stays flat or rises; measure cost per task, not tokens per call.
- Summarising outputs with another LLM or raising the context budget does not address the root cause.
- Replace tombstones with receipts: offload the full output to disk or an artifact store (e.g. logs/step_12.json) and leave a pointer the agent can fetch.
- Think of context as what the model sees (prompt, paid every turn) plus what it can fetch (storage, paid only when read).

## Links

- [AI Agent Engineering Interview #44 - The Context Masking Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-44) — The post itself; only the free preview was readable in the email. The preview explains that replacing old tool outputs with an empty placeholder makes the agent repeat expensive calls, which adds steps and keeps cost per task flat or higher, and starts the fix: offload full outputs to storage and leave a fetchable receipt. The rest of the fix is paid-only (not read: paywall)

## Worth learning next

- Context compaction strategies for long-running agents (clearing, summarising, external notes, sub-agents).
- Storing agent tool results in S3 or a database with retrievable references.
- Tracking cost per task in agent observability (OpenTelemetry traces with token counts).

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-44
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1dcd81810670d1)
