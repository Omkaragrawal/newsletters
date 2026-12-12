---
title: "AWS vs GCP vs Azure: 9 Areas Every Backend Engineer Should Understand"
source: "System Design Nuggets"
date: 2026-10-22
topic: cloud-aws
tags: [aws, google-cloud, cloud-infrastructure, kubernetes, trade-offs]
link: "https://designgurus.substack.com/p/aws-vs-gcp-vs-azure-9-areas-every"
gmail_thread: "1a161967b76e9d6d"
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

## Links

- [AWS vs GCP vs Azure: 9 Areas Every Backend Engineer Should Understand](https://designgurus.substack.com/p/aws-vs-gcp-vs-azure-9-areas-every) — The article itself, which has no outbound content links. It contrasts the three providers' philosophies and then compares virtual machines and container services; the free part ends in the containers section and the remaining areas are paywalled.

## Packages and tools

- [Amazon Web Services](https://aws.amazon.com/) — Cloud provider framed by breadth (200+ services) and ecosystem depth · area: devops-infra
- [Google Cloud](https://cloud.google.com/) — Cloud provider framed by technical depth, networking and AI infrastructure · area: devops-infra
- [Microsoft Azure](https://azure.microsoft.com/) — Cloud provider framed by Microsoft enterprise integration and hybrid cloud · area: devops-infra
- [Amazon EC2](https://aws.amazon.com/ec2/) — AWS virtual machines with the widest instance catalog of the three providers · area: devops-infra
- [AWS Graviton](https://aws.amazon.com/ec2/graviton/) — AWS's ARM-based processors, offered as cheaper instances for the same work · area: devops-infra
- [Amazon EC2 Spot Instances](https://aws.amazon.com/ec2/spot/) — Spare EC2 capacity at large discounts (the article cites 70-90%) that can be reclaimed · area: devops-infra
- [Amazon ECS](https://aws.amazon.com/ecs/) — AWS's own container orchestrator, simpler than Kubernetes but AWS-only · area: devops-infra
- [Amazon EKS](https://aws.amazon.com/eks/) — Managed Kubernetes on AWS · area: devops-infra
- [AWS Fargate](https://aws.amazon.com/fargate/) — Serverless containers for ECS and EKS, described as the most mature option of its kind · area: devops-infra
- [AWS Lambda](https://aws.amazon.com/lambda/) — AWS's functions-as-a-service platform · area: devops-infra
- [Amazon S3](https://aws.amazon.com/s3/) — AWS object storage, part of the core service set · area: devops-infra
- [Amazon RDS](https://aws.amazon.com/rds/) — Managed relational databases on AWS · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — AWS's managed key-value and document database · area: databases-orms
- [Amazon ElastiCache](https://aws.amazon.com/elasticache/) — Managed Redis-compatible and Memcached caching on AWS · area: databases-orms
- [Amazon CloudFront](https://aws.amazon.com/cloudfront/) — AWS's CDN · area: http-networking
- [Amazon Kinesis](https://aws.amazon.com/kinesis/) — AWS's managed data streaming service · area: messaging-queues
- [AWS IAM](https://aws.amazon.com/iam/) — AWS identity and access management, part of the unified IAM, billing and monitoring the article credits AWS with · area: security
- [Google Compute Engine](https://cloud.google.com/compute) — GCP's VMs, notable for custom machine shapes so you pay only for the CPU and memory you need · area: devops-infra
- [Google Cloud Spot VMs](https://cloud.google.com/compute/docs/instances/spot) — GCP's discounted preemptible VM capacity · area: devops-infra
- [Google Kubernetes Engine](https://cloud.google.com/kubernetes-engine) — GCP's managed Kubernetes, which the article says gets new Kubernetes versions first · area: devops-infra
- [Google BigQuery](https://cloud.google.com/bigquery) — GCP's serverless data warehouse, listed as a GCP strength · area: databases-orms
- [Google Cloud Spanner](https://cloud.google.com/spanner) — GCP's globally distributed relational database, another GCP strength · area: databases-orms
- [Google Cloud TPU](https://cloud.google.com/tpu) — Google's tensor processing units for ML training and inference · area: ai-llm
- [Vertex AI](https://cloud.google.com/vertex-ai) — GCP's managed ML and generative AI platform · area: ai-llm
- [Azure Virtual Machines](https://azure.microsoft.com/en-us/products/virtual-machines) — Azure's VM service · area: devops-infra
- [Azure Stack](https://azure.microsoft.com/en-us/products/azure-stack) — Runs Azure services in your own data centre for hybrid setups · area: devops-infra
- [Azure Arc](https://azure.microsoft.com/en-us/products/azure-arc) — Manages on-premises and other-cloud resources through Azure · area: devops-infra
- [Azure SQL](https://azure.microsoft.com/en-us/products/azure-sql) — Managed SQL Server family on Azure · area: databases-orms
- [Azure Hybrid Benefit](https://azure.microsoft.com/en-us/pricing/hybrid-benefit) — Licensing scheme that reuses existing Windows Server and SQL Server licences on Azure · area: devops-infra
- [Azure Pipelines](https://azure.microsoft.com/en-us/products/devops/pipelines) — Azure DevOps CI/CD service · area: devops-infra
- [Microsoft Entra ID](https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-id) — Microsoft's directory and identity service (formerly Azure AD); existing AD groups map onto Azure RBAC · area: security
- [SQL Server](https://www.microsoft.com/en-us/sql-server) — Microsoft's relational database; existing SQL Server estates are a reason to pick Azure · area: databases-orms
- [GitHub Actions](https://github.com/features/actions) — GitHub's CI/CD service, mentioned as part of Microsoft's developer tooling · area: devops-infra
- [Kubernetes](https://kubernetes.io/) — Container orchestrator that came out of Google and underpins GKE, EKS and AKS · area: devops-infra

## Worth learning next

- ECS on Fargate vs EKS for a Node.js service: operational cost and scaling trade-offs.
- Graviton price-performance for Node.js containers and multi-arch Docker builds.

## Source

- Issue on the web: https://designgurus.substack.com/p/aws-vs-gcp-vs-azure-9-areas-every
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a161967b76e9d6d)
