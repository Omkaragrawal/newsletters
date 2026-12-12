---
title: "A Deep Dive into Salesforce's Agent Tech Stack"
source: "ByteByteGo"
date: 2026-10-26
topic: ai-engineering
tags: [agents, context-engineering, mcp, authorization, case-study, tool-design]
link: "https://blog.bytebytego.com/p/a-deep-dive-into-salesforces-agent"
gmail_thread: "1a178d9de76620ed"
---

## Summary

A case study, based on interviews with Salesforce's CTO and an SVP of product, of how Agentforce moved from one big prompt to a layered design that pairs deterministic code with a reasoning model. The first version put all rules, tools and data in a single prompt, and beyond about eight instructions the model started dropping some. The redesign gives each job to its own system: Agent Script for rules, Data 360 for identity resolution, the Agent Context Engine for choosing what enters the prompt, and Agent Identity for permissions. A headless toolkit and an MCP server with four tools expose the platform to Slack and Claude. The post opens with a sponsored eBook ad.

## Key takeaways

- A prompt can shape behaviour but cannot enforce it; the IFScale benchmark found even the best of 20 models followed only 68% of 500 simple instructions in one prompt.
- Agent Script (open source, Python-like) compiles to an Agent Graph; before_reasoning and after_reasoning blocks run as code, like SQL triggers, so a step such as "fetch appointments first" always runs.
- Use code for parts that must be predictable (conditions, lookups, routing) and natural language only for parts that need reasoning.
- Identity resolution reads sources in place, maps them to a shared data model and merges duplicates with exact, fuzzy or normalized match rules into a unified profile, without changing source records.
- A context engine (resolve, plan, reconcile, govern, compile, learn) cut one question from 124,000 to 9,000 tokens; a naive session used about 300,000 tokens in two questions, against 65,000 with the engine even after a third step. Memories are promoted to long-term facts only after confirmation.
- Agent Identity gives an agent its own permissions: two tokens (agent and user), and an operation runs only if user permissions, agent permissions and data policies all allow it.
- To avoid loading hundreds of tool definitions, the MCP server exposes only four tools; the post walks through discover (semantic search over APIs and skills), describe (returns the contract and step order) and dispatch (routes the call and checks access).

## Links

- [A Deep Dive into Salesforce's Agent Tech Stack](https://blog.bytebytego.com/p/a-deep-dive-into-salesforces-agent) — The article itself. It has no outbound content links (only the interviewees' social profiles), so this is the only entry: an interview-based walkthrough of how Agentforce split rules, identity resolution, context selection and permissions into separate deterministic systems around the reasoning model.

## Packages and tools

- [Agentforce](https://www.salesforce.com/agentforce/) — Salesforce's agent platform whose redesign the article describes, built around the Atlas reasoning engine. · area: ai-llm
- [Agent Script](https://developer.salesforce.com/docs/ai/agentforce/guide/ascript-lang.html) — Open, Python-like language that compiles to an Agent Graph and runs before_reasoning and after_reasoning blocks as deterministic code. · area: ai-llm
- [sf-skills](https://github.com/forcedotcom/sf-skills) — Public GitHub repository of Salesforce agent skills that the MCP server's discover step can search alongside APIs. · area: ai-llm
- [Data 360](https://www.salesforce.com/data/) — Salesforce's data layer that resolves identities across sources into unified profiles without changing the source records. · area: databases-orms
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol behind the Salesforce MCP server, which exposes only four tools (including discover, describe and dispatch) instead of hundreds. · area: ai-llm
- [Slack](https://slack.com/) — Messaging platform that reaches Agentforce through the headless toolkit and MCP server. · area: utilities
- [Claude](https://www.anthropic.com/claude) — Anthropic's model family, named as a client that can call the platform through the MCP server. · area: ai-llm
- [Snowflake](https://www.snowflake.com/) — Cloud data warehouse named as one of the external sources Data 360 can read in place. · area: databases-orms

## Worth learning next

- Build a small tool-search pattern (discover, describe, dispatch) for an MCP server in Node.js instead of exposing every tool.
- Deterministic pre- and post-processing steps around LLM calls in your own agent loop.
- Delegated authorization for agents (OAuth token exchange, scoped tokens).

## Source

- Issue on the web: https://blog.bytebytego.com/p/a-deep-dive-into-salesforces-agent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a178d9de76620ed)
