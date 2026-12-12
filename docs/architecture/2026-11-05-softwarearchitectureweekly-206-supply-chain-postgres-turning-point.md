---
title: "Architecture Weekly #206: Supply Chain Policies, Turning Point for Postgres, Doing Right Things with Agents"
source: "Architecture Weekly"
date: 2026-11-05
topic: architecture
tags: [supply-chain-security, postgres, prompt-injection, observability, kafka]
link: "https://softwarearchitectureweekly.substack.com/p/supply-chain-policies-turning-point"
gmail_thread: "1a1a7f8070133943"
---

## Summary

A curated weekly list of architecture reading, each item with a short note and a difficulty marker. Highlights are Datadog's use of in-toto attestations to prove every step of a container image build, and a history of how PostgreSQL overtook MySQL in 2023. Follow-ups cover the "lethal trifecta" for agent data leakage, telemetry for coding-agent harnesses, Kafka basics and AI's effect on engineering headcount.

## Key takeaways

- Supply-chain policy enforcement: attach signed attestations (in-toto) to each build step so a container image's provenance can be verified before deploy.
- Postgres became the default database only recently, overtaking MySQL in 2023.
- The lethal trifecta: an agent with access to private data, exposure to untrusted instructions and an outbound channel can be made to leak data; remove at least one leg.
- Coding-agent usage can be exported through an OpenTelemetry collector for per-user, per-skill and per-plugin visibility, not just total token counts.
- Fundamentals like Kafka partitions and topics matter more, not less, when agents propose designs.

## Links

- [Beyond container image signing: How we enforce software supply chain policies at Datadog](https://www.datadoghq.com/blog/engineering/software-supply-chain-policy-enforcement/) — Datadog describes Turnstile, its internal system that creates signed, tamper-evident attestations for each build step and checks policy at deploy time, going beyond plain image signing and built on open frameworks such as in-toto.
- [What was the turning point for Postgres?](https://planetscale.com/blog/what-was-the-turning-point-for-postgres) — PlanetScale traces Postgres's rise past MySQL around 2023 to Heroku making it the default in 2011, JSONB in 2013 and 2014, its extensible design dating back to 1986, and heavy cloud investment.
- [How to build a Software Factory and not screw up. Part 2: Doing the right thing](https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and-14e) — The author's second part, on "doing the right things": clear task definitions and formal acceptance criteria for AI, resolving ambiguity before work starts, and ticket templates.
- [The Lethal Trifecta](https://blog.alexewerlof.com/p/lethal-trifecta) — Explains Simon Willison's idea that an agent with untrusted input, access to private data and a way to send data out can be made to leak, and covers mitigations such as compartmentalisation, least privilege and short-lived authorisation.
- ["Dev X used 200k tokens with Opus" is not telemetry](https://tine.staric.net/blog/2026/harness-telemetry/) — Shows how to send Claude Code and GitHub Copilot telemetry through an OpenTelemetry collector into Application Insights to see which plugins, skills and MCP servers people use.
- [Where is all the new, good software?](https://www.natemeyvis.com/where-is-all-the-new-good-software/) — Argues the improvements are real but uneven: adoption varies, organisational politics gets in the way, and much new software is personal, short-lived or private, so it is hard to see.
- [System Design - Apache Kafka Basics](https://javarevisited.substack.com/p/system-design-apache-kafka-basics) — An interview-oriented primer on Kafka topics, partitions and consumer groups.
- [The CTO’s Hybrid Headcount](https://www.ctosub.com/p/the-ctos-hybrid-headcount) — Proposes estimating effective team capacity as people times one plus a delegation ratio to agents, E = P x (1 + a).

## Packages and tools

- [in-toto](https://in-toto.io/) — CNCF framework for signed metadata about each step of a software supply chain. · area: security
- [PostgreSQL](https://www.postgresql.org/) — Open-source relational database whose rise the PlanetScale post explains. · area: databases-orms
- [MySQL](https://www.mysql.com/) — Relational database that Postgres overtook in popularity. · area: databases-orms
- [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/) — Vendor-neutral pipeline for receiving and exporting telemetry, used here for coding-agent usage data. · area: observability
- [Azure Application Insights](https://learn.microsoft.com/en-us/azure/azure-monitor/app/app-insights-overview) — Azure's application monitoring service used as the telemetry backend. · area: observability
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent whose usage is tracked through OpenTelemetry. · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — GitHub's coding assistant, the second harness in the telemetry post. · area: ai-llm
- [Apache Kafka](https://kafka.apache.org/) — Distributed event streaming platform covered in the system design primer. · area: messaging-queues

## Worth learning next

- Container image signing and provenance (Sigstore/cosign, SLSA, in-toto) in a Docker and Kubernetes pipeline.
- Threat-model an LLM agent in a Node.js backend against the lethal trifecta (data access, untrusted input, egress).

## Source

- Issue on the web: https://softwarearchitectureweekly.substack.com/p/supply-chain-policies-turning-point
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a7f8070133943)
