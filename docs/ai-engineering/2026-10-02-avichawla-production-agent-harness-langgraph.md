---
title: "Building a Production Agent Harness with LangGraph and Jev"
source: "Daily Dose of Data Science"
date: 2026-10-02
topic: ai-engineering
tags: [agent-harness, langgraph, llm-serving, continuous-batching, guardrails]
link: "https://blog.dailydoseofds.com/p/building-a-production-agent-harness"
gmail_thread: "1a0f9926c30a6d8d"
---

## Summary

Two items. First, parts 3 and 4 of the publication's agent engineering course build a production harness around a support agent: retries, fallbacks, model routing, call limits, PII redaction, injection filtering, permissions, human approval for writes, planning with completion criteria and a layered verifier, using a small typed-decision model (Jev) for bounded judgements. Second, a step-by-step explainer of the LLM serving scheduler loop and continuous batching. A sponsor slot promotes Google's Advent of Agents series.

## Key takeaways

- Many agent decisions (which model to route to, whether a request may continue, whether evidence meets a completion criterion) have a bounded answer space; a classifier returning calibrated probabilities is cheaper and easier to validate than free-text LLM output.
- Layered verification: a deterministic evidence check handles clear failures with no model call, the classifier accepts or rejects high-confidence cases, and an independent LLM judge handles only the uncertain middle.
- Harness controls worth copying: hard call limits and execution budgets, stuck detection that forces replanning, human approval for write actions, and memory writes restricted to verified conclusions. The reference project has 46 tests on these controls.
- In serving engines the scheduler works one iteration at a time, limited by a per-step token budget and free KV-cache space, and usually lets running decodes go before admitting new prefills.
- Continuous batching: prefill and decode share a GPU batch, finished requests free their KV blocks immediately, and waiting requests join the next iteration; long prompts can be chunked so they do not stall generations.

## Packages and tools

- [LangGraph](https://github.com/langchain-ai/langgraph) — Graph-based agent framework used for the explicit planning and verification loop in part 4. · area: ai-llm
- [LangChain](https://github.com/langchain-ai/langchain) — LLM framework whose middleware hosts the harness controls in part 3. · area: ai-llm

## Worth learning next

- Adding approval gates and call budgets to a Node.js agent loop
- vLLM scheduler settings: max batched tokens and chunked prefill

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/building-a-production-agent-harness
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f9926c30a6d8d)
