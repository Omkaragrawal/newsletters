---
title: "I Built a Serverless Project with the Agent Toolkit for AWS in Minutes"
source: "The AI Cloud Engineers"
date: 2026-09-30
topic: cloud-aws
tags: [aws, mcp, lambda, api-gateway, coding-agents]
link: "https://blog.thecloudengineers.com/p/i-built-a-serverless-project-with"
gmail_thread: "1a0f1a8f68192557"
---

## Summary

A hands-on review of the Agent Toolkit for AWS, which gives coding agents current AWS documentation, curated task "skills", project rule files and an AWS MCP Server with IAM-based controls and CloudWatch monitoring. Set up with `aws configure agent-toolkit` (AWS CLI 2.35+, `uv` for the MCP proxy), it was used to build a REST API with API Gateway in front of Lambda: the agent loaded the serverless skill, picked a supported Python runtime from current docs, created the function, resource, method and integration, added the `lambda:InvokeFunction` permission, and deployed a stage.

## Key takeaways

- Agents working from training data alone pick deprecated runtimes, outdated APIs and over-broad IAM policies; give them current docs and step-by-step procedures.
- The step agents (and people) often miss: API Gateway needs a resource-based `lambda:InvokeFunction` permission, or the API deploys fine but fails when called.
- Route agent AWS actions through an MCP server so you can apply separate IAM limits (for example read-only in production even if the role is broader) and audit them in CloudWatch/CloudTrail.
- Use project rule files to tell the agent to prefer infrastructure as code, consult skills first and check work against current documentation.
- The toolkit is free; you pay for the AWS resources it creates.

## Links

- [I Built a Serverless Project with the Agent Toolkit for AWS](https://blog.thecloudengineers.com/p/i-built-a-serverless-project-with) — the post itself; the toolkit link was a tracking redirect that could not be resolved.

## Packages and tools

- [uv](https://github.com/astral-sh/uv) — Python package and project manager used to run the MCP proxy. · area: cli-terminal
- [AWS Lambda](https://aws.amazon.com/lambda/) — Serverless functions behind the demo API. · area: devops-infra
- [Amazon API Gateway](https://aws.amazon.com/api-gateway/) — Managed REST API front end used in the demo. · area: http-networking

## Worth learning next

- Least-privilege IAM for agent sessions and permission boundaries.
- Defining the same API in CDK or SAM instead of CLI calls.

## Source

- Issue on the web: https://blog.thecloudengineers.com/p/i-built-a-serverless-project-with
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f1a8f68192557)
