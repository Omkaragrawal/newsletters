---
title: "5 Learnings Building Canva for AI Agents"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-06-29
topic: ai-engineering
tags: [mcp, agent-experience, api-design, authentication, ai-product]
link: "https://newsletter.eng-leadership.com/p/5-learnings-building-canva-for-ai"
gmail_thread: "19f13946bcbdf84a"
---

## Summary

Gregor Ojstersek writes up a talk by Anwar Haneef (GM and Head of Ecosystem at Canva) from the Engineering Leadership LIVE event in San Francisco. Canva has moved from focusing only on its UI to building for AI agents, with an MCP server to search, create, edit and publish designs and connectors for ChatGPT and Claude. The talk frames three shifts (agents call APIs instead of browsing UIs, agents are a new distribution surface, agents pick tools on objective capability rather than looks) and gives five lessons from building Canva's agent integrations.

## Key takeaways

- MCP is only a surface: if the API underneath is poorly scoped, MCP failures are very hard to debug, because you can't tell whether the LLM, the MCP client, the MCP server or the API went wrong. A clean, deterministic API you can log and replay is what makes MCP reliable.
- Treat your MCP setup as a living product, not a one-off launch; Canva's early hosting choices became a bottleneck as usage grew.
- Agents call your service in orders and combinations you didn't plan for, and nondeterministically, so design for Agent Experience (AX) as a first-class concern, like UX.
- Make authentication and identity a first-class feature from the start; auth friction slowed every one of Canva's integrations.
- Be a domain expert, not a jack of all trades: agents pick the tool that does one thing reliably, so a clear specialty is what gets you chosen.
- Anchor product bets to observed shifts in how people and agents work, not only to today's market.

## Links

- Engineering Leadership LIVE (San Francisco, with Augment Code) — The event where the talk was given, alongside talks on AI-native leadership, AI transformation and AI coding patterns. (not read: failed)
- Recording of Anwar Haneef's talk — Embedded in the post. (not read: paywall)
- Gregor's earlier article on the Salesforce shift ("Why should you ever log into Salesforce again?") — Embedded reference on SaaS products being used through agents instead of their UI. (not read: failed)

## Packages and tools

- [Canva MCP server](https://www.canva.dev/) — Lets agents search, create, edit, manage and publish Canva designs. · area: ai-llm

## Worth learning next

- Designing APIs that agents use well: narrow scopes, clear errors, idempotent operations, good tool descriptions.
- OAuth flows for MCP servers and agent identity.
- Logging and replaying MCP tool calls to debug agent behaviour.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/5-learnings-building-canva-for-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f13946bcbdf84a)
