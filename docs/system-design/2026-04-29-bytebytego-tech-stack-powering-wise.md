---
title: "The Tech Stack Powering Wise"
source: "ByteByteGo"
date: 2026-04-29
topic: system-design
tags: [case-study, platform-engineering, canary-deployment, kafka, observability, fintech]
link: "https://blog.bytebytego.com/p/the-tech-stack-powering-wise"
gmail_thread: "19dd9e293828f5b5"
---

## Summary

A tour of Wise's engineering platform, based on Wise's own 2025 tech-stack write-up. Wise runs 1,000+ microservices, 700+ Java repos and 40 web apps with 850+ engineers in autonomous squads, held together by an internal platform treated as a product. The article covers the versioned microservice chassis, the rebuilt Kubernetes platform (CRP), Spinnaker canary deployments, direct connections to national payment rails, the Kafka-to-Iceberg data stack, ML and LLM infrastructure, and a unified Grafana LGTM observability stack.

## Key takeaways

- Ship the service chassis as a versioned dependency, not a forkable template: security patches and new defaults then reach every service through a version bump instead of a migration.
- Standardise CI through shared build plugins; rolling out SLSA supply-chain controls became one plugin update across 700+ repos instead of 700 PRs.
- Spinnaker canaries route 5% of traffic to a new version for 30 minutes and check both technical (errors, latency) and business metrics (transaction success); in 2024 this auto-blocked hundreds of releases that would have caused incidents.
- Pre-populating caches for common containers cut build times about 15%, saving 1,000+ hours a month at 500,000 builds.
- Kubernetes platform rebuild: Terraform + RKE2 + Rancher + Helm (replacing JSONNET) + ArgoCD grew from 6 to 20+ clusters; VPA rightsizes CPU and KEDA scales on daily/weekly traffic patterns.
- Data: Kafka (rack-aware standby replicas) feeds an in-house mover into Snowflake, S3 Parquet and Iceberg; Trino federates queries across Iceberg, Snowflake and Kafka; a governance portal tracks where data lives and how it is classified, which drives deletion and audits.
- LLM access goes through one secure gateway to Anthropic, Bedrock, Gemini and OpenAI, so teams experiment without separate credentials or compliance reviews; a custom RAG service adds internal context.
- Run observability on dedicated clusters so a monitoring spike cannot hurt production; Mimir ingests about 6M samples per second and 150M active series for the largest tenant.
- Trade-off: this level of platform investment needs dedicated teams and migration budget, and only pays off past a certain org size.

## Links

- [Wise Tech Stack (2025 update)](https://medium.com/wise-engineering/wise-tech-stack-2025-update-d0e63fe718c7) — Wise Engineering's own description of its stack, the main source for this article. (not read: fetch limit)

## Packages and tools

- [Spinnaker](https://spinnaker.io/) — Continuous delivery platform with automated canary analysis and rollback · area: devops-infra
- [Argo CD](https://github.com/argoproj/argo-cd) — GitOps continuous delivery for Kubernetes · area: devops-infra
- [Helm](https://github.com/helm/helm) — Kubernetes package manager, replaced JSONNET at Wise · area: devops-infra
- [RKE2](https://github.com/rancher/rke2) — Rancher's Kubernetes distribution used for cluster bootstrapping · area: devops-infra
- [KEDA](https://github.com/kedacore/keda) — Event- and schedule-driven autoscaling for Kubernetes · area: devops-infra
- [Envoy](https://github.com/envoyproxy/envoy) — Service proxy run as a managed sidecar · area: http-networking
- [Apache Kafka](https://kafka.apache.org/) — Backbone for async messaging, logs and streaming analytics · area: messaging-queues
- [Apache Iceberg](https://iceberg.apache.org/) — Table format for the S3 data lake, allows schema changes without rewriting data · area: databases-orms
- [Trino](https://trino.io/) — Federated SQL engine across Iceberg, Snowflake and Kafka · area: databases-orms
- [dbt-core](https://github.com/dbt-labs/dbt-core) — SQL transformation workflows · area: databases-orms
- [Apache Airflow](https://airflow.apache.org/) — Workflow orchestration for data and ML pipelines · area: devops-infra
- [MLflow](https://mlflow.org/) — Experiment and model version tracking · area: ai-llm
- [Ray Serve](https://docs.ray.io/en/latest/serve/index.html) — Model serving, base of Wise's prediction service · area: ai-llm
- [Grafana Mimir](https://github.com/grafana/mimir) — Scalable metrics store that replaced Thanos · area: observability
- [Grafana Loki](https://github.com/grafana/loki) — Log aggregation in the LGTM stack · area: observability
- [Grafana Tempo](https://github.com/grafana/tempo) — Distributed tracing backend · area: observability
- [Grafana Pyroscope](https://github.com/grafana/pyroscope) — Continuous profiling, in pilot · area: observability
- [Temporal](https://temporal.io/) — Durable workflow engine used to automate database switchovers and recovery tests · area: devops-infra
- [Chromatic](https://www.chromatic.com/) — Visual regression testing with Storybook · area: testing
- [Tuist](https://tuist.dev/) — Xcode project generation; zero-change iOS builds went from 28s to 2s · area: build-tooling

## Worth learning next

- Design a canary pipeline that gates on a business metric (for example payment success rate), not just error rate and latency.
- Package your Node.js service bootstrap (logging, tracing, Kafka consumer setup, auth) as a versioned internal npm package instead of a template repo.
- Learn KEDA and VPA for scaling Kafka consumers on Kubernetes.

## Source

- Issue on the web: https://blog.bytebytego.com/p/the-tech-stack-powering-wise
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dd9e293828f5b5)
