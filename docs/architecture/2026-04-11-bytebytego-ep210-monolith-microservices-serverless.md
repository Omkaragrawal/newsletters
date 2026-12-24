---
title: "EP210: Monolithic vs Microservices vs Serverless"
source: "ByteByteGo"
date: 2026-04-11
topic: architecture
tags: [microservices, monolith, serverless, mcp, aws, jwt]
link: "https://blog.bytebytego.com/p/ep210-monolithic-vs-microservices"
gmail_thread: "19d7d2e554332481"
---

## Summary

ByteByteGo's weekly system design refresher with five short explainers. It compares monoliths, microservices and serverless and argues most real systems mix them; compares letting AI agents call tools through a CLI versus MCP across six dimensions; summarises the landscape of five major coding agents; walks through the small set of AWS services most production systems actually use; and explains the three parts of a JWT. The QA Wolf sponsor slot is left out. The issue has no outside content links.

## Key takeaways

- Most production systems are hybrids: a monolith at the core, a few services split out where independent scaling or deploys are needed, and serverless added later for notifications or background jobs.
- Microservices buy independent deploys and scaling at the cost of service discovery, distributed tracing and request routing; serverless trades server management for cold starts, harder debugging across stateless functions and cloud lock-in.
- CLI vs MCP for agents: CLI uses no schema tokens, matches what models saw in training and chains with pipes (`gh | jq | grep`) in one call; MCP costs context for its JSON schemas but brings per-user OAuth, persistent connections and structured audit logs, which matter in multi-user, governed settings.
- A typical AWS request path is API Gateway, ALB, Lambda or ECS, DynamoDB, ElastiCache; CloudWatch, IAM and KMS get attention only when things break, and database and integration choices (SQS queueing vs SNS fan-out vs EventBridge routing) are the hardest to reverse.
- A JWT is header (type and algorithm), payload (claims) and signature; the signature makes tampering detectable but the payload is only encoded, not encrypted, so never put secrets in it.

## Packages and tools

- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — Google's free terminal coding agent, cited at the free end of agent pricing. · area: ai-llm
- [Deep Agents](https://github.com/langchain-ai/deepagents) — LangChain's open-source agent harness, also cited as free. · area: ai-llm
- [gh](https://cli.github.com/) — GitHub CLI, the example of an agent chaining CLI tools with pipes. · area: cli-terminal
- [jq](https://jqlang.org/) — Command-line JSON processor used in the CLI chaining example. · area: cli-terminal

## Worth learning next

- For a Node.js backend on AWS, write down which pieces would stay in the monolith and which you'd split out or move to Lambda, and why.
- Decide when an internal tool should be exposed to agents as a CLI versus an MCP server, using the auth and audit trade-offs above.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep210-monolithic-vs-microservices
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d7d2e554332481)
