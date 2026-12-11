---
title: "$81 billion"
source: "The New Stack"
date: 2026-11-21
topic: llm-usage
tags: [coding-agents, llm-cost, agent-harness, kubernetes]
link: ""
---

## Summary

The New Stack's weekly update (issue 547), framed around the value and cost of AI. The editor's note compares what different models cost to reach the same result on coding and incident-investigation tests, and the essential reads cover how much an agent harness shapes benchmark scores, long-running autonomous coding agents, AI-found Linux security flaws, Postgres/ClickHouse integration and automated Kubernetes right-sizing.

## Key takeaways

- Cost per result matters: in one comparison, two frontier models produced the same scores over nine runs, but one cost about 4x more ($8.98 vs $2.29) and took twice as long.
- Cheaper specialised coding models can reach most of a frontier model's performance at a fraction of the price, but may not suit long-running agent work.
- The harness changes the score: one model went from 12.8% standalone to 39% inside an agent harness on the same benchmark.
- "Harness engineering" means giving coding agents tests, feedback loops and guardrails so they catch their own mistakes before human review; model review is for what tests cannot answer (right approach, missed cases).
- Kubernetes right-sizing driven by eBPF telemetry can be automated within bounds that engineers set.

## Worth learning next

- Building a harness for coding agents on a Node.js repo: fast tests, lint, type checks the agent can run itself.
- Tracking cost per completed task, not just per token, when choosing models.
