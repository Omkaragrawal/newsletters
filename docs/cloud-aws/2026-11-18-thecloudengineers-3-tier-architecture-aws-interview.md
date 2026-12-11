---
title: "The One Cloud Interview Question Every Candidate Should Know"
source: "The AI Cloud Engineers"
date: 2026-11-18
topic: cloud-aws
tags: [aws, three-tier-architecture, vpc, serverless, interview-prep]
link: "https://blog.thecloudengineers.com/p/the-one-cloud-interview-question"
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

## Worth learning next

- Security-group chaining and private subnets with NAT/VPC endpoints for Node.js services on ECS or EC2.
- When to choose API Gateway + Lambda vs ALB + containers for a Node.js API.
