---
title: "Decisions, Decisions: AI's Toughest Tradeoffs"
source: "Towards Data Science"
date: 2026-10-22
topic: ai-engineering
tags: [llm-routing, model-selection, mcp, agent-skills, trade-offs]
link: ""
---

## Summary

A TDS "The Variable" digest arguing that as AI tools take over coding, documentation and charting, a practitioner's value shifts to making good trade-off decisions. The highlighted pieces cover open decision models (such as Jev) compared against a general generative LLM on routing accuracy and latency, the hidden cost of routing between models mid-session, and how to choose between packaging a capability as an agent skill or as an MCP server. Most-read items include a guide to OpenAI's Decisions API, six advanced agent architecture patterns beyond basic ReAct loops, and using NLP features in product data science.

## Key takeaways

- Small specialised decision models can be compared with a general LLM on concrete metrics (routing accuracy, latency) before adopting them; decide from data, not hype.
- Switching models mid-session is not free: the new model must re-read context, prompt caches are lost, and token and time costs can outweigh per-token savings from a cheaper model.
- Skill vs MCP server should be decided by asking what actually stops the LLM from ignoring the instructions; in the featured case neither option alone was enough and a third approach won.
- Other picks: on-premise RAG without a GPU, applying software engineering discipline when agents write data science code, and reading answer distributions directly from logits.

## Worth learning next

- Measuring cache hit rate and total session cost before adding an LLM router to a Node.js service.
- When to expose a tool via MCP versus enforce it in code (deterministic guards around model output).
