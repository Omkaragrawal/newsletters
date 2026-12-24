---
title: "Multi-Agent Architectures, Clearly Explained"
source: "System Design One"
date: 2026-04-30
topic: ai-engineering
tags: [multi-agent, agent-architecture, agent-orchestration, agent-design]
link: "https://newsletter.systemdesign.one/p/multi-agent-system"
gmail_thread: "19ddd65d0111c758"
---

## Summary

Neo Kim's issue #143 explains when a single agent stops being enough and how multi-agent systems are shaped. A single agent has one context window, one tool set and one loop; you split only when you hit context overflow, need parallelism or need specialised tools and permissions. The free part covers three centrally coordinated architectures with real examples: orchestrator-worker (Anthropic's research system), pipeline (Stripe's business verification) and hierarchical (IBM watsonx Orchestrate). The decentralised patterns (swarm, mesh, handoffs), coordination protocols, costs, security risks and a Spotify case study are behind the paywall.

## Key takeaways

- Most multi-agent failures come from splitting too early or picking the wrong shape, not from a weak model; stay with one agent unless context overflow, parallel independent work or conflicting tool/permission needs force a split.
- A single agent can go far: Cognition's Devin handled 5 million lines of COBOL across 500 GB of repos and raised its PR merge rate from 34% to 67%.
- Orchestrator-worker: a lead agent splits work and calls workers as tools; Anthropic's research system (Opus lead, 2-10+ Sonnet workers) beat single-agent Opus by 90.2% on an internal eval and cut query time by up to 90%, but the lead is a throughput bottleneck (3 s per call caps it near 7 tasks/s) and vague task splits make workers duplicate searches.
- Pipeline: a fixed DAG where each stage has a defined output contract ("rails"); Stripe cut average handling time by 26% with 96% of outputs rated helpful and a full decision trail. Latency adds up per stage, but every failure traces to one step, which suits regulated workflows.
- Hierarchical: managers delegate to sub-managers and workers, so no agent needs the whole context, but detail gets summarised away at each level going up.
- Centralised patterns are easier to debug; decentralised ones (swarm on a shared blackboard such as Redis, mesh, handoffs) survive partial failures better.

## Links

- [Multi-Agent Architectures, Clearly Explained](https://newsletter.systemdesign.one/p/multi-agent-system) — The full post; swarm, mesh and handoff patterns, MCP vs A2A, shared vs isolated state, cost and security risks, and the Spotify ad-planning case study (15 minutes down to 5 seconds) are for paid members. (not read: paywall)

## Packages and tools

- [IBM watsonx Orchestrate](https://www.ibm.com/products/watsonx-orchestrate) — Enterprise agent platform with a supervisor routing across 80+ domain agents, used as the hierarchical example. · area: ai-llm
- [Devin](https://devin.ai/) — Cognition's single-agent coding system cited for the COBOL migration. · area: ai-llm

## Worth learning next

- Designing stage contracts (typed outputs) between agents, the same way you design service boundaries in a backend pipeline.
- Shared-state coordination (blackboard on Redis or a DB table) and how it relates to queue-based workers you already run with Kafka.
- MCP vs A2A for agent-to-tool and agent-to-agent communication.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/multi-agent-system
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ddd65d0111c758)
