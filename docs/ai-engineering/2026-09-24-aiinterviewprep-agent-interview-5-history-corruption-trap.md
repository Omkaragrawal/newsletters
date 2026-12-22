---
title: "AI Agent Engineering Interview #5 - The History Corruption Trap"
source: "AI Interview Prep"
date: 2026-09-24
topic: ai-engineering
tags: [ai-agents, tool-calling, idempotency, crash-recovery, interviews]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-5"
gmail_thread: "1a0d2b0ab640734a"
---

## Summary

An interview scenario: a long-running agent crashes, and on resume the API rejects the saved history. The cause is an orphaned tool call: the assistant message with a tool_use was saved, but the process died before its tool_result was written. The answer treats agent history as a transaction log, with atomic commits, repair on resume and idempotent side effects.

## Key takeaways

- Never persist a tool_use without its tool_result: commit the call and result together (or use a write-ahead log and reconcile on startup), because the API requires every tool call ID to be answered by a matching result in the next message.
- Retries do not help; the same incomplete history is rejected every time.
- On resume, repair an orphan by injecting a synthetic tool_result with is_error: true ("execution interrupted, outcome unknown") so the model checks real state before acting again.
- Make side-effecting tools idempotent, using the tool call ID as the idempotency key, so a replay cannot issue a refund or charge twice.
- With parallel tool calls, all results must come back together; one missing ID invalidates the whole request.

## Links

- [AI Agent Engineering Interview #5](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-5) — The post (not read: from issue text).

## Packages and tools

None named.

## Worth learning next

- Add crash-safe persistence and orphan repair to an agent loop, and idempotency keys to its write tools.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-5
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d2b0ab640734a)
