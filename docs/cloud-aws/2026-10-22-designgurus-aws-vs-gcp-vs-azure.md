---
title: "AWS vs GCP vs Azure: 9 Areas Every Backend Engineer Should Understand"
source: "System Design Nuggets"
date: 2026-10-22
topic: cloud-aws
tags: [aws, google-cloud, cloud-infrastructure, kubernetes, trade-offs]
link: "https://designgurus.substack.com/p/aws-vs-gcp-vs-azure-9-areas-every"
---

## Summary

A comparison of the three big cloud providers aimed at backend engineers and system design interviews. It frames each provider by philosophy (AWS: breadth and ecosystem, GCP: technical depth and AI infrastructure, Azure: Microsoft enterprise integration and hybrid cloud) and then compares compute and containers in detail. The core message is to choose a provider against specific workload requirements rather than habit, vendor relationships or inertia.

## Key takeaways

- AWS has 200+ services, so almost any architecture can stay inside one provider with unified IAM, billing and monitoring, but service quality varies and the catalog adds decision overhead; community answers and tooling are AWS-first.
- GCP strengths: Kubernetes heritage (GKE gets new versions first), BigQuery, Spanner, a fast private backbone between regions, TPUs and Vertex AI; weaknesses are narrower breadth, weaker enterprise support and a history of discontinued products.
- Azure wins where Microsoft 365, Active Directory and SQL Server are already in place (SSO, AD groups to RBAC, Hybrid Benefit licensing) and for hybrid setups via Azure Stack and Azure Arc.
- VMs: AWS has the widest instance catalog plus Graviton ARM instances and mature Spot (70-90% off); GCP offers custom machine shapes to avoid paying for unused CPU or memory.
- Containers: AWS offers ECS (simpler, AWS-only), EKS (managed Kubernetes) and Fargate (the most mature serverless containers).
- In interviews, justify the provider by workload fit (AI-heavy, enterprise identity, hybrid constraints, ecosystem needs) rather than naming a default.

## Worth learning next

- ECS on Fargate vs EKS for a Node.js service: operational cost and scaling trade-offs.
- Graviton price-performance for Node.js containers and multi-arch Docker builds.
