---
title: "The AI Skills an AWS Solutions Architect Needs in 2027"
source: "The AI Cloud Engineers"
date: 2026-12-16
topic: cloud-aws
tags: [aws, amazon-bedrock, agentcore, rag, interview-prep, agents]
link: "https://blog.thecloudengineers.com/p/the-ai-skills-an-aws-solutions-architect"
gmail_thread: "1a27e67986657f0e"
---

## Summary

An AWS solutions architect explains what "GenAI experience" means in architect job descriptions (use AI, build with it, run it in production), the concepts to explain with a trade-off each, and a ten-step learning project: a shoe-store shopping assistant on Amazon Bedrock and Bedrock AgentCore. It ends with how to answer AI interview questions with a concept, a trade-off and a STAR story.

## Key takeaways

- The model is never the security boundary: take the customer ID from the verified token (Cognito JWT checked by AgentCore Identity), not from the conversation, and have the tool (a GetOrder Lambda) enforce it, or a prompt injection can fetch someone else's order.
- Send the smallest relevant context: RAG, memory, conversation trimming and prompt caching all exist for this; sending a whole catalogue per message costs thousands of tokens and often gives worse answers.
- RAG vs fine-tuning: RAG changes what the model knows (prices, stock, policy, with citations); fine-tuning changes how it behaves (tone, format). Start with prompting and RAG, measure, fine-tune only for a remaining behaviour gap.
- Don't use an agent when a fixed workflow will do; every step is a model call, so Step Functions is cheaper and more predictable for deterministic flows.
- Agent hosting trade-off: Lambda's 15-minute limit and lack of per-session isolation make it a weak agent host; AgentCore Runtime gives isolated microVM sessions up to eight hours and bills active CPU, not time spent waiting on the model.
- Quiet production failures: stale knowledge bases without sync, asynchronously extracted long-term memory, agents looping on a failing tool (cap steps, hand off to a human), and prompt changes that lower quality silently, so put evals in CI/CD as a release gate.
- Learn by building one project and adding one service per step: Converse API, Knowledge Base, Strands agent, Runtime, Gateway (Lambda as MCP tool), Memory, Identity plus Guardrails, Evaluations, Observability, then IaC and CI/CD.

## Links

- [The AI Skills an AWS Solutions Architect Needs in 2027](https://blog.thecloudengineers.com/p/the-ai-skills-an-aws-solutions-architect) — The post itself, with no outbound links: AI concepts mapped to AWS services, a ten-step Bedrock and AgentCore build with its architecture flow, and sample interview answers for RAG vs fine-tuning and day-to-day GenAI use.

## Packages and tools

- [Amazon Bedrock](https://aws.amazon.com/bedrock/) — Managed access to foundation models through one API, with the Converse API, Knowledge Bases, Guardrails, prompt caching, Intelligent Prompt Routing and cross-Region inference. · area: ai-llm
- [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) — Production runtime for agents: Runtime, Gateway, Memory, Identity and Policy, Evaluations and Observability. · area: ai-llm
- [Strands Agents](https://strandsagents.com/) — Model-agnostic open-source agent SDK used as the default agent framework. · area: ai-llm
- [LangGraph](https://www.langchain.com/langgraph) — Graph-based agent framework for explicit control over agent flow. · area: ai-llm
- [Amazon Cognito](https://aws.amazon.com/cognito/) — User sign-in issuing the JWT that the agent trusts for identity. · area: security
- [AWS Step Functions](https://aws.amazon.com/step-functions/) — Workflow orchestration, the better choice when a fixed workflow does the job. · area: devops-infra
- [Amazon S3 Vectors](https://aws.amazon.com/s3/features/vectors/) — Vector storage option for customer-managed knowledge bases. · area: databases-orms
- [pgvector](https://github.com/pgvector/pgvector) — Postgres vector extension, an alternative store on Aurora PostgreSQL. · area: databases-orms

## Worth learning next

- Build the Bedrock Converse API plus Knowledge Base steps in a small Node.js service, then add a Lambda tool behind AgentCore Gateway.
- Token-derived identity for agent tools: pass the verified user to tools out of band, never via the prompt.

## Source

- Issue on the web: https://blog.thecloudengineers.com/p/the-ai-skills-an-aws-solutions-architect
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27e67986657f0e)
