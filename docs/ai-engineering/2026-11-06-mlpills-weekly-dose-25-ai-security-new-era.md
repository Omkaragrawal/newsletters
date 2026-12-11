---
title: "Weekly Dose #25 - AI Security Just Entered a New Era"
source: "Machine Learning Pills"
date: 2026-11-06
topic: ai-engineering
tags: [ai-security, agents, kubernetes, gvisor, digest]
link: "https://mlpills.substack.com/p/weekly-dose-25-ai-security-just-entered"
---

## Summary

A weekly AI/ML news digest (1-6 November) framed around what changes for builders. The main items: OpenAI's GPT-6 Cyber and an autonomous Linux kernel research pipeline that reproduced 1,724 vulnerabilities and produced 948 privilege-escalation exploits; the open-weight dense Ripple-65B coding model; Google's Agent Substrate 1.0 for stateful agents on GKE; AlloyDB querying Apache Iceberg tables directly; and GPT Image 2.6. The common thread is that the infrastructure, security boundaries and data systems around models now decide their value.

## Key takeaways

- The kernel research run cost about $1.21M in API credits, roughly $1,279 per working exploit; finding bugs is becoming cheaper than verifying and fixing them, so track time to remediation and false positives, not discovery counts.
- Require reproducible evidence and human validation before accepting AI-generated security findings or patches.
- Ripple-65B (dense, Apache 2.0, 1M context, 12T tokens) reportedly matches much larger open models on TerminalBench; benchmark on your own repository tasks (tool use, tests, long context) and cost per successful task.
- Agent Substrate separates agent identity/state from execution workers: idle agents are snapshotted and their worker returned to a pool, restoring in under 500 ms with up to 10x container density. gVisor, Agent Substrate and OpenRL were donated to the CNCF sandbox.
- Agent economics include idle containers, sandbox startup, state recovery and secrets, not just tokens; measure how long an agent actually executes versus waits.
- AlloyDB (PostgreSQL 18+) can query Iceberg tables in object storage and sync BigQuery tables, reducing copy pipelines between operational and analytical data.

## Worth learning next

- Running sandboxed agent workloads on Kubernetes with gVisor (RuntimeClass) and scale-to-zero.
- Postgres foreign data access to lakehouse formats (Iceberg) for feature or analytics queries.
