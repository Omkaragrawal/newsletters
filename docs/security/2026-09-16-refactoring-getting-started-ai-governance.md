---
title: "Getting started with AI governance"
source: "Refactoring"
date: 2026-09-16
topic: security
tags: [governance, agent-security, mcp, least-privilege, ai-adoption]
link: "https://refactoring.fm/p/getting-started-with-ai-governance"
gmail_thread: "1a0aa5688ca11e25"
---

## Summary

Most agent setups are ungoverned: nobody knows what an agent can touch, who connected it or what customer data can leave. The essay argues that clear governance speeds up AI adoption rather than slowing it (like a fenced playground where children explore more), and lays out what to govern from first principles: people, agents and clients, data and tools, and actions. The section on AI working with a subset of human trust is behind the paywall (free preview only).

## Key takeaways

- Without clear rules people either freeze and use AI far less than they could, or go underground with personal tools and copy-paste company data; both are worse than explicit boundaries.
- A cited Google Cloud survey found agentic adoption of 46% with full governance, 25% with partial and 12% with governance still in development (correlation, not proof).
- Govern four things: people (who may use which AI client or gateway by role), agents and clients (which AI surfaces are approved), data and tools (which folders, channels, databases and MCP servers an agent can see or call) and actions (read, write, delete, open a PR, message a customer).
- Start with governance for people; AI permissions should be a subset of the human's, so human access rules must exist first.
- Strict guardrails on coding agents (guides, gates and guards) are what let you hand agents bigger tasks safely.

## Links

- [Getting started with AI governance](https://refactoring.fm/p/getting-started-with-ai-governance) — The full essay, written with an MCP gateway vendor as partner; links to the playground study, the Google Cloud survey and the author's guardrails piece were tracking links and are omitted. (not read: from issue text)

## Worth learning next

- Running an MCP gateway with per-role tool allowlists and audit logs
- Mapping agent permissions to existing IAM roles (least privilege for service accounts)
- Data-loss controls for what agents can send outside the company

## Source

- Issue on the web: https://refactoring.fm/p/getting-started-with-ai-governance
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0aa5688ca11e25)
