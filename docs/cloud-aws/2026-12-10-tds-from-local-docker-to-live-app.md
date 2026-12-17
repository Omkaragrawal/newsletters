---
title: "From local Docker to live app"
source: "Towards Data Science"
date: 2026-12-10
topic: cloud-aws
tags: [aws, docker, ecs-fargate, deployments, digest]
link: ""
gmail_thread: "1a25d096a6984d14"
---

## Summary

A TDS Daily digest led by a walkthrough of deploying a containerised FastAPI app on AWS Fargate. The rest of the issue is data science and AI reading: Hansard text analysis, federated learning for generative AI, an ordinal credit-rating model, the quantum computing stack, why more data can make agents less reliable, and what's new in Polars 2.1.

## Key takeaways

- Docker to Fargate path: build the image locally, push it to an ECR repository, create an ECS service with the Fargate launch type in the default cluster, and front it with an Application Load Balancer.
- Most first-deploy failures are port mismatches: the app's listen port, the container port and the target group port must all match (8000 in the example), while the ALB can listen publicly on 80.
- Read CloudWatch logs to debug a task that starts and dies; redeploy after fixing.
- Cost trap: the ALB bills even when no tasks run, and ECR bills for stored images, so tear down demo stacks.
- Federated fine-tuning ships only LoRA adapter updates, with secure aggregation and differential privacy as the privacy layers.

## Links

- [How to Deploy a Docker Data Science App on AWS Fargate](https://towardsdatascience.com/how-to-deploy-a-docker-data-science-app-on-aws-fargate/) — Console-based walkthrough from local image to ECR, an ECS Fargate service and an ALB, with notes on matching ports, CloudWatch debugging and ongoing costs; it skips VPC and security group detail.
- [Hansard Text Analysis Shows How 'Representation' Changed, 1830–1928](https://towardsdatascience.com/hansard-text-analysis-shows-how-representation-changed-18301928/) — TF-IDF analysis of a century of UK parliamentary debates. (not read: from issue text)
- [Federated Learning for Generative AI, Explained](https://towardsdatascience.com/federated-learning-for-generative-ai-explained/) — Explains FedAvg, LoRA adapters as the shared payload, secure aggregation and differential privacy, and the Flower and NVIDIA FLARE frameworks.
- [Build a 7-Grade Shadow Rating Model With Ordinal Logistic Regression](https://towardsdatascience.com/build-a-7-grade-shadow-rating-model-with-ordinal-logistic-regression/) — Tutorial on modelling ordered credit grades. (not read: from issue text)
- [ShipAI: qikly](https://towardsdatascience.com/qikly/) — A project from the TDS showcase of real-world AI work. (not read: from issue text)
- [The Quantum Computing Stack, Explained](https://towardsdatascience.com/the-quantum-computing-stack-explained/) — Editor's pick explaining the layers of a quantum computing system. (not read: from issue text)
- [Why Giving AI Agents More Data Can Actually Make Them Less Reliable](https://thenewstack.io/ai-agent-data-reliability/) — Argues that flooding agents with data hurts reliability and that curated, relevant context works better. (not read: from issue text)
- [What's New in Polars 2.1](https://codecut.insightmediagroup.io/polars-2-1-whats-new) — Rundown of the Polars 2.1 DataFrame release. (not read: from issue text)

## Packages and tools

- [AWS Fargate](https://aws.amazon.com/fargate/) — Serverless compute for ECS tasks, so no EC2 hosts to manage · area: devops-infra
- [Amazon ECR](https://aws.amazon.com/ecr/) — Container image registry the app image is pushed to · area: devops-infra
- [Amazon ECS](https://aws.amazon.com/ecs/) — Container orchestration service running the Fargate service · area: devops-infra
- [Amazon CloudWatch](https://aws.amazon.com/cloudwatch/) — Where the container logs were read to find startup bugs · area: observability
- [FastAPI](https://fastapi.tiangolo.com) — Python web framework of the example app · area: web-frameworks
- [Polars](https://pola.rs) — DataFrame library; version 2.1 covered in an editor's pick · area: utilities

## Worth learning next

- Do the same deploy with infrastructure as code (CDK or Terraform) including VPC, security groups and health checks, for a Node.js service.
- ECS service autoscaling and ALB health check tuning, plus a cost comparison with App Runner and Lambda containers.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25d096a6984d14)
