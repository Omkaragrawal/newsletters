---
title: "MCP & Skills for AI agents"
source: "Daily Dose of Data Science"
date: 2026-03-06
topic: ai-engineering
tags: [mcp, agent-skills, ai-agents, agent-design, tool-calling]
link: "https://blog.dailydoseofds.com/p/mcp-and-skills-for-ai-agents"
gmail_thread: "19cbfa260a3372c8"
---

## Summary

A short visual explainer separating two ideas people often mix up when building agents. MCP is a shared protocol that turns every tool into a server and every agent into a client, so an integration is written once and works with any MCP-speaking agent. Skills are portable bundles of procedural knowledge (a SKILL.md with instructions, templates and rules) that tell the agent how and when to use those tools for a specific task. The issue ends with the outline of the newsletter's nine-part MCP course.

## Key takeaways

- MCP fixes the N x M integration problem: 10 models and 100 tools would otherwise mean about 1,000 custom connectors; with MCP each tool is a server written once.
- MCP solves connection, not usage: an agent wired to 50 tools can still do poorly if it does not know which tool to call, in what order, with what context.
- A skill fills that gap with task know-how (tone guides and templates for writing, check lists for code review), shipped as a SKILL.md the agent loads when relevant.
- Think of the stack as three layers: MCP for tool wiring, skills for task knowledge, and the agent's reasoning orchestrating both.
- Production agent setups increasingly ship both MCP servers for integrations and skill files for domain expertise; skills.sh lists 85k+ reusable skills.

## Links

- [MCP crash course, part 1](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Course part on MCP fundamentals, architecture and context management (not read: fetch limit)
- [MCP crash course, part 2](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-2/) — Core capabilities and the JSON-RPC message layer (not read: fetch limit)
- [MCP crash course, part 3](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-3/) — Building a fully custom, local MCP client (not read: fetch limit)
- [MCP crash course, part 4](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-4/) — A full MCP workflow using tools, resources and prompts (not read: fetch limit)
- [MCP crash course, part 5](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-5/) — Adding sampling to MCP workflows (not read: fetch limit)
- [MCP crash course, part 6](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-6) — Testing, security and sandboxing in MCP workflows (not read: fetch limit)
- [MCP crash course, part 7](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-7) — Continues testing, security and sandboxing (not read: fetch limit)
- [MCP crash course, part 8](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-8) — Using MCP with LangGraph, LlamaIndex, CrewAI and PydanticAI (not read: fetch limit)
- [MCP crash course, part 9](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-9/) — A real-world use case built with LangGraph MCP workflows (not read: fetch limit)

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol connecting agents (clients) to tools (servers) over JSON-RPC · area: ai-llm
- [skills.sh](https://skills.sh/) — Directory of 85k+ agent skills usable with any agent · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent workflow framework covered in the MCP course · area: ai-llm
- [LlamaIndex](https://github.com/run-llama/llama_index) — Agent and RAG framework with MCP integration · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework with MCP integration · area: ai-llm
- [PydanticAI](https://github.com/pydantic/pydantic-ai) — Typed Python agent framework with MCP integration · area: ai-llm

## Worth learning next

- Write a small MCP server in Node.js with the TypeScript SDK and pair it with a SKILL.md that explains when to use each tool.
- How agents decide which skill to load (progressive disclosure) and how that saves context.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/mcp-and-skills-for-ai-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cbfa260a3372c8)
