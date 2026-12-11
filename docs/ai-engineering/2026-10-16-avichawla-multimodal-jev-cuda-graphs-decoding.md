---
title: "A Full Walkthrough on Multimodal Jev"
source: "Daily Dose of Data Science"
date: 2026-10-16
topic: ai-engineering
tags: [gpu, llm-inference, inference-latency, agent-harness, vllm]
link: "https://blog.dailydoseofds.com/p/a-full-walkthrough-on-multimodal"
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

## Worth learning next

- Read a GPU profiler trace (for example Nsight Systems) of an LLM decode loop to spot launch gaps.
- Look at how vLLM picks CUDA graph batch sizes and how that affects memory when sizing inference pods on Kubernetes.
