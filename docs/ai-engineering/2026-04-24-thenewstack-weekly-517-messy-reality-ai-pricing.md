---
title: "The messy reality of AI pricing"
source: "The New Stack"
date: 2026-04-24
topic: ai-engineering
tags: [agent-harness, llm-cost, postgres, kubernetes, weekly-digest]
link: ""
gmail_thread: "19dbf954122d59e8"
---

## Summary

The New Stack's Friday issue 517. The most-read story was Janakiram MSV's report that Anthropic, OpenAI, Google and Microsoft all treat the agent harness (the software layer that runs and manages agents) as the product, yet price it very differently: Anthropic charges about $0.08 per session-hour for a managed harness while OpenAI open-sources its version. Also popular: Anthropic's Claude Design entering Figma and Canva's space, rivals targeting Claude's desktop presence, why Postgres wants NVMe for its write path and S3 for everything cold, and Anthropic weighing removing Claude Code from its cheapest plan. A Makers episode has AWS's Jesse Butler on making Kubernetes "invisible", and a GitHub/Microsoft quote notes agentic workflows have changed Copilot's compute demands.

## Key takeaways

- Agent harness pricing forces a build-or-buy choice: a managed harness billed per session-hour gives predictable cost and no ops; an open-source harness avoids the meter but you run and scale the infrastructure yourself.
- Put Postgres WAL on low-latency local NVMe because commit latency is bound by WAL flush, and push backups, archives and cold data to S3 where cost per GB matters more than latency.
- Agentic use changes the cost profile of AI products: long-running, tool-calling sessions consume far more compute than chat completions, which is driving plan changes such as Anthropic pausing Claude Code for new Pro subscribers.
- AWS's EKS direction (Karpenter for node autoscaling, Kro for composing resources, Cedar for policy) aims to hide cluster mechanics so teams deal with apps, not nodes.

## Links

- [Anthropic, OpenAI, Google, and Microsoft agree that the harness is the product. They disagree on the price](https://thenewstack.io/ai-agent-harness-pricing-split/) — Janakiram MSV compares the vendors' agent harness offerings and their billing models, from per-session-hour managed runtimes to open-source releases. (not read: fetch limit)
- Anthropic's move into the design space with Claude Design — Coverage of Anthropic's design tool pitched against Figma and Canva. (not read: link not resolved)
- Google and OpenAI target Claude's desktop presence — How rivals are using Anthropic's recent launch friction to push their own desktop apps. (not read: link not resolved)
- [Why Postgres wants NVMe on the hot path, and S3 everywhere else](https://thenewstack.io/postgres-nvme-s3-storage/) — Explains why WAL flush latency needs fast local NVMe while S3 suits backups and cold storage. (not read: fetch limit)
- Anthropic is considering removing Claude Code from its cheapest plan — Demand has led Anthropic to pause access for new Pro subscribers while it rethinks pricing. (not read: link not resolved)
- The New Stack Makers: Can you make Kubernetes invisible? — Interview with Jesse Butler, principal PM for Amazon EKS, recorded at KubeCon + CloudNativeCon Europe 2026 in Amsterdam. (not read: link not resolved)
- GitHub Copilot compute demands quote (Joe Binder, Microsoft) — Agentic workflows have fundamentally changed Copilot's compute needs. (not read: link not resolved)
- 3 steps to escaping the "break-fix" trap; What engineering leaders get wrong about data stack consolidation — Two partner reads on automating operations and on hidden architectural debt from consolidating data tools. (not read: link not resolved)

## Packages and tools

- [Karpenter](https://github.com/kubernetes-sigs/karpenter) — Kubernetes node autoscaler discussed in the EKS episode · area: devops-infra
- [Kro](https://github.com/kubernetes-sigs/kro) — Kube Resource Orchestrator for composing Kubernetes resources into reusable APIs · area: devops-infra
- [Cedar](https://github.com/cedar-policy/cedar) — Policy language and engine for authorization · area: security
- [PostgreSQL](https://www.postgresql.org/) — Database whose storage split (NVMe for WAL, S3 for cold data) is explained · area: databases-orms
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent whose place in Anthropic's cheapest plan is under review · area: ai-llm

## Worth learning next

- Postgres WAL internals and how commit latency depends on fsync (synchronous_commit, wal_writer settings).
- Cost model for running agents: per-session runtime versus self-hosted harness on Kubernetes.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dbf954122d59e8)
