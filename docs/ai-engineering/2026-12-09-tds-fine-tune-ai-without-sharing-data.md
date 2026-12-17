---
title: "Fine-tune AI without sharing data"
source: "Towards Data Science"
date: 2026-12-09
topic: ai-engineering
tags: [federated-learning, fine-tuning, lora, agent-memory, python-tooling, digest]
link: ""
gmail_thread: "1a257e3226ad01ba"
---

## Summary

A TDS Daily digest led by an explainer on federated learning for generative AI, plus a benchmark of Python package managers, a graph-memory plugin for coding agents, an agent-debugging case study and an ordinal regression tutorial. The federated learning, memory and uv pieces are the ones worth reading for an engineer building with LLMs.

## Key takeaways

- Federated fine-tuning sends only model updates, not data: with LoRA, only the small adapter matrices travel between clients and server, which makes training across private datasets practical.
- Secure aggregation lets the server see only the combined update; differential privacy adds noise centrally (better accuracy, must trust the server) or locally (no trust needed, lower accuracy). Updates can still leak information, and federated learning does not settle consent or compliance questions.
- uv beat pip and Poetry on cached installs (6.89 s vs 20.18 s Poetry vs 107.19 s pip) and roughly tied Poetry on cold installs; lockfiles still don't guarantee reproducibility across OS, Python version or native libraries.
- Graph memory for coding agents: store only repository knowledge (decisions, gotchas, conventions), link each item to the files and symbols it governs, and push it into context through hooks; on one 97-task benchmark this solved 41% vs 31% with no memory.

## Links

- [Federated Learning for Generative AI, Explained](https://towardsdatascience.com/federated-learning-for-generative-ai-explained/) — Walks through the FedAvg loop, LoRA adapters as the payload, secure aggregation and central vs local differential privacy, client heterogeneity, and frameworks such as Flower and NVIDIA FLARE.
- [Build a 7-Grade Shadow Rating Model With Ordinal Logistic Regression](https://towardsdatascience.com/build-a-7-grade-shadow-rating-model-with-ordinal-logistic-regression/) — Tutorial on modelling ordered credit grades with ordinal logistic regression. (not read: from issue text)
- [pip vs. Poetry vs. uv, Tested: uv Wins Cached Installs at 6.89 Seconds](https://towardsdatascience.com/pip-vs-poetry-vs-uv-tested-uv-wins-cached-installs-at-689-seconds/) — Five-run timing of the same data science stack on Windows; uv wins cached installs, Poetry is close on cold ones, pip is slowest; recommends uv for new projects and Poetry for publishing.
- [Graph Memory for Coding Agents, Explained With a Claude Code Plugin](https://towardsdatascience.com/graph-memory-for-coding-agents-explained-with-a-claude-code-plugin/) — Describes a plugin that keeps repo knowledge in a local graph database with a vector index, writes after turns that edited files, and injects memory through SessionStart and PreToolUse hooks plus MCP search tools.
- [Why an AI Agent's First Fix Failed Its Test (PipelineSleuth)](https://towardsdatascience.com/why-an-ai-agents-first-fix-failed-its-test-pipelinesleuth/) — A ShipAI project showing an agent debugging a data pipeline and why its first patch did not pass the test. (not read: from issue text)

## Packages and tools

- [uv](https://github.com/astral-sh/uv) — Fast Python package and project manager; fastest on cached installs in the benchmark · area: build-tooling
- [Poetry](https://python-poetry.org) — Python dependency management and packaging; close to uv on cold installs · area: build-tooling
- [pip](https://pip.pypa.io) — Default Python installer; slowest in the benchmark · area: build-tooling
- [Flower](https://flower.ai) — Federated learning framework used for federated LLM fine-tuning · area: ai-llm
- [NVIDIA FLARE](https://github.com/NVIDIA/NVFlare) — Federated learning platform; 2.9 adds Slurm support across Docker, Kubernetes and HPC · area: ai-llm
- [relate-coding-memory](https://github.com/tomasonjo/relate-coding-memory) — Claude Code plugin that gives coding agents graph-based repository memory · area: ai-llm
- [claude-mem](https://github.com/thedotmack/claude-mem) — Earlier Claude Code memory plugin that inspired relate-coding-memory · area: ai-llm
- [RelateDB](https://github.com/relatedb/relate) — Embedded graph database with a vector index, used as the memory store · area: databases-orms

## Worth learning next

- LoRA adapters and how they are merged or swapped at inference time, since the same idea powers per-tenant fine-tunes.
- Agent memory design: what to store (decisions, gotchas) vs what git already records, and how hooks inject it.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a257e3226ad01ba)
