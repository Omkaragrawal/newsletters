---
title: "Architecture Weekly #206: Supply Chain Policies, Turning Point for Postgres, Doing Right Things with Agents"
source: "Architecture Weekly"
date: 2026-11-05
topic: architecture
tags: [supply-chain-security, postgres, prompt-injection, observability, kafka]
link: "https://softwarearchitectureweekly.substack.com/p/supply-chain-policies-turning-point"
---

## Summary

A curated weekly list of architecture reading, each item with a short note and a difficulty marker. Highlights are Datadog's use of in-toto attestations to prove every step of a container image build, and a history of how PostgreSQL overtook MySQL in 2023. Follow-ups cover the "lethal trifecta" for agent data leakage, telemetry for coding-agent harnesses, Kafka basics and AI's effect on engineering headcount.

## Key takeaways

- Supply-chain policy enforcement: attach signed attestations (in-toto) to each build step so a container image's provenance can be verified before deploy.
- Postgres became the default database only recently, overtaking MySQL in 2023.
- The lethal trifecta: an agent with access to private data, exposure to untrusted instructions and an outbound channel can be made to leak data; remove at least one leg.
- Coding-agent usage can be exported through an OpenTelemetry collector for per-user, per-skill and per-plugin visibility, not just total token counts.
- Fundamentals like Kafka partitions and topics matter more, not less, when agents propose designs.

## Worth learning next

- Container image signing and provenance (Sigstore/cosign, SLSA, in-toto) in a Docker and Kubernetes pipeline.
- Threat-model an LLM agent in a Node.js backend against the lethal trifecta (data access, untrusted input, egress).
