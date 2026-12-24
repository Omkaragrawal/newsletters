---
title: "EP196: Cloud Load Balancer Cheat Sheet"
source: "ByteByteGo"
date: 2026-01-03
topic: cloud-aws
tags: [load-balancing, cqrs, docker, aws-lambda, serverless, containers]
link: "https://blog.bytebytego.com/p/ep196-cloud-load-balancer-cheat-sheet"
gmail_thread: "19b84b66d62fadb7"
---

## Summary

A weekly system-design refresher with five short visual explainers: a cheat sheet of load balancer types across cloud providers, how CQRS splits the write and read paths, Docker's client/daemon/registry architecture, six practical AWS Lambda application patterns, and containerization from Dockerfile build to runtime. Each item is a one-diagram overview rather than a deep dive.

## Key takeaways

- Choose a cloud load balancer by traffic pattern (L4 vs L7, internal vs external, global vs regional), scaling needs and security features; the cheat sheet maps these choices across providers.
- CQRS: commands go through a handler and domain model into a write store (optionally an event store), events update read projections asynchronously, and queries hit only the precomputed read store — so reads are eventually consistent with writes.
- Docker is three parts: the client sends build/pull/run/push to the daemon over the Docker API; the daemon on the host manages images, containers, networks and volumes; registries store images.
- Six Lambda patterns: on-demand media transformation from S3, fan-out to multiple formats via SNS, real-time processing of Kinesis streams, change data capture from DynamoDB Streams, serverless image pipelines orchestrated by Step Functions, and Lambda as a database "stored procedure" trigger.
- Containers share the host kernel while isolating filesystem, processes and network, which is why they are lighter than VMs; engines like Docker, containerd, CRI-O and Podman manage lifecycle, networking and resource limits.

## Packages and tools

- [Docker](https://www.docker.com) — Container platform whose client, daemon and registry roles are explained · area: devops-infra
- [containerd](https://containerd.io/) — Industry-standard container runtime listed as an alternative engine · area: devops-infra
- [CRI-O](https://cri-o.io/) — Lightweight Kubernetes-focused container runtime · area: devops-infra
- [Podman](https://podman.io/) — Daemonless container engine compatible with Docker commands · area: devops-infra
- [AWS Lambda](https://aws.amazon.com/lambda/) — Serverless functions behind the six application patterns · area: devops-infra
- [Amazon SNS](https://aws.amazon.com/sns/) — Pub/sub used to fan out one source into several formats · area: messaging-queues
- [Amazon Kinesis](https://aws.amazon.com/kinesis/) — Streaming service paired with Lambda for real-time processing · area: messaging-queues
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Its streams trigger Lambda for change data capture · area: databases-orms
- [AWS Step Functions](https://aws.amazon.com/step-functions/) — Workflow orchestration for multi-step serverless image processing · area: devops-infra

## Worth learning next

- ALB vs NLB vs API Gateway for Node.js services on AWS, including health checks and connection draining.
- Implementing CQRS read projections from Kafka or DynamoDB Streams and handling eventual consistency in the API.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep196-cloud-load-balancer-cheat-sheet
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b84b66d62fadb7)
