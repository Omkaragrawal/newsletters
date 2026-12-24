---
title: "Not all AI agents are created equal"
source: "Lenny's Newsletter"
date: 2026-04-14
topic: ai-engineering
tags: [ai-agents, agent-frameworks, prioritization, n8n, langgraph, multi-agent]
link: "https://www.lennysnewsletter.com/p/not-all-ai-agents-are-created-equal"
gmail_thread: "19d8c0b2fcd775ef"
---

## Summary

A guest post by Hamza Farooq and Jaya Rajwani, who teach agent-building courses, on how to prioritise a backlog of "agent" ideas. Their argument is that one word covers three architecturally different kinds of system, so comparing them on one impact-vs-effort grid is guesswork. They sort every idea into deterministic automation, reasoning-and-acting (ReAct) agents, or multi-agent networks, then give tools, timelines, metrics and real numbers for the first two. The multi-agent section and the closing guidance are behind the paywall.

## Key takeaways

- Classify an agent idea by architecture before you prioritise it: if you can draw the whole process as a flowchart with fewer than about 15-20 branches, it is deterministic automation (an LLM only classifies, extracts or drafts at fixed nodes), which the authors say covers 60-70% of real opportunities.
- Category 1 (n8n, Zapier, Make, OpenAI AgentKit, Lindy, Gumloop) ships in weeks and is measured by workflow completion, automation rate, accuracy, P50/P95 latency, cost per run, error rate and human review rate; an email-support example went from 52% completion in week 1 to 87% by week 8, automating 3,000 emails a month and saving about $18K a month.
- Signs you have outgrown deterministic flows: 30+ nodes with new branches weekly, phrasing you cannot enumerate, the agent needing to choose which API or knowledge source to call from context, and ambiguous requests that need exploration.
- Category 2 (LangGraph, CrewAI, AutoGen, Google ADK) is an observe-reason-act loop where you own the tools and the model owns the path; fits 25-30% of ideas, and a voice-plus-image shopping assistant improved from 71% to 86% task completion while cost per session fell from $0.12 to $0.08.
- For ReAct agents track task completion, tool-selection accuracy, turns to resolution, tool calls per successful session and cost per session: completion rising while turns, tool calls and cost fall means the reasoning loop earns its keep.
- Common mistakes: building Category 1 problems with Category 2 frameworks (over-engineering and cost), and the worse one, forcing Category 2 problems into workflow tools that then break in production. Move to multi-agent (Category 3) only when one agent spans too many domains, agents must delegate to each other, tasks run for hours, or separate teams own separate agents.

## Links

- [Levels of Autonomy for AI Agents](https://arxiv.org/abs/2506.12469) — Paper by Feng, McDonald and Zhang that treats autonomy as a design choice separate from capability, defining five levels by the user's role: operator, collaborator, consultant, approver and observer, and floating autonomy certificates for agent systems.
- [Types of AI agents (IBM)](https://www.ibm.com/think/topics/ai-agent-types) — IBM explainer on five classic agent types (simple reflex, model-based reflex, goal-based, utility-based and learning agents) with examples and limits, and how they combine in multi-agent systems.
- [Airbnb search agent demo](http://airbnb.traversaal.ai) — Co-author's live agent that turns a plain-language stay request (city, dates, who it is for) into an Airbnb search; cited as a Category 1 example used by over 10,000 people. (not read: failed)
- [airbnb-agent source code](https://github.com/traversaal-ai/agents-in-action/tree/main/airbnb-agent) — The repo folder with the code to build your own version of that Airbnb agent. (not read: failed)

## Packages and tools

- [n8n](https://github.com/n8n-io/n8n) — Workflow automation platform with LLM nodes; the default pick for Category 1 agents. · area: devops-infra
- [Zapier](https://zapier.com/) — Hosted workflow automation with AI steps, another Category 1 tool. · area: utilities
- [Make](https://www.make.com/) — Visual automation platform for deterministic flows. · area: utilities
- [OpenAI AgentKit](https://openai.com/index/introducing-agentkit/) — OpenAI's toolkit for building agent workflows with explicit steps. · area: ai-llm
- [Lindy](https://www.lindy.ai/) — No-code AI assistant and workflow builder. · area: ai-llm
- [Gumloop](https://www.gumloop.com/) — No-code AI workflow automation. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Graph-based framework for stateful ReAct agents (Category 2). · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Framework for role-based agent crews. · area: ai-llm
- [AutoGen](https://github.com/microsoft/autogen) — Microsoft's multi-agent conversation framework, named for Categories 2 and 3. · area: ai-llm
- [Agent Development Kit (ADK)](https://github.com/google/adk-python) — Google's framework for single and multi-agent systems. · area: ai-llm

## Worth learning next

- Build one small Category 1 workflow (n8n or a plain Node.js pipeline with LLM calls at fixed steps) and instrument completion rate, cost per run and human review rate.
- Compare a hand-rolled ReAct loop in Node.js with LangGraph.js to see what the framework buys you in state, retries and tool routing.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/not-all-ai-agents-are-created-equal
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d8c0b2fcd775ef)
