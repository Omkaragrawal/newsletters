---
title: "DIY #27 - When Does Parallel Tool Calling Actually Make an Agent Faster?"
source: "Machine Learning Pills"
date: 2026-12-24
topic: ai-engineering
tags: [tool-calling, ai-agents, langgraph, latency, concurrency]
link: "https://mlpills.substack.com/p/diy-27-when-does-parallel-tool-calling"
gmail_thread: "1a2a78f1c170068a"
---

## Summary

A hands-on LangGraph tutorial on parallel tool calls, built around a hotel concierge agent that needs two independent price quotes for the same city. It shows two ways to run them together: letting the model request both tools in one response (a tool-call batch that ToolNode runs concurrently), and a fixed fan-out/fan-in graph when the workflow always needs both. It then benchmarks the tool step with one versus two workers and puts the gain in context of the whole request, including model time.

## Key takeaways

- Parallel tool calls only cut the tool step to the slowest call (120 ms + 200 ms in series becomes about 200 ms), and with 800 ms of model time the end-to-end request only drops about 11%: measure the user-facing latency, not the tool step alone.
- The model has to request both tools in the same response for them to run together; if it asks for one, reads the result and then asks for the next, they run in separate rounds. `parallel_tool_calls=True` allows batching but the model still decides, so the system prompt should ask for all independent quotes at once.
- When a workflow always needs the same calls, skip the model: fan out from START to both nodes with separate state fields, and fan in with `add_edge(["direct", "partner"], "combine")`, which waits for both branches.
- Only independent calls can overlap; a tool that needs an ID from another tool's result must stay in order.
- The supplied 20-run benchmark (alternating run order, median timing) dropped the tool step from 324 ms with one worker to 203 ms with two, about 37%; `max_concurrency` in the run config sets the worker count.
- Give each supplier call a timeout and allow a partial answer (show the direct rate, say the partner rate is unavailable) instead of letting the slowest dependency set the latency.

## Links

- Video walkthrough on YouTube — The author's video version of the same tutorial. (not read: from issue text; redirect-only link)
- LangChain models — Docs on chat model integrations, including binding tools to a model. (not read: from issue text; redirect-only link)
- LangChain tools — Docs on defining tools with the `@tool` decorator. (not read: from issue text; redirect-only link)
- LangGraph StateGraph.add_edge — API reference for edges, including the list form that waits for several nodes before running the next one. (not read: from issue text; redirect-only link)

## Packages and tools

- [LangGraph](https://github.com/langchain-ai/langgraph) — Graph framework for agents; ToolNode runs a batch of tool calls concurrently, and StateGraph supports fan-out and fan-in edges. · area: ai-llm
- [langchain-openai](https://pypi.org/project/langchain-openai/) — LangChain integration for OpenAI chat models; `bind_tools(..., parallel_tool_calls=True)` allows batched calls. · area: ai-llm
- [LangChain](https://github.com/langchain-ai/langchain) — Core message and `@tool` abstractions used by the tutorial. · area: ai-llm

## Worth learning next

- Promise.all and Promise.allSettled with per-call timeouts in Node.js, the same fan-out/fan-in pattern for agent tool calls.
- Tracing agent runs (span overlap, p95 per tool) to check that tool calls actually ran in parallel in production.
- Partial-result design for agents: deadlines per dependency and how to tell the user what is missing.

## Source

- Issue on the web: https://mlpills.substack.com/p/diy-27-when-does-parallel-tool-calling
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a78f1c170068a)
