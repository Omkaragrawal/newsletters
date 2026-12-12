---
title: "AI Engineering Interviews in Europe: 20 Markets, 150 Questions"
source: "AI Engineering Insider"
date: 2026-11-03
topic: ai-engineering
tags: [interview-prep, llm-evals, rag, system-design-interview, data-privacy]
link: "https://aiengineeringinsider.substack.com/p/ai-engineering-interviews-in-europe"
gmail_thread: "1a1a0328d9044a2f"
---

## Summary

A survey of AI/ML engineering interview loops across 20 European markets, built from candidate reports and job postings from 2024-2026, with 150 tagged questions grouped by country and company. It finds a shared technical core (attention, LoRA and preference tuning, RAG evaluation, agents with tools, inference cost) plus a regulatory layer unique to Europe, where the EU AI Act and GDPR now shape system-design answers. The full model answers are in a paid guide; the email carries the questions and loop descriptions.

## Key takeaways

- Most European AI roles are applied LLM work (agents, MCP, RAG, evaluation), not pre-training; evaluation is becoming a job in itself (e.g. Evaluation-as-a-Service with LLM judges).
- Loop formats vary more than topics: logic/probability tests before HR, cloud-deployed take-homes, interrupted 30-minute ML designs, paper presentations, GPU take-homes, "ML bug squash" rounds.
- Representative technical questions: KV-cache memory per token and how GQA/sliding windows change it; memory budget for a 7B full fine-tune on 8x80 GB GPUs; PPO vs GRPO; evaluating RAG; designing an LLM gateway or an internal MCP server for secure data access; load-balancing an LLM service with mixed request types; circuit breakers around LLM providers.
- Backend/infra questions also appear: Kafka scaled but throughput didn't improve, Kubernetes DaemonSet vs StatefulSet, pod memory limits and probes for model servers, ingesting late/duplicated/out-of-order time series, a DB for millions of inserts per second.
- Europe-specific core questions: AI Act Article 50 transparency (from Aug 2026) and Annex III high-risk obligations (Dec 2027), GDPR erasure across RAG indexes/logs/fine-tuned models, EU-only or on-prem deployment, PII redaction in prompts, structured output (constrained decoding vs JSON mode vs validate-and-retry), and LLM-judge bias.

## Links

- [AI Engineering Interviews in Europe: 20 Markets, 150 Questions](https://aiengineeringinsider.substack.com/p/ai-engineering-interviews-in-europe) — The post itself has no outbound content links beyond its paid guide; it describes the AI hiring market and interview loop in each of 20 European countries and lists 150 tagged questions plus ten core questions on the EU AI Act and GDPR.

## Packages and tools

- [LangChain](https://github.com/langchain-ai/langchain) — LLM application framework listed in Zalando's assistant team postings. · area: ai-llm
- [LlamaIndex](https://github.com/run-llama/llama_index) — Data framework for RAG and agents, also in Zalando postings. · area: ai-llm
- [PydanticAI](https://ai.pydantic.dev) — Type-safe Python agent framework from the Pydantic team, also in Zalando postings. · area: ai-llm
- [DSPy](https://dspy.ai) — Framework for programming and optimising LM pipelines instead of hand-tuning prompts. · area: ai-llm
- [PyTorch](https://pytorch.org) — Deep learning framework; SAP asks fill-in-the-blank PyTorch model questions. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Graph-based agent framework named in UiPath's agentic postings. · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io) — Tool protocol that recurs in Booking.com, Riskified and UiPath postings. · area: ai-llm
- [A2A protocol](https://github.com/a2aproject/A2A) — Agent-to-agent protocol mentioned in Booking.com's multi-agent orchestration posting. · area: ai-llm
- [Hugging Face Spaces](https://huggingface.co/spaces) — Hosted ML demo apps; a Hugging Face take-home can be a Spaces demo. · area: devops-infra
- [Google Colab](https://colab.research.google.com) — Hosted notebooks; Wayve gives a Colab debugging task. · area: utilities
- [Kubernetes](https://kubernetes.io) — Container orchestrator; Corti, Dynatrace and Wise ask about probes, DaemonSets, StatefulSets and pod memory limits. · area: devops-infra
- [Apache Kafka](https://kafka.apache.org) — Event streaming platform; Bitpanda asks how to troubleshoot Kafka scaling that did not raise throughput. · area: messaging-queues
- [Docker](https://www.docker.com) — Containers; Equinor asks about Docker's role in deploying ML models. · area: devops-infra
- [Poetry](https://python-poetry.org) — Python dependency and packaging tool; EPAM asks how it differs from venv and conda. · area: build-tooling
- [venv](https://docs.python.org/3/library/venv.html) — Python's built-in virtual environment module. · area: build-tooling
- [conda](https://docs.conda.io) — Cross-language package and environment manager common in data science. · area: build-tooling

## Worth learning next

- Prepare answers for LLM-gateway and agent-platform design questions using a Node.js backend with rate limiting, fallbacks and circuit breakers.
- GDPR right-to-erasure design for RAG systems (index deletion, log retention, re-embedding).

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/ai-engineering-interviews-in-europe
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a0328d9044a2f)
