---
title: "Finally, Hermes Agent's Desktop App is Here!"
source: "Daily Dose of Data Science"
date: 2026-06-06
topic: llm-usage
tags: [hermes-agent, agents, mcp, generative-ui, ag-ui]
link: "https://blog.dailydoseofds.com/p/finally-hermes-agents-desktop-app"
gmail_thread: "19e994fade9529a8"
---

## Summary

The main item is a recorded start-to-finish setup of the new Hermes Agent desktop app, the open-source agent from Nous Research, which the authors now call the best way to run agents locally. The video's chapters walk through choosing a model and provider, sessions and the gateway, adding a custom MCP server, the three-tier memory system, connecting Telegram, built-in and community skills, writing a custom skill, artifacts, profiles and personas for multiple agents, and the Hermes Kanban board for agents working as a team. The sponsored opener explains CopilotKit, an open-source React interface layer that talks to any agent backend over the AG-UI protocol.

## Key takeaways

- Hermes Agent's desktop app bundles what used to be CLI setup: provider choice, a custom MCP server, memory, messaging gateways like Telegram, a skills hub with custom skills, and profiles that turn one agent into a team coordinated on a Kanban board.
- The hard part of a Claude-style agent app is the interface layer, not the agent: streaming, agent/UI shared state, persistent threads and reconnect after a mid-run refresh; most teams skip it and ship a chat box over a backend API.
- AG-UI decouples the frontend from the agent framework, so a UI built once can sit in front of LangGraph, CrewAI, Mastra or Google ADK, and the backend can be swapped without UI changes.
- CopilotKit's React blocks cover generative UI (the agent renders real components), chat/sidebar/popup or headless modes, human-in-the-loop approvals and persistent threads that store generated UI as well as text.

## Links

- [Hermes Agent Masterclass](https://blog.dailydoseofds.com/p/hermes-agent-masterclass) — The newsletter's earlier long guide to Hermes: architecture, self-evolving skills, three-tier memory, GEPA optimisation and scaling from one agent to ten. (not read: fetch limit)
- [CopilotKit on GitHub](https://github.com/CopilotKit/CopilotKit) — Open-source framework for agent-native app frontends built on AG-UI (sponsored). (not read: fetch limit)

### Further reading from the newsletter

- The same evergreen list as other issues (MCP, agents and RAG crash courses, sentence-pair scoring, quantization, conformal prediction, causality, scaling training, testing models in production, federated learning, model compression); see [the DFlash issue note](../ai-engineering/2026-06-05-avichawla-dflash-llms-8x-faster.md) for those links. (not read: fetch limit)

## Packages and tools

- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Nous Research's open-source self-improving agent, now with a desktop app, skills hub, profiles and Kanban for agent teams. · area: ai-llm
- [CopilotKit](https://www.npmjs.com/package/@copilotkit/react-core) — React building blocks for agent UIs: generative UI, shared state, human-in-the-loop and persistent threads. · area: frontend-ui
- [AG-UI](https://github.com/ag-ui-protocol/ag-ui) — Open protocol for streaming agent events and state to user interfaces, supported by LangGraph, CrewAI, Mastra and ADK. · area: ai-llm

## Worth learning next

- The AG-UI event model, as a template for streaming agent state from a Node.js backend to a React client over SSE.
- How Hermes's three-tier memory compares with simply keeping notes files for a coding agent.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/finally-hermes-agents-desktop-app
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e994fade9529a8)
