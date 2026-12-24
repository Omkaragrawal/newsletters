---
title: "EP219: 12 Open-source LLMs"
source: "ByteByteGo"
date: 2026-06-20
topic: ai-engineering
tags: [open-weight-models, small-language-models, multi-agent, claude-code, permissions]
link: "https://blog.bytebytego.com/p/ep219-12-open-source-llms"
gmail_thread: "19ee5ab262bd42ca"
---

## Summary

ByteByteGo's weekly refresher. It lists twelve open-weight models worth knowing in 2026 with one standout trait each, compares small and large language models across architecture, reasoning, long-context recall, cost and deployment, explains when to use a single agent versus a multi-agent system, and lists Claude Code's seven permission modes. A video on Claude Fable 5 opens the issue; two sponsor slots are left out.

## Key takeaways

- Start with a single agent and move to multi-agent only when context size or reliability becomes the bottleneck; multi-agent helps when subtasks run in parallel or one agent should independently verify another, but adds coordination cost.
- SLMs (under about 10B parameters) suit on-device, real-time classification and privacy-sensitive work at low cost and latency; LLMs are needed for multi-step reasoning, long-context recall and agent workflows. A hybrid setup routes by task.
- Open-weight picks by strength: DeepSeek V4 (MIT, MoE, million-token context), Qwen3 (switchable thinking, Apache 2.0), GLM 5.1 (first open model to top SWE-Bench Pro, MIT), Kimi K2.6 (cheap near-frontier coding), Nemotron 3 Super (open weights, data and recipes), OLMo 2 (fully reproducible), Phi 4 and Falcon 3 (small, single-GPU or edge).
- Check the licence, not just the weights: Apache 2.0 and MIT allow commercial use, while some models use modified licences (Kimi's Modified MIT).
- Claude Code permission modes: plan (nothing runs until approved), default (most tools prompt), acceptEdits (file edits auto-approved, shell still prompts), auto (a classifier decides), dontAsk (no prompts, deny rules still enforced), bypassPermissions (most prompts skipped, safety guards remain) and bubble (a subagent escalates to its parent). Only five are user-selectable.

## Links

- [EP219: 12 Open-source LLMs](https://blog.bytebytego.com/p/ep219-12-open-source-llms) — The issue itself, with the diagrams for each section. (not read: fetch limit)

## Packages and tools

- [Llama 4 Scout](https://www.llama.com/) — Meta's first natively multimodal open-weight model. · area: ai-llm
- [DeepSeek V4](https://github.com/deepseek-ai) — MoE open-weight model with a million-token context under MIT. · area: ai-llm
- [Qwen3](https://github.com/QwenLM/Qwen3) — Alibaba's open-weight family with thinking and non-thinking modes. · area: ai-llm
- [Gemma 4](https://ai.google.dev/gemma) — Google's open-weight family under Apache 2.0 with wide language coverage. · area: ai-llm
- [OLMo 2](https://allenai.org/olmo) — AI2's fully open model with weights, data, code and recipes. · area: ai-llm
- [StarCoder2](https://github.com/bigcode-project/starcoder2) — Transparent open code model. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent whose permission modes the issue lists. · area: ai-llm

## Worth learning next

- Routing requests between a small self-hosted model and a large hosted one in a Node.js service.
- Choosing Claude Code permission modes for local work vs CI.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep219-12-open-source-llms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ee5ab262bd42ca)
