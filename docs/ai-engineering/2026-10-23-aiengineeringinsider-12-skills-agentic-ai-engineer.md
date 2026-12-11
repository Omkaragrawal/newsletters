---
title: "12 Skills Every Agentic AI Engineer Needs (and the Project to Build for Each)"
source: "AI Engineering Insider"
date: 2026-10-23
topic: ai-engineering
tags: [ai-agents, agent-harness, interview-prep, multi-tenancy, durable-execution, agent-evals]
link: "https://aiengineeringinsider.substack.com/p/12-skills-every-agentic-ai-engineer"
---

## Summary

The issue argues that the gap between agent demos and production agents is engineering, not prompts or model size, and lays out 12 skills grouped in three stages. Each skill comes with a portfolio project and the interview questions it tends to attract, with what a strong answer covers. Stage one covers the agent loop, design patterns, multi-agent systems and context and memory; stage two covers tools and MCP, evals and observability, security and RAG; stage three covers multi-tenancy, computer-use agents, inference optimisation and production AgentOps. A paid download of guides is advertised, but the free post holds the full skill list.

## Key takeaways

- Build the agent loop yourself: tool registry and dispatch, permission hooks, sandboxed execution, stop conditions and max-step limits, checkpointing and resume.
- Prefer the simplest pattern that works (single call, then workflow, then agent); ReAct adapts but drifts and costs more per step, Plan-and-Execute is cheaper but needs replanning.
- Treat the context window as a budget; separate episodic, semantic and procedural memory, timestamp memories and expire stale ones.
- Tool errors should tell the model what went wrong and how to fix it, and be marked retryable with idempotency keys so retries are safe.
- Evaluate trajectories (tool choice, step count, cost, latency), not only final answers, and gate prompt changes with a golden dataset in CI.
- For multi-tenant agents, use Postgres row-level security plus per-tenant vector namespaces, quotas and spending caps; watch roles that bypass RLS and tenant context with pooled connections.
- Durable execution, circuit breakers and SLOs such as task success rate, p95 latency, cost per task and escalation rate keep agents alive in production.

## Worth learning next

- Durable execution engines (Temporal) for long-running agent workflows
- Postgres row-level security with connection pooling in a multi-tenant Node.js backend
- Running agent eval suites in CI and tracing agent steps with OpenTelemetry
