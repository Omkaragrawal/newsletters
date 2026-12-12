---
title: "A Full Walkthrough on Multimodal Jev"
source: "Daily Dose of Data Science"
date: 2026-10-16
topic: ai-engineering
tags: [gpu, llm-inference, inference-latency, agent-harness, vllm]
link: "https://blog.dailydoseofds.com/p/a-full-walkthrough-on-multimodal"
gmail_thread: "1a141d2b67c75c0a"
---

## Summary

The issue has three parts. It opens with UHP (Unified Harness Protocol), a proposed standard interface for running tasks on any agent harness, and HarnessRouter, an open-source server that routes a task and harness id to a configured harness and streams progress back. It then links a video walkthrough of the newsletter's multimodal decision model, Jev, which now accepts images. The main written piece is an interview question: why moving an LLM to a faster GPU barely changes time per token, with CUDA Graphs as the answer.

## Key takeaways

- HarnessRouter's design splits a gateway (API, harness config, model keys), a runner (isolated workspaces, one event stream, turn checkpoints) and built-in tools, so a product can swap one coding agent harness for another without code changes.
- During decoding each token triggers many short kernels; if the CPU submits them one by one, the GPU sits idle between them and faster kernels do not shorten the gaps.
- CUDA Graphs capture a repeatable kernel sequence once and replay it with one launch, removing per-kernel CPU launch cost; the computation itself is unchanged.
- The benefit is largest in decode, which has many small repeated steps, and smaller in prefill, where long kernels already keep the GPU busy.
- A captured graph needs the same kernel sequence, stable arguments and fixed memory addresses, so engines like vLLM and TensorRT-LLM capture graphs for common batch sizes and pad or fall back to eager mode otherwise.
- Capturing more batch sizes improves coverage but costs GPU memory and startup time.

## Links

### Unified Harness Protocol

- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) — The self-hosted, Apache-2.0 reference server for the Unified Harness Protocol, letting a product run tasks on many agent harnesses through one API. It manages sessions, streaming, files, cancellation and switching between harnesses with your own provider keys, and lists about 30 supported harnesses such as Codex, Claude Code, Gemini CLI, Aider and OpenHands.

## Packages and tools

- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) — Open-source UHP server with a gateway (Responses API, harness config, model keys), a runner (isolated workspaces, one event stream, turn checkpoints) and built-in tools · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol for connecting agents to tools and data; one of the protocols UHP is positioned next to, and HarnessRouter ships MCP servers as built-in tools · area: ai-llm
- [A2A](https://a2a-protocol.org/) — Agent2Agent protocol for communication between agents, named as an earlier agent protocol · area: ai-llm
- [AG-UI](https://github.com/ag-ui-protocol/ag-ui) — Agent-user interaction protocol for streaming agent events to front ends, named alongside MCP and A2A · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent; the issue's example is swapping it for Claude Code without changing product code · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, interchangeable with Codex behind HarnessRouter · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine that captures CUDA Graphs for several common batch sizes and pads or falls back to eager execution otherwise · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's LLM inference library, which also pre-captures CUDA Graphs for common execution shapes · area: ai-llm
- [CUDA Graphs](https://developer.nvidia.com/blog/cuda-graphs/) — CUDA feature that records a sequence of kernel launches once and replays it with one launch, removing CPU launch overhead during decoding · area: runtime

## Worth learning next

- Read a GPU profiler trace (for example Nsight Systems) of an LLM decode loop to spot launch gaps.
- Look at how vLLM picks CUDA graph batch sizes and how that affects memory when sizing inference pods on Kubernetes.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/a-full-walkthrough-on-multimodal
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a141d2b67c75c0a)
