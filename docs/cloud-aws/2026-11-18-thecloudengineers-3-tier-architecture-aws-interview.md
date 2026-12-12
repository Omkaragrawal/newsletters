---
title: "The One Cloud Interview Question Every Candidate Should Know"
source: "The AI Cloud Engineers"
date: 2026-11-18
topic: cloud-aws
tags: [aws, three-tier-architecture, vpc, serverless, interview-prep]
link: "https://blog.thecloudengineers.com/p/the-one-cloud-interview-question"
gmail_thread: "1a1ee378a50831ab"
---

## Summary

A former AWS interviewer explains how to answer "How would you build a 3-tier architecture on AWS?". It covers the presentation, application and data tiers, two common AWS implementations (ALB/EC2/RDS and S3+CloudFront/API Gateway/Lambda/DynamoDB), and a STAR-structured sample answer focused on networking and security boundaries.

## Key takeaways

- Separate tiers so each can scale and be secured independently (e.g. scale app servers without touching the DB).
- Traditional: ALB in public subnets, EC2 Auto Scaling Group in private subnets, Multi-AZ RDS in private DB subnets, VPC spanning at least two AZs.
- Serverless: S3 + CloudFront frontend, API Gateway invoking Lambda, DynamoDB for data.
- Chain security groups: ALB accepts HTTPS from the internet, EC2 accepts only from the ALB's SG, RDS accepts only from the EC2 SG.
- Add CloudWatch monitoring and IAM roles rather than static credentials.
- Interviewers look for why components fit together, not a long list of services.

## Links

- [The One Cloud Interview Question Every Candidate Should Know](https://blog.thecloudengineers.com/p/the-one-cloud-interview-question) — The article itself, which has no outbound content links beyond paid-tier promos: it defines the three tiers, gives a traditional and a serverless AWS build, and models a STAR answer built around a two-AZ VPC and chained security groups.

## Packages and tools

- [Elastic Load Balancing](https://aws.amazon.com/elasticloadbalancing/) — The Application Load Balancer in public subnets is the presentation-tier entry point in the traditional design · area: devops-infra
- [Amazon EC2](https://aws.amazon.com/ec2/) — Virtual machines in private subnets running the application tier, scaled by an Auto Scaling Group · area: devops-infra
- [Amazon EC2 Auto Scaling](https://aws.amazon.com/ec2/autoscaling/) — Adds and removes application instances as traffic changes · area: devops-infra
- [Amazon RDS](https://aws.amazon.com/rds/) — Managed relational database in private subnets, Multi-AZ, for the data tier · area: databases-orms
- [Amazon VPC](https://aws.amazon.com/vpc/) — Private network spanning two or more Availability Zones with public, private and database subnets · area: devops-infra
- [Amazon S3](https://aws.amazon.com/s3/) — Object storage hosting the static frontend in the serverless design · area: devops-infra
- [Amazon CloudFront](https://aws.amazon.com/cloudfront/) — CDN distributing the S3-hosted frontend · area: devops-infra
- [Amazon API Gateway](https://aws.amazon.com/api-gateway/) — Receives API requests and invokes Lambda in the serverless design · area: devops-infra
- [AWS Lambda](https://aws.amazon.com/lambda/) — Functions holding the business logic in the serverless design · area: devops-infra
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Managed NoSQL database for the serverless data tier · area: databases-orms
- [Amazon CloudWatch](https://aws.amazon.com/cloudwatch/) — Monitoring for the whole stack · area: observability
- [AWS IAM](https://aws.amazon.com/iam/) — IAM roles give the instances secure access to other AWS resources · area: security

## Worth learning next

- Security-group chaining and private subnets with NAT/VPC endpoints for Node.js services on ECS or EC2.
- When to choose API Gateway + Lambda vs ALB + containers for a Node.js API.

## Source

- Issue on the web: https://blog.thecloudengineers.com/p/the-one-cloud-interview-question
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ee378a50831ab)
