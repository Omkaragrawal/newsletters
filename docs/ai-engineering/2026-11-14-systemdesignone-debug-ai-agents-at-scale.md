---
title: "The Only Way to Debug AI Agents at Scale"
source: "System Design One"
date: 2026-11-14
topic: ai-engineering
tags: [ai-agents, observability, opentelemetry, evals, finops, mcp]
link: "https://newsletter.systemdesign.one/p/ai-agent-observability-opentelemetry"
gmail_thread: "1a1d9ec653c7c60d"
---

## Summary

A guest deep dive on running AI agents reliably in production. It lays out a reference architecture for agentic systems (reasoning and orchestration, agent discovery via A2A, tool access via MCP, memory, security and guardrails), then explains how to trace agent executions end to end with OpenTelemetry, evaluate agent quality from telemetry, and attribute cost per execution.

## Key takeaways

- An agent harness wraps the model with a reasoning loop, context/memory management, evals, security, guardrails and human-in-the-loop approval.
- Authorization must be enforced by tools and services, not by instructions to the model; a tool gateway checks permissions before acting.
- Separate memory by type: working context, durable execution state/checkpoints, and long-term memory (vector store only for semantic recall).
- OpenTelemetry model: one task = one trace; each model call, tool call and agent step is a span; retries are separate spans; use span links for async or cross-trace work; propagate W3C Trace Context; keep ids opaque and put meaning in attributes (gen_ai.* semantic conventions).
- Watch at runtime for goal drift, recursive loops, unexpected tool calls and cost overruns; a trace can show, for example, 20 of 30 seconds spent waiting on an external API.
- Evaluate task success, groundedness and tool-use efficiency (a 100% tool-call success rate can still hide five unnecessary searches); validate LLM-as-judge scores against human-reviewed examples.
- Avoid logging sensitive prompts, credentials or personal data in telemetry, and treat telemetry retention and integrity as part of auditability.

## Links

- [Introducing the Model Context Protocol (Anthropic)](https://www.anthropic.com/news/model-context-protocol) — Anthropic's November 2024 launch post for MCP, an open standard that replaces one-off integrations between AI assistants and data sources, shipped with a spec, SDKs, local server support in Claude Desktop and prebuilt servers for tools such as Google Drive, Slack and GitHub.
- [LangGraph](https://langchain.com/langgraph) — LangChain's page for its MIT-licensed framework for controllable agents, with human-in-the-loop steps, single, multi-agent and hierarchical workflows, persistent memory, streaming and deployment through LangSmith.
- [What is Azure AI Search?](https://learn.microsoft.com/azure/search/search-what-is-azure-search) — Microsoft Learn overview of the managed retrieval service (now presented as Foundry IQ) that grounds agents and LLMs in enterprise data, contrasting classic single-index search with agentic multi-source retrieval.

## Packages and tools

- [OpenTelemetry](https://opentelemetry.io) — Vendor-neutral framework for traces, metrics and logs; the post uses its trace IDs, spans and Generative AI semantic conventions to observe agents. · area: observability
- [Model Context Protocol](https://modelcontextprotocol.io) — Standard interface for agents to reach external tools and data, covered in the reference architecture. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent orchestration framework used in the FinOps example to run tool calls and workflow state. · area: ai-llm
- [Azure Kubernetes Service](https://azure.microsoft.com/en-us/products/kubernetes-service/) — Runs the containerised agent pods in the sizing example. · area: devops-infra
- [Azure AI Search](https://learn.microsoft.com/azure/search/) — Keyword and vector retrieval over indexed enterprise documents for RAG in the example. · area: ai-llm
- [Azure OpenAI](https://azure.microsoft.com/en-us/products/ai-services/openai-service/) — Hosted models in the example, alongside Azure AI Foundry. · area: ai-llm
- [Azure Monitor Application Insights](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview) — Collects the agent's telemetry through OpenTelemetry instrumentation. · area: observability

## Worth learning next

- Instrumenting a Node.js agent service with the OpenTelemetry SDK and GenAI semantic conventions.
- Building an offline eval pipeline from stored traces for regression testing prompt/model changes.
- Per-task cost attribution (tokens, tool calls, infra) for LLM features on AWS.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/ai-agent-observability-opentelemetry
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d9ec653c7c60d)
