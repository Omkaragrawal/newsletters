---
title: "[Hands-on] Building Custom Tools for AI Agents"
source: "Daily Dose of Data Science (Avi Chawla)"
date: 2026-05-16
topic: ai-engineering
tags: [ai-agents, tool-calling, crewai, agent-evals, pydantic]
link: "https://blog.dailydoseofds.com/p/hands-on-building-custom-tools-for"
gmail_thread: "19e2dbf03445dac5"
---

## Summary

A hands-on walkthrough of writing a custom tool for a CrewAI agent: a live currency converter that calls an exchange-rate API instead of letting the model guess rates. The tool is two classes, a Pydantic input schema whose field descriptions guide the model's tool call, and a `BaseTool` subclass with a name, description, args schema and a `_run` method that makes the HTTP call and handles errors. The agent, its task and the crew are then defined as usual. It closes with an exercise: parse free-text questions into structured input first, using a parser agent or a plain LLM call. A sponsor section introduces Opik's approach to maintaining an agent harness from production failures.

## Key takeaways

- A custom agent tool is a typed function plus metadata: an input schema (Pydantic) whose field descriptions are prompt text for the model, and a class with name, description and `_run`; the descriptions matter as much as the code because they decide when and how the model calls it.
- Give agents tools for anything live or factual (exchange rates, prices, inventory) rather than letting the model "know" it; handle API failures and invalid inputs inside the tool and return a clear message the model can act on.
- Put a cheap structuring step in front of the agent: turn "How much is 100 dollars in euros today?" into `{amount, from, to}` with a single structured-output LLM call, rather than a whole extra agent.
- Opik's pitch (sponsor): agent quality lives in the harness, so grow regression tests from real production failures, write assertions in plain English, version prompts, tools, models and params together with one-click rollback, and let a debugging agent propose fixes as diffs and save them as test cases.

## Links

- [Opik](https://github.com/comet-ml/opik) — Open-source LLM and agent observability and evaluation platform (sponsor slot), here pitched for production-derived regression suites and a debugging agent called Ollie. (not read: fetch limit)
- The exchange-rate API sign-up page and the 14 earlier parts of the AI agents crash course (fundamentals, custom tools and structured outputs, Flows, multi-crew projects, guardrails and human-in-the-loop, memory types, ReAct, planning and multi-agent patterns from scratch, and practical steps to improve agents) are linked only through Substack redirects. (not read: failed)

## Packages and tools

- [CrewAI](https://github.com/crewAIInc/crewAI) — Python multi-agent framework; custom tools subclass `BaseTool` and implement `_run`. · area: ai-llm
- [Pydantic](https://github.com/pydantic/pydantic) — Defines the tool's input schema and field descriptions. · area: data-validation
- [Opik](https://github.com/comet-ml/opik) — Open-source tracing, evaluation and regression testing for LLM agents. · area: observability

## Worth learning next

- The same pattern in Node.js: a Zod schema plus a tool handler with the Vercel AI SDK or LangChain.js.
- Error handling inside tools: what to return to the model when an upstream API fails or times out.
- Building an agent regression suite from production traces.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hands-on-building-custom-tools-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e2dbf03445dac5)
