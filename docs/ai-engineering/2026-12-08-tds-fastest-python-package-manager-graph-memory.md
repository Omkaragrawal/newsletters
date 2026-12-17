---
title: "The fastest Python package manager, tested"
source: "Towards Data Science"
date: 2026-12-08
topic: ai-engineering
tags: [digest, agent-memory, claude-code, gpu, architecture-patterns]
link: ""
gmail_thread: "1a252bcc6f998d7e"
---

## Summary

A TDS daily digest for 7 December 2026. The most useful items for a backend engineer are six enterprise AI architecture patterns (tool bus, dual gateway, policy as code, shadow evaluation), a Claude Code plugin that gives coding agents graph-based memory of a repository, sharing GPUs between LLM inference and training with NVIDIA MPS, and a pip vs Poetry vs uv install benchmark. Other items cover softmax classifiers that never say "none", a model comparison for coding, and AI audio-fake detection.

## Key takeaways

- Enforce spending, access and data-residency rules as policy-as-code in a gateway, not in prompts, and use a shadow-evaluation harness to run a candidate model on live traffic before promoting it.
- Graph memory for coding agents works best when it stores only decisions, facts, gotchas, conventions, setup and procedures, links each to the files it governs and to what it replaced, and writes only after turns that edited files or fixed a failing command.
- NVIDIA MPS lets inference and training share GPUs with per-process memory caps and priorities, but at a cost: time to first token rose about 1.8x and training throughput fell about 13% in the test, and MPS gives no fault isolation.
- uv's advantage is mostly the warm cache: 6.89 s versus 20.18 s for Poetry and 107 s for pip; cold installs were close between uv (31 s) and Poetry (33 s).
- A softmax classifier always picks one of its classes; to get a "none of these" answer you must train on no-answer cases.

## Links

### Today's latest

- [pip vs. Poetry vs. uv, tested](https://towardsdatascience.com/pip-vs-poetry-vs-uv-tested-uv-wins-cached-installs-at-689-seconds/) — Five runs on a data-science project: cold installs took about 131 s (pip), 33 s (Poetry) and 31 s (uv); with warm caches 107 s, 20 s and 6.89 s.
- [Graph Memory for Coding Agents, Explained With a Claude Code Plugin](https://towardsdatascience.com/graph-memory-for-coding-agents-explained-with-a-claude-code-plugin/) — A plugin stores repository knowledge in an embedded graph database, linked to the files it governs, injects it through session and tool hooks, and exposes MCP tools to search, explain and retract memories (retract needs user confirmation).
- [Why Softmax Classifiers Never Say "None" Until You Train on No-Answer Cases](https://towardsdatascience.com/why-softmax-classifiers-never-say-none-until-you-train-on-no-answer-cases/) — Explains why a closed-set classifier cannot abstain and how adding no-answer training cases fixes it. (not read: from issue text)
- [Co-Locate LLM Inference and Training on Shared GPUs with NVIDIA MPS](https://towardsdatascience.com/co-locate-llm-inference-and-training-on-shared-gpus-with-nvidia-mps/) — Runs a vLLM server and a ViT training job on the same four GPUs with MPS memory caps and priorities; latency roughly doubles under load and training slows about 13%, so measure on your own workloads.
- [A Practitioner's Guide to 6 Enterprise AI Architecture Patterns](https://towardsdatascience.com/a-practitioners-guide-to-6-enterprise-ai-architecture-patterns/) — Prompt and schema compiler, universal tool bus, dual-gateway topology, policy-as-code, decoupled context adapters and an automated shadow-evaluation harness, each tied to the problem it solves.
- [A World Oil Map That ChatGPT Built and Updates Weekly](https://towardsdatascience.com/a-world-oil-map-that-chatgpt-built-and-updates-weekly/) — A data-visualisation project generated and refreshed with ChatGPT. (not read: from issue text)

### Last week's top reads

- [GPT-6.2 Sol vs. Gemini 4 Neon for Coding in Codex and Antigravity](https://towardsdatascience.com/gpt-62-sol-vs-gemini-4-neon-for-coding-in-codex-and-antigravity/) — Head-to-head coding comparison of two models in their own agent tools. (not read: from issue text)
- [A More Accurate AI Video Detector Missed Twice as Many Audio Fakes](https://towardsdatascience.com/a-more-accurate-ai-video-detector-missed-twice-as-many-audio-fakes/) — Shows a detector's better headline accuracy hiding worse results on audio fakes. (not read: from issue text)
- [Your AI Agent's "Memory Problem" May Be Something Else](https://thenewstack.io/ai-agent-memory-boundaries/) — Argues many agent memory failures are really boundary and scoping problems. (not read: from issue text)

## Packages and tools

- [uv](https://github.com/astral-sh/uv) — Fast Python package and project manager; wins mainly on cached installs · area: build-tooling
- [Poetry](https://python-poetry.org/) — Python dependency and packaging tool used in the benchmark · area: build-tooling
- [pip](https://pip.pypa.io/) — Standard Python installer, slowest in the benchmark · area: build-tooling
- [NVIDIA MPS](https://docs.nvidia.com/deploy/mps/index.html) — Multi-Process Service for running kernels from several processes concurrently on one GPU, with memory and priority limits · area: devops-infra
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine used for the inference side of the GPU-sharing test · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent extended with a graph-memory plugin through hooks and MCP tools · area: ai-llm

## Worth learning next

- An AI gateway in front of LLM providers for failover, per-team token budgets and policy enforcement.
- Scoped, file-linked memory for coding agents in your own repos (CLAUDE.md conventions versus a structured memory store).
- GPU sharing on Kubernetes (MPS, time-slicing, MIG) and its latency cost.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a252bcc6f998d7e)
