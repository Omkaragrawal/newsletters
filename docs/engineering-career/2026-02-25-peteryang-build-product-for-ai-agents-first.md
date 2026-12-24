---
title: "Why You Need to Build Your Product for AI Agents First"
source: "Peter Yang (Behind the Craft)"
date: 2026-02-25
topic: engineering-career
tags: [ai-product, api-design, mcp, agent-skills, ai-agents]
link: "https://creatoreconomy.so/p/why-you-need-to-build-your-product-for-ai-agents-first"
gmail_thread: "19c9559df83b079f"
---

## Summary

Peter Yang argues that many products must now be designed for AI agents first and humans second, because people increasingly reach products through Claude, ChatGPT or a personal agent instead of the app's UI. He gives a simple model of how APIs, skills and MCP servers fit together, then starts a five-step, priority-ordered plan in which an MCP server is the last step, not the first. The email cuts off after the first two steps (the rest, plus the sections on human oversight and what to do this week, is paywalled).

## Key takeaways

- Kitchen analogy: APIs are the tools (endpoints that act on your product), skills are recipes (plain-text instructions loaded into context on how to use them), and MCP servers are the fully equipped kitchen (API connection, auth and tool definitions bundled into one server).
- Skills give precise control and keep context lean but you must write auth and call logic yourself; MCP servers are plug-and-play but too many of them bloat the context window. Best setup: an MCP for access plus a skill for how to use it in your workflow.
- Step 1 is a mindset shift: don't force users through your website or app, because many will interact only through an agent.
- Step 2: every product capability needs an equivalent, documented API; many products have polished UIs on top of incomplete or undocumented APIs, which blocks agents.
- Shipping an MCP server alone is not "agent-first"; it should come after full API coverage.
- Example of agent-first building: OpenClaw's creator had built dozens of small agent-friendly CLI tools that later combined into OpenClaw, rather than 40 "failed projects".

## Links

- [Peter Steinberger on GitHub](https://github.com/steipete) — The OpenClaw founder's GitHub history, cited for the many agent-oriented CLI tools he built before OpenClaw. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Personal AI agent the author texts for finance, task and meeting updates instead of opening each app. · area: ai-llm
- [Granola](https://www.granola.ai) — Meeting notes app whose MCP server exposes meeting context to agents (the issue's sponsor). · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent the author uses alongside OpenClaw. · area: ai-llm

## Worth learning next

- Audit a backend service you own: can every user-facing action be done through a documented API an agent could call?
- Write one skill that teaches an agent how to use an existing MCP server for a specific workflow, and compare context usage with loading several MCPs.

## Source

- Issue on the web: https://creatoreconomy.so/p/why-you-need-to-build-your-product-for-ai-agents-first
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c9559df83b079f)
