---
title: "The Next Step After Karpathy's Agentic Engineering"
source: "Daily Dose of Data Science"
date: 2026-10-21
topic: ai-engineering
tags: [durable-execution, human-in-the-loop, idempotency, rag, agents]
link: "https://blog.dailydoseofds.com/p/the-next-step-after-karpathys-agentic"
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

## Worth learning next

- Durable execution engines (Temporal, Step Functions) for long-running agent workflows on AWS
- Idempotency keys and the transactional outbox pattern for exactly-once side effects in Node.js
