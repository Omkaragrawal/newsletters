---
title: "EP213: MCP vs Skills, Clearly Explained"
source: "ByteByteGo"
date: 2026-05-02
topic: ai-engineering
tags: [mcp, agent-skills, prompt-injection, recommendation-systems, agent-security]
link: "https://blog.bytebytego.com/p/ep213-mcp-vs-skills-clearly-explained"
gmail_thread: "19de95528696ea0e"
---

## Summary

This ByteByteGo system design refresher compares MCP and Agent Skills across integration, architecture, invocation, runtime and fit; lists five stacked defences against prompt injection; and walks through how the X (Twitter) home-feed algorithm works, based on xAI's public repo. It also links a video on AI evals fundamentals.

## Key takeaways

- Use MCP to connect agents to live systems and data (a separate JSON-RPC server with typed, schema-validated tools, often its own container); use Skills to give agents reusable know-how (a folder with `SKILL.md`, scripts and references that runs in the agent's own environment with no extra infra).
- There is no single prompt-injection fix; stack model-level defences (spotlighting untrusted text in tags, instruction hierarchy) with system-level ones (least-privilege tools, human approval for sensitive actions, a planner/executor split where the tool-holding planner never sees untrusted content).
- X's feed pipeline: query hydration of your history, candidates from followed accounts (Thunder) and ML retrieval of others (Phoenix), hydration and filtering (dupes, old, blocked, muted), a Grok-based transformer predicting engagement, a weighted scorer, an author-diversity scorer, then a visibility filter.
- An author-diversity step is a cheap way to stop one source dominating any ranked list.

## Links

- Why everyone should know about AI evals: the fundamentals explained — ByteByteGo YouTube video on AI evaluation basics. (not read: failed)
- [x-algorithm repository](https://github.com/xai-org/x-algorithm) — xAI's public repo describing the X recommendation pipeline the diagram is based on. (not read: fetch limit)

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Client-server protocol connecting agents to tools and data over JSON-RPC · area: ai-llm
- [Agent Skills](https://github.com/anthropics/skills) — Folder-based skills (`SKILL.md` plus scripts) that agents load on demand · area: ai-llm

## Worth learning next

- Implement a planner/executor split for an agent that reads untrusted web or email content in a Node.js service.
- Build a two-stage candidate retrieval plus ranking pipeline, with a diversity re-ranker, for a feed or search API.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep213-mcp-vs-skills-clearly-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19de95528696ea0e)
