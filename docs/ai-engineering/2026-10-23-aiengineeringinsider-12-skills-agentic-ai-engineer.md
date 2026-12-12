---
title: "12 Skills Every Agentic AI Engineer Needs (and the Project to Build for Each)"
source: "AI Engineering Insider"
date: 2026-10-23
topic: ai-engineering
tags: [ai-agents, agent-harness, interview-prep, multi-tenancy, durable-execution, agent-evals]
link: "https://aiengineeringinsider.substack.com/p/12-skills-every-agentic-ai-engineer"
gmail_thread: "1a1685727e9f655d"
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

## Links

- [12 Skills Every Agentic AI Engineer Needs (and the Project to Build for Each)](https://aiengineeringinsider.substack.com/p/12-skills-every-agentic-ai-engineer) — The post itself has no outbound content links; it walks through 12 agent engineering skills in three stages, each paired with a named portfolio project, its stack and the interview questions it tends to draw, with what a strong answer covers.

## Packages and tools

- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) — Anthropic's SDK for building agents on the Claude Code harness; the base of the suggested custom agent runtime project. · area: ai-llm
- [Pydantic](https://docs.pydantic.dev) — Python data validation with type hints, used for typed tool inputs and outputs. · area: data-validation
- [Docker](https://www.docker.com) — Container runtime, suggested for sandboxing agent tool execution and packaging MCP servers. · area: devops-infra
- [E2B](https://e2b.dev) — Hosted cloud sandboxes for running untrusted, agent-generated code. · area: devops-infra
- [LangGraph](https://github.com/langchain-ai/langgraph) — Graph-based framework for stateful agents with checkpoints; used for the patterns, multi-agent and RAG projects. · area: ai-llm
- [Anthropic API](https://www.anthropic.com/api) — Claude model API used to compare ReAct, Reflection and Plan-and-Execute patterns. · area: ai-llm
- [Instructor](https://python.useinstructor.com) — Library for getting validated, structured outputs from LLMs using Pydantic models. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Framework for role-based multi-agent crews and flows. · area: ai-llm
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) — OpenAI's lightweight SDK for agents with handoffs and guardrails. · area: ai-llm
- [A2A protocol](https://github.com/a2aproject/A2A) — Open protocol for agents in different systems to discover and talk to each other. · area: ai-llm
- [Mem0](https://github.com/mem0ai/mem0) — Memory layer that stores and retrieves long-term user memories for AI apps. · area: ai-llm
- [Letta](https://github.com/letta-ai/letta) — Framework for stateful agents with managed long-term memory (formerly MemGPT). · area: ai-llm
- [pgvector](https://github.com/pgvector/pgvector) — Postgres extension for vector similarity search, used as the memory store. · area: databases-orms
- [Redis](https://redis.io) — In-memory data store, used for short-term memory, caching and per-tenant rate limits. · area: databases-orms
- [FastMCP](https://gofastmcp.com) — Python framework for building MCP servers and clients quickly. · area: ai-llm
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) — Visual tool for testing and debugging MCP servers. · area: ai-llm
- [Langfuse](https://langfuse.com) — Open-source LLM tracing, evals and prompt management. · area: observability
- [Promptfoo](https://www.promptfoo.dev) — CLI for testing prompts and red-teaming LLM apps in CI. · area: testing
- [DeepEval](https://github.com/confident-ai/deepeval) — Pytest-style evaluation framework with LLM metrics. · area: testing
- [GitHub Actions](https://github.com/features/actions) — CI service used to run the golden-dataset regression gate on every pull request. · area: devops-infra
- [OpenTelemetry](https://opentelemetry.io) — Vendor-neutral tracing and metrics standard, suggested for tracing agent steps. · area: observability
- [SWE-bench](https://www.swebench.com) — Benchmark of real GitHub issues for coding agents. · area: testing
- [GAIA](https://huggingface.co/gaia-benchmark) — Benchmark of multi-step assistant tasks needing tools and browsing. · area: testing
- [tau-bench](https://github.com/sierra-research/tau-bench) — Benchmark for tool-using agents that talk to simulated users. · area: testing
- [WebArena](https://webarena.dev) — Self-hosted web environment benchmark for browser agents. · area: testing
- [Guardrails AI](https://github.com/guardrails-ai/guardrails) — Input and output validators for LLM apps. · area: security
- [Llama Guard](https://github.com/meta-llama/PurpleLlama) — Meta's safety classifier models for prompts and responses, part of Purple Llama. · area: security
- [Presidio](https://github.com/microsoft/presidio) — Microsoft's PII detection and anonymisation toolkit. · area: security
- [garak](https://github.com/NVIDIA/garak) — NVIDIA's LLM vulnerability scanner for automated red teaming. · area: security
- [PyRIT](https://github.com/Azure/PyRIT) — Microsoft's Python risk identification toolkit for red-teaming generative AI. · area: security
- [Docling](https://github.com/docling-project/docling) — Document parser that turns PDFs, tables and scans into structured text for RAG. · area: ai-llm
- [Qdrant](https://qdrant.tech) — Open-source vector database with filtering and hybrid search. · area: databases-orms
- [bge-reranker](https://huggingface.co/BAAI/bge-reranker-v2-m3) — BAAI cross-encoder reranking model. · area: ai-llm
- [Neo4j](https://neo4j.com) — Graph database, used for the GraphRAG part of the RAG project. · area: databases-orms
- [Ragas](https://github.com/explodinggradients/ragas) — Evaluation toolkit for RAG with faithfulness and relevance metrics. · area: testing
- [FastAPI](https://fastapi.tiangolo.com) — Python web framework for the multi-tenant platform and AgentOps API. · area: web-frameworks
- [PostgreSQL row-level security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) — Postgres policies that filter rows per tenant inside the database. · area: databases-orms
- [Keycloak](https://www.keycloak.org) — Open-source identity and access management with OAuth and OIDC. · area: security
- [Playwright](https://playwright.dev) — Browser automation library used by the computer-use agent project. · area: testing
- [Browser Use](https://github.com/browser-use/browser-use) — Library that lets LLM agents control a web browser. · area: ai-llm
- [Browserbase](https://www.browserbase.com) — Hosted headless browsers for agents. · area: devops-infra
- [OSWorld](https://os-world.github.io) — Benchmark of real desktop computer tasks for multimodal agents. · area: testing
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM serving engine with PagedAttention and continuous batching. · area: ai-llm
- [Ollama](https://ollama.com) — Tool for running open-weight models locally. · area: ai-llm
- [LiteLLM](https://github.com/BerriAI/litellm) — Proxy and SDK that puts many LLM providers behind one OpenAI-style API, with fallbacks and budgets. · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — C/C++ inference for GGUF models on CPUs and GPUs. · area: ai-llm
- [Kubernetes](https://kubernetes.io) — Container orchestrator for the serving stack and AgentOps platform. · area: devops-infra
- [Temporal](https://temporal.io) — Durable execution engine that persists workflow state and resumes after crashes. · area: devops-infra
- [Prometheus](https://prometheus.io) — Metrics collection and alerting system. · area: observability
- [Grafana](https://grafana.com) — Dashboards for metrics, logs and traces. · area: observability

## Worth learning next

- Durable execution engines (Temporal) for long-running agent workflows
- Postgres row-level security with connection pooling in a multi-tenant Node.js backend
- Running agent eval suites in CI and tracing agent steps with OpenTelemetry

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/12-skills-every-agentic-ai-engineer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1685727e9f655d)
