---
title: "How AI Agent Guardrails Actually Work"
source: "The Coding Gopher"
date: 2026-12-19
topic: ai-engineering
tags: [guardrails, agent-security, agent-permissions, audit-log, saga, mcp]
link: "https://thecodinggopher.substack.com/p/how-ai-agent-guardrails-actually-work"
gmail_thread: "1a28f40b97ef51b1"
---

## Summary

An EY survey found 99% of organisations had an AI agent issue or near miss in a year, but only 6% have monitoring, detection and recovery wired together across their agents. The post argues guardrails for agents must sit on tool calls, not on text, and builds a monitor, detect, contain, recover, learn loop: a guard in front of every tool, actions classed by how hard they are to undo, rule-based detectors that auto-pause an agent, and a saga-style undo journal. A roughly 60-line Python guard is run against a prompt-injected "clean up old invoices" job, followed by detection rules, MCP annotation caveats, an audit-log schema, failure modes and a checklist.

## Key takeaways

- Classify every tool by undo-ability, not by how confident the agent sounds: reads run freely; reversible writes run after saving their undo; compensatable actions (refunds, cancellations) run under limits with a counter-action ready; irreversible ones (sent email, public post, wire) wait for a human.
- Route every tool call through one guard the agent can't bypass, checking in order: is the agent paused, is the tool in this agent's allow list, is it irreversible (hold for approval), is it under the rate limit for destructive calls.
- Contain first, page second: a detector that only alerts lets the agent make hundreds more calls; auto-pause the one agent, then roll back its journaled actions newest first (a saga's compensations), keeping legitimate actions from before the anomaly.
- Each tool returns its own undo closure at write time, because only then does it know the old value; store the journal outside the agent process (a DB table), tag calls with a task id, and make compensations idempotent since recovery can crash too.
- Cheap detection rules catch most incident shapes: bursts of destructive calls per agent, first-ever use of a tool, new egress domains (exfiltration after prompt injection), canary records nobody legitimate reads, and identical calls repeated (stuck loops). Run them log-only for a week, then switch good ones to auto-pause.
- MCP tool annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`) are hints and untrusted unless the server is trusted; use them to seed your own policy table, never as enforcement.
- The guard, not the agent, writes the audit line (agent, owner, on-behalf-of, task id, tool, args, action class, decision, undo id, result), and a write with no undo handle is itself an alert. Avoid approval fatigue by gating only irreversible and over-limit actions.

## Links

- [How AI Agent Guardrails Actually Work](https://thecodinggopher.substack.com/p/how-ai-agent-guardrails-actually-work) — The post itself, with the guard code, its real output and the checklist; the email body carries the whole walkthrough. (not read: from issue text)
- EY survey of 1,754 senior leaders on agentic AI (published Dec 3) — Source of the 99% near-miss and 6% chain-of-control figures, self-reported; linked only through a tracked redirect. (not read: from issue text)
- Agent identity (earlier Coding Gopher post) — Background on giving each agent an identity so the guard knows who is calling; linked only through a tracked redirect. (not read: from issue text)
- MCP blog post on tool annotations — States that annotations are hints and must be treated as untrusted unless from a trusted server; linked only through a tracked redirect. (not read: from issue text)

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Protocol whose tool annotations can seed, but not enforce, action classes. · area: ai-llm

## Worth learning next

- Build the guard as Node.js middleware in front of an agent's tool calls: allow list, action classes, a sliding-window detector and an undo journal in Postgres.
- The saga pattern and compensating transactions, applied to multi-step agent runs and to ordinary distributed workflows.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-ai-agent-guardrails-actually-work
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28f40b97ef51b1)
