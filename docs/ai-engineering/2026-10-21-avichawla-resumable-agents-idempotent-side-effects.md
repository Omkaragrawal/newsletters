---
title: "The Next Step After Karpathy's Agentic Engineering"
source: "Daily Dose of Data Science"
date: 2026-10-21
topic: ai-engineering
tags: [durable-execution, human-in-the-loop, idempotency, rag, agents]
link: "https://blog.dailydoseofds.com/p/the-next-step-after-karpathys-agentic"
gmail_thread: "1a15b54670df2698"
---

## Summary

A walkthrough, sponsored by Google Cloud, of building a long-running RAG agent that can pause for human approval, let its process exit, resume the same run from a new process hours later, and still publish only once. Using Google's Agents CLI (skills for Claude Code) and ADK, the agent retrieves passages from a small Markdown knowledge base with TF-IDF, drafts a cited answer, and pauses on a confirmation request in its publication tool. Session state lives in SQLite locally and in managed session storage when deployed to Agent Runtime. An idempotency key on the publication step makes repeated approvals harmless.

## Key takeaways

- Re-running a paused request is not safe: a fresh retrieval can change the evidence and draft, and a retried side effect can run twice. Persist the unfinished invocation, its evidence, the pending confirmation and a record of completed side effects, not just chat history.
- ADK resumability (`ResumabilityConfig(is_resumable=True)`) plus `tool_context.request_confirmation` lets a tool return "pending_approval" and continue later with the confirmation attached.
- In the demo, retrieval ran once across both processes, which proves the run continued rather than restarted.
- Resumable tools usually give at-least-once execution, so guard side effects (payments, emails, tickets, publishing) with an idempotency key, here derived from the answer and citation IDs, and return "already_published" on replay.
- Use the retrieval score as a gate: unsupported questions (such as a certification the knowledge base never mentions) are escalated without a draft or approval request. The cutoff blocks unsupported answers but does not detect hallucinations.
- Review the deployment plan (identity, IAM, APIs, packaged data) before creating cloud resources; a separate agent identity gives the deployed agent its own cloud principal.

## Links

- [Gemini Enterprise Agent Platform](https://cloud.google.com/products/gemini-enterprise-agent-platform) — Google Cloud's platform for building agents on frontier models grounded in company data, covering agent development with the open-source ADK, API access, a managed layer for scaling and release, governance and usage-based pricing. The issue deploys its paused RAG agent to Agent Runtime inside this platform; the email link is a redirect, so this target was matched from its link text.

## Packages and tools

- [Agents CLI](https://github.com/google/agents-cli) — Google's CLI (uvx google-agents-cli setup) that installs seven skills into a coding agent and scaffolds, evaluates, deploys and publishes ADK agents to Agent Runtime. · area: ai-llm
- [Agent Development Kit](https://github.com/google/adk-python) — Google's agent framework; ResumabilityConfig and tool confirmation requests let an invocation pause for approval and resume in a new process. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Coding agent that planned and built the project using the Agents CLI skills. · area: ai-llm
- [uv](https://github.com/astral-sh/uv) — Python package and project manager used to run the demo scripts. · area: build-tooling
- [Google Cloud CLI](https://cloud.google.com/sdk) — gcloud, used for application-default login and enabling APIs before deploying. · area: devops-infra
- [scikit-learn](https://scikit-learn.org) — TfidfVectorizer gives deterministic retrieval over the Markdown knowledge base. · area: ai-llm
- [SQLite](https://sqlite.org) — Local session store that persists the paused invocation between processes. · area: databases-orms

## Worth learning next

- Durable execution engines (Temporal, Step Functions) for long-running agent workflows on AWS
- Idempotency keys and the transactional outbox pattern for exactly-once side effects in Node.js

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-next-step-after-karpathys-agentic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a15b54670df2698)
