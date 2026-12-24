---
title: "Graph Engineering Clearly Explained!"
source: "Daily Dose of Data Science"
date: 2026-07-28
topic: ai-engineering
tags: [agent-orchestration, multi-agent, agent-memory, checkpointing, diffusion-llm, agent-harness]
link: "https://blog.dailydoseofds.com/p/graph-engineering-clearly-explained"
gmail_thread: "19fa575707f10398"
---

## Summary

Three items. First, agent memory (facts that survive across runs) and agent state (where the current run is) are different problems: state needs a checkpoint after every completed step, and memory should be scoped per agent. Second, "graph engineering" is explained as the coordination layer over several agent loops: nodes are units of work, edges decide what runs next, and a typed shared state flows between them; the post lists the four hard parts and when a graph is overkill. Third, a pointer to a two-part deep dive on diffusion LLMs, which unmask all tokens in parallel instead of generating left to right.

## Key takeaways

- Separate state from memory: checkpoint progress after each step so a killed agent resumes instead of starting over, and give each agent its own memory scope so agents stop treating each other's findings as their own.
- The layers stack: prompt, context, harness, loop, graph engineering; a graph is made of loops, and a single agent loop is just a one-node graph with an edge back to itself.
- A node earns its place only if it is a real specialty (different model, toolset, or a separate role such as a read-only reviewer); if merging two nodes loses nothing, they were one node. If you cannot draw it on a napkin, it is too complex.
- Shared state rots like context: use a typed schema, decide which nodes may write which fields, and checkpoint between nodes for replay; nodes after a checkpoint re-run on replay, so side-effecting nodes must be idempotent.
- Route with deterministic code wherever the condition is checkable (Google ADK 2.0's rule); let a model choose the path only where judgement is needed, since model routing makes runs non-reproducible.
- Agents on the same base model agree with each other: use a reviewer on a different model with fresh context, anchored to evidence like tests that ran; let many agents read but only one write (Cognition's lesson from Devin).
- Cost: a single agent uses about 4x the tokens of chat and multi-agent about 15x (Anthropic); reach for a graph only for genuine specialties, parallel fan-out and join, per-step models, or failure isolation and auditable routing, and put budget caps on every node.
- Autoregressive decoding is memory-bandwidth bound (roughly 1 FLOP per byte moved on an A100 versus 100+ the GPU can do); diffusion LLMs make inference compute-bound, and LLaDA 8B matches LLaMA 3 on MMLU.

## Links

- [Hands-on: rebuilding Claude Code's harness](https://www.dailydoseofds.com/p/hands-on-rebuilding-claude-codes-harness/) — Rebuilds the layers around a coding agent (planning, tools, subagents, sandboxing, human review, memory, checkpointing) step by step with CrewAI on a bug-fix example, arguing the harness explains much of the gap between a basic agent and a production tool.
- [Diffusion models for language, part 1](https://www.dailydoseofds.com/diffusion-models-part-1/) — Explains how diffusion language models refine all positions in parallel and contrasts this with left-to-right autoregressive generation; the masked-diffusion maths is for paying members. (not read: paywall)
- [Diffusion models for language, part 2](https://www.dailydoseofds.com/diffusion-models-part-2) — Covers training dLLMs at scale, from scratch or by converting autoregressive models, with LLaDA 2.0 and Dream 7B; the inference, code and decision-framework sections are paywalled. (not read: paywall)

## Packages and tools

- [CrewAI](https://github.com/crewAIInc/crewAI) — Open-source multi-agent framework used for the harness and scoped memory examples. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Graph-of-nodes-over-shared-state agent framework (since January 2024). · area: ai-llm
- [AutoGen](https://github.com/microsoft/autogen) — Microsoft's agent framework, with GraphFlow for graph workflows. · area: ai-llm
- [Google ADK](https://github.com/google/adk-python) — Google's Agent Development Kit; ADK 2.0's workflow runtime is graph-based. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving engine used to serve diffusion LLMs such as Dream 7B. · area: ai-llm

## Worth learning next

- Durable execution and checkpoint/resume patterns (the same ideas as idempotent job processing in Node.js queues).
- When to use a workflow graph vs a single agent loop, and how to budget tokens per node.
- Why autoregressive decoding is memory-bandwidth bound and how that drives inference cost.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/graph-engineering-clearly-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fa575707f10398)
