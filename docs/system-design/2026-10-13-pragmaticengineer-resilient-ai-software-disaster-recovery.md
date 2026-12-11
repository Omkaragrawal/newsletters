---
title: "Building resilient AI-powered software, and planning for when things go wrong"
source: "The Pragmatic Engineer"
date: 2026-10-13
topic: system-design
tags: [resilience, disaster-recovery, reliability, llm-routing, ai-cost]
link: "https://newsletter.pragmaticengineer.com/p/building-resilient-systems"
---

## Summary

This deep dive is a set of excerpts from Sam Newman's book on building resilient distributed systems, covering disaster recovery and the resilience of software that depends on AI models. It defines recovery point objective (how much data you can lose) and recovery time objective (how long you can be down), and explains why they are hard to treat as SLOs. It then walks through four DR patterns of rising cost and complexity: backup and restore, pilot light, warm failover and multisite active-active. A newer concern is that GPU and memory shortages mean you cannot assume spare cloud capacity will be there during a regional outage. The AI chapters argue for graceful degradation, backup model vendors, evals to catch silent model changes, careful timeouts for variable LLM latency, and visible AI spend.

## Key takeaways

- RPO bounds data loss and RTO bounds downtime; driving either towards zero raises cost and complexity sharply, so set them per workload with stakeholders.
- Different parts of one system can use different DR patterns, e.g. payments on warm failover and sign-up on backup and restore.
- Pilot light only saves money on public cloud; if you own the standby hardware, keep it warm and use it.
- Automate and regularly test the failover path; reuse the same infrastructure-as-code for primary and failover sites.
- Capacity is not guaranteed in a region-wide outage: reserve capacity, prioritise critical services, or run spare infrastructure and use it for load tests in the meantime.
- Treat LLM providers as flaky dependencies: degrade gracefully, keep a second route to the same model family, and be careful mixing vendors in one flow since any one outage breaks it.
- LLM latency varies widely, so base timeouts on expected output size or watch the stream for the first token instead of a fixed deadline.

## Worth learning next

- Implement a model-provider fallback and first-token timeout in a Node.js service calling an LLM API, with metrics per provider.
- Map the four DR patterns onto AWS (backups to another region, pilot light with replicated RDS/Aurora, warm standby, active-active with DynamoDB global tables) and estimate RPO/RTO for each.
