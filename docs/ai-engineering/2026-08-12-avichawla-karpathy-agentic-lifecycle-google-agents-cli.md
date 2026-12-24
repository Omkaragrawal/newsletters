---
title: "Karpathy's Full Agentic Engineering Lifecycle using Google's Agents-CLI"
source: "Daily Dose of Data Science"
date: 2026-08-12
topic: ai-engineering
tags: [agent-governance, prompt-injection, least-privilege, google-adk, agent-memory, knowledge-graphs]
link: "https://blog.dailydoseofds.com/p/karpathys-full-agentic-engineering"
gmail_thread: "19ff22cd81a3cd33"
---

## Summary

Two parts. First, a short piece on agent memory: stores that only answer queries miss patterns nobody knew to ask about, so Zep's Observations run a background pipeline (episodes, knowledge graph, edge signatures, clusters, one constrained LLM call per cluster) to write down what the graph shows. The main piece builds a sector-intelligence agent end to end with Google's Agents CLI and ADK, driven by prompts from a coding agent, and then focuses on the "Govern" stage of the agent lifecycle: scoped identity, prompt-injection screening with Model Armor, and an egress allow-list through Agent Gateway. The issue was made with Google Cloud as a partner.

## Key takeaways

- An agent that reads the web takes instructions from strangers, so put the decision logic in deterministic tools: a rule-based reconciler cannot be talked into "report everything as compliant", and an injected news item left the verdicts unchanged.
- Before governing a deployed agent, probe what it can reach: by default it could call any host (example.com, GitHub's API) under a broad shared identity.
- Least privilege is proven by removing access and seeing nothing break: a dedicated service account with four narrow roles (model calls, logs, traces, quota) replaced default project-wide storage control without errors.
- Screen untrusted text on the raw input, before your own redaction step; Model Armor caught a mid-line fake "system:" injection that a start-of-line pattern matcher missed.
- Egress allow-lists need more hosts than you remember: the authors listed two, the agent needed ten (it would not boot without a Google project-lookup service), and the rest only surface when a strict deny rule blocks them.
- Local-only success hides packaging bugs: data fixtures were left out of the container, so the cloud deploy would have returned empty results.
- For agent memory, cluster by graph topology (shared entity-relationship signatures), not embeddings, so "blocked on the same refactor" links people two hops apart instead of grouping every engineering update together.

## Links

- [Graphiti (Zep's open-source graph engine)](https://github.com/getzep/graphiti) — Temporal knowledge-graph engine behind Zep's memory and its Observations feature, which writes read-only pattern summaries per cluster and replaces them as evidence changes. (not read: fetch limit)
- [Why Your Agent Remembers Everything and Understands Nothing](https://blog.dailydoseofds.com/p/why-your-agent-remembers-everything) — The newsletter's earlier full breakdown of how the signature-based clustering for Observations works. (not read: fetch limit)
- [Agents CLI](https://github.com/google/agents-cli) — Google's agent development lifecycle toolchain for ADK; `uvx google-agents-cli setup` installs seven skills (ADK patterns, scaffolding, LLM-as-judge evals, Agent Runtime and Cloud Run deploys, Cloud Trace) into coding agents like Claude Code, Cursor, Codex and Antigravity. (not read: fetch limit)
- [Agent Development Kit (ADK) documentation](https://adk.dev/) — Docs for Google's agent framework used to scaffold the agent, its tools and the local web playground. (not read: fetch limit)
- [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents) — Google Cloud's managed platform hosting Agent Runtime, Sessions, Memory Bank, Model Armor and Agent Gateway used in the build. (not read: fetch limit)

## Packages and tools

- [google-agents-cli](https://pypi.org/project/google-agents-cli/) — CLI that injects ADK skills into coding agents and drives scaffold, eval, deploy and governance steps from prompts. · area: ai-llm
- [ADK (Agent Development Kit)](https://adk.dev/) — Google's framework for building agents with tools, sessions and memory. · area: ai-llm
- [Graphiti](https://github.com/getzep/graphiti) — Open-source temporal knowledge graph for agent memory. · area: ai-llm
- [Zep](https://www.getzep.com/) — Agent memory service with background Observations over its context graph. · area: ai-llm
- [Model Armor](https://cloud.google.com/security/products/model-armor) — Google Cloud filter that screens prompts and inputs for injection and jailbreak attempts. · area: security
- [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents) — Routes agent traffic and enforces an egress allow-list. · area: security
- [Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents) — Managed long-term memory for agents deployed on Agent Runtime. · area: ai-llm

## Worth learning next

- Prompt-injection defence in depth: deterministic tools, input screening order, and output checks for agents that read untrusted data.
- Egress control for containers (Kubernetes NetworkPolicy, proxies) and how to discover a service's real outbound dependencies.
- Graph-based memory (knowledge graphs, entity resolution) versus vector retrieval for agents.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/karpathys-full-agentic-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ff22cd81a3cd33)
