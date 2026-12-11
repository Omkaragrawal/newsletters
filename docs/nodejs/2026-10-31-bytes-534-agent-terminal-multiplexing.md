---
title: "Bytes: The masculine urge to multiplex everything"
source: "Bytes"
date: 2026-10-31
topic: nodejs
tags: [bytes, javascript, coding-agents, databases]
link: "https://bytes.dev/archives/534"
---

## Summary

Bytes #534 leads with Rex, a new terminal multiplexer in public beta, built on libghostty with a client/server model. It lets scripts and AI agents read output from one terminal session and send input to another. A sponsored section explains why database timestamps can mislead queue workers. The rest is a round-up of links: using agents to shrink Next.js bundles, a fast JavaScript HTML parser, a guide to React internals, the token cost of front-end frameworks, and agent version control built on CRDTs.

## Key takeaways

- A multiplexer joins several streams into one channel. Rex's named sessions can be controlled by commands and APIs, so one coding agent can send prompts to and approve commands in another.
- Sessions keep running on the host after you disconnect, so you can pick up the same work from another device. It also shows program progress and "blocked" states so you can see which terminal needs attention.
- A transaction's timestamp can stay fixed while wall-clock time moves on, and a transaction that starts first can commit last.
- So a worker that advances a cursor by creation time can skip rows that commit later. Use commit-ordered sequences or overlap windows for polling queues.
- Other links: a JavaScript HTML parser said to be 3–6x faster with source offsets and CSS selectors, research on which front-end frameworks cost the most tokens for AI agents, and hierarchical byte-level networks as an alternative to tokens.

## Worth learning next

- Building reliable polling workers in Node.js over PostgreSQL: why `created_at` cursors skip rows, and using `FOR UPDATE SKIP LOCKED` or an outbox table instead.
- Change data capture (Debezium to Kafka) as a commit-ordered alternative to timestamp polling.
- Orchestrating several coding agents from scripts (tmux-style session control) in a local dev workflow.
