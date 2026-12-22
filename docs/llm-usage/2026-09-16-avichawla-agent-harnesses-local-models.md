---
title: "Easiest Way to Run Agent Harnesses Using Local Models"
source: "Daily Dose of Data Science"
date: 2026-09-16
topic: llm-usage
tags: [local-llms, coding-agents, kv-cache, quantization, agent-harness]
link: "https://blog.dailydoseofds.com/p/easiest-way-to-run-agent-harnesses"
gmail_thread: "1a0a71578feb4d9f"
---

## Summary

Choosing a local model for a coding agent is a resource-allocation problem: weights are only part of the memory budget, and agent loops create long, repeated inference workloads. The issue introduces Magnitude, an open-source CLI that profiles and benchmarks your machine, recommends models that will actually be fast enough rather than merely loadable, and connects one to an existing harness such as Claude Code, Codex or OpenCode, with a short video walkthrough.

## Key takeaways

- Free RAM or VRAM does not tell you whether a model is usable for an agent; context length drives KV-cache memory and quantization changes both memory and throughput.
- Agent harnesses send long, repeated prompts, so benchmark sustained throughput on agent-like workloads, not single-prompt speed.
- Setup is two commands (install the CLI globally from npm, run its setup) to profile hardware, pick a recommended model and wire it into the harness you already use.

## Links

- [Easiest Way to Run Agent Harnesses Using Local Models](https://blog.dailydoseofds.com/p/easiest-way-to-run-agent-harnesses) — The post with the video chapters from machine profiling to a working local coding agent. (not read: from issue text)
- [Magnitude on GitHub](https://github.com/magnitudedev/magnitude) — The open-source tool's repository. (not read: from issue text)

## Packages and tools

- [@magnitudedev/cli](https://www.npmjs.com/package/@magnitudedev/cli) — Profiles and benchmarks a machine, recommends practical local models and connects them to coding-agent harnesses. · area: ai-llm
- [OpenCode](https://github.com/sst/opencode) — Open-source terminal coding agent that can be pointed at a local model. · area: ai-llm

## Worth learning next

- KV-cache memory math (2 x tokens x layers x KV heads x head dim x bytes per value) for a given context length
- Quantization formats (GGUF Q4/Q8) and their speed and quality trade-offs
- Running a local OpenAI-compatible endpoint (llama.cpp, Ollama) for agents

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/easiest-way-to-run-agent-harnesses
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0a71578feb4d9f)
