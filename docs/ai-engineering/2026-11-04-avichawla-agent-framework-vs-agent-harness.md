---
title: "Agent Framework vs. Agent Harness, clearly explained!"
source: "Daily Dose of Data Science"
date: 2026-11-04
topic: ai-engineering
tags: [agent-harness, langgraph, llm-routing, prompt-caching, kv-cache]
link: "https://blog.dailydoseofds.com/p/agent-framework-vs-agent-harness"
---

## Summary

Distinguishes an agent framework (components for models, tools, state and orchestration that you assemble, e.g. LangGraph) from an agent harness (a packaged agent loop with an environment and conventions such as file access, command execution, context management and subagents, e.g. Deep Agents). The choice depends on how much control the task needs: deterministic, rule-bound flows suit explicit orchestration, while open-ended investigation suits a harness. The issue also covers why naive LLM routing can cost more than it saves and a new sparse attention method for very long contexts.

## Key takeaways

- Let a model suggest actions while application code enforces deterministic checks wherever money moves or records change.
- Many apps need both layers: an outer workflow enforces authorization and records outcomes, while a harness-run agent investigates inside one step and returns evidence.
- For long tasks, keep progress inspectable outside the conversation: commits, test results and task files, not one narrative summary.
- Evaluate harnesses by interrupting a task and resuming it: does the agent repeat work, miss a failure, or claim success without verification?
- LLM routing pitfalls: classification latency, stale rules, and switching models mid-session, which destroys prefix-cache savings; pin sessions to a model.
- Latent Sparse Attention clusters keys by meaning (FAISS-like) so selecting keys is cheaper: about 23x faster per-layer prefill at 10M tokens, but roughly break-even below ~512k tokens and no KV cache savings.

## Worth learning next

- Build a small LangGraph workflow in which one node delegates to a tool-using agent and validates its output.
- Prompt/prefix caching economics with the Claude or OpenAI APIs when routing between models.
