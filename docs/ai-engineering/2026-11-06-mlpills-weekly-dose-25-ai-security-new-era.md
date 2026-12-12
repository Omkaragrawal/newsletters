---
title: "Weekly Dose #25 - AI Security Just Entered a New Era"
source: "Machine Learning Pills"
date: 2026-11-06
topic: ai-engineering
tags: [ai-security, agents, kubernetes, gvisor, digest]
link: "https://mlpills.substack.com/p/weekly-dose-25-ai-security-just-entered"
gmail_thread: "1a1b154cd59e9071"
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

## Links

- [OpenAI on GPT-6 Cyber](https://x.com/OpenAI/status/2118390190246879554) — Embedded announcement of GPT-6 Cyber for authorised security research, alongside the Linux kernel run that reproduced 1,724 vulnerabilities and produced 948 working exploits; access is restricted to approved organisations. (not read: failed)
- [Ricursive on Ripple-65B Preview](https://x.com/RicursiveAI/status/2118046765857546733) — Embedded release post for Ripple-65B Preview, a dense 65B open-weight coding model under Apache 2.0 with a 1M-token context. (not read: failed)
- [Google Open Source on Agent Substrate and the CNCF donation](https://x.com/GoogleOSS/status/2118389128437850450) — Embedded post on Agent Substrate 1.0 for stateful agents on GKE and the donation of Agent Substrate, gVisor and OpenRL to the CNCF sandbox. (not read: failed)
- [Google Cloud on AlloyDB and Iceberg](https://x.com/googlecloud/status/2118148546373259331) — Embedded post on AlloyDB for PostgreSQL querying Apache Iceberg tables in object storage, plus BigQuery-to-AlloyDB sync. (not read: failed)
- [OpenAI Developers on GPT Image 2.6](https://x.com/OpenAIDevs/status/2118124753340756055) — Embedded launch post for the GPT-Image-2.6 Flare and Sunburst models with markup-guided editing, SVG and GIF output and a complexity setting. (not read: failed)

## Packages and tools

- [gVisor](https://github.com/google/gvisor) — Application kernel that sandboxes containers; part of Agent Substrate's isolation story and now donated to the CNCF sandbox. · area: security
- [AlloyDB for PostgreSQL](https://cloud.google.com/alloydb) — Google's managed PostgreSQL-compatible database; previews direct queries over Iceberg tables (PostgreSQL 18+), makes BigQuery sync GA and adds a scale-to-zero AlloyDB Express preview. · area: databases-orms
- [Apache Iceberg](https://iceberg.apache.org/) — Open table format for lakehouse data in object storage, now queryable directly from AlloyDB. · area: databases-orms
- [Google Kubernetes Engine](https://cloud.google.com/kubernetes-engine) — Managed Kubernetes on which Agent Substrate 1.0 became generally available as a managed capability. · area: devops-infra

## Worth learning next

- Running sandboxed agent workloads on Kubernetes with gVisor (RuntimeClass) and scale-to-zero.
- Postgres foreign data access to lakehouse formats (Iceberg) for feature or analytics queries.

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-25-ai-security-just-entered
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1b154cd59e9071)
