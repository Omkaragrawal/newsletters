---
title: "DIY#26 - How multi-agent systems work in LangGraph"
source: "Machine Learning Pills"
date: 2026-12-15
topic: ai-engineering
tags: [multi-agent, langgraph, langchain, ai-agents]
link: "https://mlpills.substack.com/p/diy26-how-multi-agent-systems-work"
gmail_thread: "1a27996bf05aafae"
---

## Summary

A hands-on tutorial building a hotel concierge with LangChain's `create_agent` (on LangGraph) using the supervisor pattern: the concierge answers simple hotel facts with plain tools and delegates to a transport agent and a dining agent, each with its own prompt, tools and context. The dining answer depends on the transport agent's arrival estimate, so the concierge must call them in order and pass the result along. The post walks one late-arrival request through the system.

## Key takeaways

- A sub-agent wrapped as a tool looks like any other tool to the supervisor, but it is a second decision loop: it can look things up and weigh options before answering.
- Make inter-agent dependencies explicit in tool signatures (for example `plan_dinner(arrival_window, check_in_minutes)`) so the supervisor has to pass the needed value.
- Return structured output from a specialist (a Pydantic schema via `ToolStrategy`) so the next agent gets a predictable field, such as the arrival window, plus a caveat to keep.
- A specialist only sees what its tool passes in, not the supervisor's whole conversation; earlier details like a nut allergy are lost unless you add a field for them.
- Write tool descriptions for the agent choosing between them: "recommends a transfer using landing time and luggage" signals delegation of a decision, "looks up options" signals a fact lookup.

## Links

- [LLM Workflow Patterns (Issue #110)](https://mlpills.substack.com/p/issue-110-llm-workflow-patterns) — Earlier issue on common LLM workflow patterns, suggested as related reading. (not read: from issue text)
- [Routing LLM Agent with LangChain (DIY #20)](https://mlpills.substack.com/p/diy-20-routing-llm-agent-with-langchain) — Earlier tutorial on routing requests between handlers. (not read: from issue text)
- [Build a ReAct Agent in LangGraph (DIY #14)](https://mlpills.substack.com/p/diy-14-step-by-step-implementation) — Earlier step-by-step ReAct agent build. (not read: from issue text)
- [LangGraph State Management with MongoDB (Issue #125)](https://mlpills.substack.com/p/issue-125-langgraph-state-management) — Earlier issue on persisting LangGraph state. (not read: from issue text)
- [Build an agent in LangChain (Issue #131)](https://mlpills.substack.com/p/issue-131-build-an-agent-in-langchain) — Linked as background on `create_agent` running on LangGraph. (not read: from issue text)

## Packages and tools

- [langchain](https://pypi.org/project/langchain/) — Python framework whose `create_agent` builds tool-calling agents on LangGraph · area: ai-llm
- [langchain-openai](https://pypi.org/project/langchain-openai/) — OpenAI model integration for LangChain · area: ai-llm
- [LangGraph](https://www.langchain.com/langgraph) — Graph runtime underneath LangChain agents · area: ai-llm
- [Pydantic](https://docs.pydantic.dev/) — Schema used for the transport agent's structured result · area: data-validation

## Worth learning next

- Supervisor vs handoff (swarm) patterns in LangGraph
- Passing context between agents without leaking the whole conversation
- The same pattern in TypeScript with LangGraph.js

## Source

- Issue on the web: https://mlpills.substack.com/p/diy26-how-multi-agent-systems-work
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27996bf05aafae)
