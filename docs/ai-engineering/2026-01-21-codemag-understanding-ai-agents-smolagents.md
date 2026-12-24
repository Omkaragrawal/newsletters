---
title: "Understanding AI Agents and Agentic AI; Unlocking the Power of Agentic RAG"
source: "CODE Magazine"
date: 2026-01-21
topic: ai-engineering
tags: [ai-agents, code-agents, tool-calling, agentic-rag, python]
link: "https://www.codemag.com/Article/2601051/Understanding-AI-Agents-and-Agentic-AI-Concepts-Tools-and-Implementation-with-SmolAgents"
gmail_thread: "19bdfbf331db2aff"
---

## Summary

CODE Magazine's mail carries the opening of Wei-Meng Lee's article on AI agents built with Hugging Face's SmolAgents, plus a pointer to a recorded Agentic RAG webinar with Progress Software. The article excerpt defines an agent as an LLM plus tools it can invoke, contrasting a question the model can answer from training data with one that needs a live tool such as a weather API, and lists the agent loop: understand the request, reason and plan, act through tools, and deliver a combined answer. The full article (continued online) covers SmolAgents' two agent types, CodeAgent, which writes and runs sandboxed Python, and ToolCallingAgent, which calls APIs and custom functions, and how to choose between them. The webinar part is a promo, but its pitch names the hard parts of production RAG: where agents sit in the pipeline, messy enterprise sources and answer scoring.

## Key takeaways

- An agent is a model plus tools plus a loop: interpret intent, plan steps, call tools for what the model can't know (live data, code execution, other systems), then synthesise the results.
- SmolAgents offers two styles: CodeAgent expresses actions as Python code run in a sandbox, while ToolCallingAgent emits structured tool calls; code actions can compose several tools in one step, tool calls are easier to constrain.
- Use the model alone for stable facts; route anything time-sensitive or computational to a tool.
- Production RAG difficulty is less retrieval than operations: multilingual PDFs, tables and SaaS sources (SharePoint, Salesforce, Zendesk) plus an evaluation rubric to decide whether answers can be trusted.

## Links

- [Understanding AI Agents and Agentic AI: Concepts, Tools, and Implementation with SmolAgents](https://www.codemag.com/Article/2601051/Understanding-AI-Agents-and-Agentic-AI-Concepts-Tools-and-Implementation-with-SmolAgents) — Wei-Meng Lee's full article: what agents are, how tools extend them, how SmolAgents orchestrates reasoning and action, custom tools, and CodeAgent versus ToolCallingAgent. (not read: fetch limit)
- [smolagents: introduction to agents](https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents) — Hugging Face's conceptual guide to agency levels and when an agent is worth it, the background to the article's framework. (not read: fetch limit)

## Packages and tools

- [smolagents](https://github.com/huggingface/smolagents) — Hugging Face's lightweight Python agent library with CodeAgent (sandboxed Python actions) and ToolCallingAgent (structured tool calls). · area: ai-llm

## Worth learning next

- Code-as-action agents versus JSON tool calling, and how to sandbox generated code (containers, Firecracker, E2B).
- An evaluation rubric for RAG answers (faithfulness, relevance, citation accuracy) wired into CI.
- Ingesting tables and scanned PDFs for retrieval without losing structure.

## Source

- Issue on the web: https://www.codemag.com/Article/2601051/Understanding-AI-Agents-and-Agentic-AI-Concepts-Tools-and-Implementation-with-SmolAgents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bdfbf331db2aff)
