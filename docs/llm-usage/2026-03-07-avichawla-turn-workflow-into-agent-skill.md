---
title: "[Hands-on] Turn Any Workflow Into an Agent's Skill"
source: "Daily Dose of Data Science"
date: 2026-03-07
topic: llm-usage
tags: [agent-skills, mcp, workflow-automation, agent-observability, claude]
link: "https://blog.dailydoseofds.com/p/hands-on-turn-any-workflow-into-an"
gmail_thread: "19cc4e30837d7cbb"
---

## Summary

A short hands-on issue built around a 13-minute video. The main demo builds a YC job finder as a visual workflow in Sim, deploys it as an MCP server and connects it to Claude Desktop, so the agent can find matching roles and draft personalised emails to recruiters. The point is that any process you can break into steps can be packaged as a tool an MCP-capable agent calls. A second item announces an Opik plugin that adds observability to OpenClaw agents.

## Key takeaways

- If a process can be written down as discrete steps, it can be built as a workflow and exposed to an agent as one MCP tool, instead of hoping the agent improvises the steps each time.
- Deploying the workflow as an MCP server keeps it agent-agnostic: Claude Desktop is used here, but any MCP client can call it.
- Sim is Apache 2.0 open source with drag-and-drop building, Docker and on-prem deployment and local LLM support, so the workflow doesn't have to live on a hosted platform.
- Agent observability is moving into the agent runtime: the Opik plugin for OpenClaw (`openclaw plugins install @opik/opik-openclaw`) traces trajectories and lets you evaluate individual skills.

## Links

The issue's links are email tracking redirects; the targets below are the projects it names.

- [Sim on GitHub](https://github.com/simstudioai/sim) — Repository for Sim, the open-source visual builder used to create and deploy the job-finder workflow as an MCP server. (not read: fetch limit)
- [Opik on GitHub](https://github.com/comet-ml/opik) — Comet's open-source LLM observability and evaluation platform, whose new OpenClaw plugin traces agent runs and evaluates skills. (not read: fetch limit)

## Packages and tools

- [Sim](https://github.com/simstudioai/sim) — Open-source (Apache 2.0) drag-and-drop builder for agent workflows; runs in Docker or on-prem, supports local LLMs and deploys workflows as MCP servers. · area: ai-llm
- [@opik/opik-openclaw](https://www.npmjs.com/package/@opik/opik-openclaw) — Opik plugin that adds tracing, debugging and skill evaluation to OpenClaw agents. · area: observability
- [Opik](https://github.com/comet-ml/opik) — Open-source LLM tracing, evaluation and monitoring platform. · area: observability
- [OpenClaw](https://openclaw.ai) — Open-source personal agent runtime the Opik plugin targets. · area: ai-llm
- [Firecrawl](https://www.firecrawl.dev/) — Web search and scraping API used as the workflow's search step. · area: ai-llm
- [Claude Desktop](https://claude.ai/download) — Desktop Claude app used as the MCP client that calls the workflow. · area: ai-llm

## Worth learning next

- Wrap one repeatable backend task (for example a webhook replay or a report) as an MCP tool and call it from an agent.
- Trace an agent's tool calls with an observability tool to see where trajectories go wrong.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hands-on-turn-any-workflow-into-an
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cc4e30837d7cbb)
