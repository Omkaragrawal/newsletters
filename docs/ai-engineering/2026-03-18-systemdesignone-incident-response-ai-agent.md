---
title: "I struggled with AI agents until I built an incident response agent"
source: "System Design One"
date: 2026-03-18
topic: ai-engineering
tags: [ai-agents, incident-response, mcp, agent-skills, agents-md, human-in-the-loop]
link: "https://newsletter.systemdesign.one/p/how-do-ai-agents-work"
gmail_thread: "19d0186eed7f35dd"
---

## Summary

A guest post by Fran Soto, an Amazon engineer, on building a real agent step by step, using an incident response agent as the running example. It separates workflows (fixed scripts), LLMs (good advice, no hands) and agents (a model plus tools plus the judgement to recover from the unexpected), and argues that non-determinism is useful where you need to adapt to failures nobody planned for. The core is a 10-step path from doing the work by hand to a fleet of scheduled, event-triggered agents, followed by practical lessons and a clear stance on keeping humans accountable for production changes.

## Key takeaways

- Evolve an agent in stages and only move on after several real tickets at each stage: (1) do it manually and write the runbook, (2) prompt an LLM with copy-pasted logs, (3) give it MCP tools so it fetches alarms and logs itself, (4) add Agent Skills, (5) add memory, (6) chain skills with an Agent SOP, (7) declare the agent and its dependencies, (8) run it on a loop, (9) trigger it from events or cron in production, (10) split into specialised sub-agents under an orchestrator.
- Agent Skills (a Markdown guide plus small scripts, loaded only when needed) beat letting the model write log queries from scratch: a query-building skill with the real field names cuts hallucinated fields and keeps context small.
- Agent SOPs are Markdown procedures written with RFC 2119 keywords (MUST, SHOULD, MAY) so one command like "investigate JIRA-1234" runs the whole sequence; Amazon uses them in Kiro and Strands, and they work as skills in Cursor and Claude Code.
- Long-term memory can live in plain files (AGENTS.md plus pointed-to folders) so the agent sees past incidents and fixes; short-term memory is just the conversation history resent each call.
- Production wiring: a PagerDuty webhook can trigger the agent in Lambda, a cron job can produce periodic reports, and results go to Slack; sub-agents can coordinate through a shared filesystem before reaching for agent-to-agent protocols.
- Keep the agent read-only at first (alarms, metrics, logs) and "push the human to the right": let it triage and propose a fix or PR, but a person approves changes, because accountability stays with people.
- Practical lessons: automate only frequent tasks so you have enough examples, watch the agent live instead of switching tabs, run loops in tmux, and log all agent output for observability.

## Links

- [Introducing Strands Agent SOPs: natural language workflows for AI agents](https://aws.amazon.com/blogs/opensource/introducing-strands-agent-sops-natural-language-workflows-for-ai-agents) — AWS's description of Agent SOPs, the RFC 2119 style Markdown procedures the post builds on. Not linked in the issue; added as the reference for the term. (not read: fetch limit)

The issue's other links point to the sponsor and to the guest author's newsletter and are left out.

## Packages and tools

- [Strands Agents SOPs](https://pypi.org/project/strands-agents-sops/) — Natural-language step-by-step procedures for agents, with RFC 2119 requirement levels · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Protocol that gives the agent tools to read alarms, metrics and logs · area: ai-llm
- [tmux](https://github.com/tmux/tmux) — Terminal multiplexer used to keep agent loops running after disconnects · area: cli-terminal

## Worth learning next

- Write a read-only incident triage skill for a Node.js service: one script that builds CloudWatch Logs Insights queries from a template with your real log fields.
- Wire a PagerDuty or CloudWatch alarm to a Lambda that runs the agent and posts a summary to Slack, with no write permissions.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/how-do-ai-agents-work
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d0186eed7f35dd)
