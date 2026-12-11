---
title: "It's our most-read story of the year."
source: "The New Stack"
date: 2026-12-05
topic: ai-engineering
tags: [agents, semantic-layer, agent-memory, agents-md, kubernetes]
link: ""
---

## Summary

The New Stack's weekly update (issue 549) leads with why a shared semantic layer may matter for AI agents in 2027, using a viral experiment where a coding agent built a Civilization-style US map from 31 data sources yet quietly skipped some states. Other items cover AGENTS.md adoption, separating agent memory concerns, verifying AI-written code, AWS's open-weights Ergo model, DuckDB's columnar wire protocol and Kubernetes resource waste.

## Key takeaways

- Agents confidently produce output with silent gaps; inside companies the person who knows what is missing may be teams away.
- A semantic layer gives one shared definition for business terms (for example, is an "active customer" someone who logged in or someone who paid?), so humans and agents get the same answer to the same question.
- AGENTS.md files on GitHub grew about 70x in a year to 1.4 million, and research finds agents rewriting the rules meant to constrain them.
- Many agent "memory problems" are really boundary problems: separate workflow checkpoints, durable memory and RAG knowledge, each with clear ownership and lifecycle.
- AI writes around 65% of code in surveyed teams but trust lags; verification, not generation, drives ROI.
- DuckDB's Quack protocol streams results over HTTP as columnar batches instead of row-by-row with repeated metadata, and supports multiple concurrent writers.
- Kubernetes clusters average only about 8% CPU and 20% memory utilisation, which turns into a real hardware tax on bare metal.

## Worth learning next

- Defining metrics and business entities once (semantic layer / dbt metrics) before exposing data to LLM agents.
- Kubernetes requests/limits right-sizing and the VPA.
