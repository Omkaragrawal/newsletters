---
title: "Multi-turn Evals for LLM Apps"
source: "Daily Dose of Data Science"
date: 2026-03-20
topic: ai-engineering
tags: [llm-evals, ai-evals, generative-ui, human-in-the-loop, crewai]
link: "https://blog.dailydoseofds.com/p/multi-turn-evals-for-llm-apps-9cc"
gmail_thread: "19d07d3785e9eaf6"
---

## Summary

Three parts. First, how to evaluate a conversational app across turns with DeepEval: build a `ConversationalTestCase` from a list of OpenAI-style messages, define a plain-English `ConversationalGEval` metric (here, "never give investment advice, point users to a professional"), and run it to get pass/fail per conversation, a score distribution and a UI to inspect turns. Second, a short pointer to CopilotKit's open-source take on Claude-style generative UI, where agents render live charts, diagrams and 3D scenes as HTML/SVG in chat. Third, a walkthrough of a full-stack stock-portfolio agent built with CrewAI Flows, a FastAPI endpoint streaming AG-UI events, a human approval step, and CopilotKit React hooks on the front end.

## Key takeaways

- Conversational systems must be judged across the whole dialogue (consistency, compliance, context use), not just on single answers; a multi-turn test case holds the full message list.
- A G-Eval style metric written in plain English can encode a regulatory rule such as "no investment advice", which suits fintech chatbots.
- AG-UI is an event protocol between agent and UI: lifecycle (`RUN_STARTED`/`RUN_FINISHED`), streaming text (`TEXT_MESSAGE_*`) and tool calls (`TOOL_CALL_*`), so the front end can render progress as the agent works.
- Put human approval at the point where the agent commits a change (here, after choosing an allocation and before updating the portfolio).
- The backend shape is simple: a Flow of steps (start, chat, simulation, allocation, insights) wrapped in a FastAPI endpoint whose generator emits lifecycle events, state updates and tool calls.

## Links

- [DeepEval (GitHub)](https://github.com/confident-ai/deepeval) — Open-source LLM evaluation framework (9,200+ stars per the issue), self-hostable. (not read: fetch limit)
- [Multi-turn evaluation in DeepEval (docs)](https://deepeval.com/docs/evaluation-end-to-end-multi-turn) — Docs for running end-to-end evaluations on conversational test cases. (not read: fetch limit)
- [OpenGenerativeUI (CopilotKit)](https://github.com/CopilotKit/OpenGenerativeUI) — Open-source generative UI that lets agents render live charts, interactive diagrams and 3D scenes inside your own app. (not read: fetch limit)
- [CopilotKit (GitHub)](https://github.com/CopilotKit/CopilotKit) — Open-source front-end stack for agents with front-end tools, human-in-the-loop and generative components, wired to LangGraph, CrewAI or custom backends. (not read: fetch limit)
- [AG-UI protocol (GitHub)](https://github.com/ag-ui-protocol/ag-ui) — The open Agent-User Interaction protocol used to stream agent events to the UI. (not read: fetch limit)

## Packages and tools

- [DeepEval](https://github.com/confident-ai/deepeval) — LLM evaluation framework with multi-turn test cases and G-Eval metrics · area: ai-llm
- [CopilotKit](https://github.com/CopilotKit/CopilotKit) — React hooks and components for agentic UIs (useCoAgent, useCopilotAction, CopilotChat) · area: frontend-ui
- [@copilotkit/react-core](https://www.npmjs.com/package/@copilotkit/react-core) — CopilotKit's core React package · area: frontend-ui
- [OpenGenerativeUI](https://github.com/CopilotKit/OpenGenerativeUI) — Open-source generative UI for agents · area: ai-llm
- [AG-UI](https://github.com/ag-ui-protocol/ag-ui) — Event-based agent-to-frontend protocol · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Agent framework whose Flows run the portfolio steps · area: ai-llm
- [FastAPI](https://github.com/fastapi/fastapi) — Python web framework for the streaming agent endpoint · area: web-frameworks

## Worth learning next

- Write a multi-turn eval for a financial chatbot rule ("no personalised advice") and run it in CI.
- Map AG-UI's event types onto Server-Sent Events from a Node.js backend to stream agent progress.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/multi-turn-evals-for-llm-apps-9cc
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d07d3785e9eaf6)
