---
title: "Build Portable ML Models with ONNX"
source: "Daily Dose of Data Science"
date: 2026-01-20
topic: ml-fundamentals
tags: [onnx, model-deployment, mlops, inference, ollama]
link: "https://blog.dailydoseofds.com/p/build-portable-ml-models-with-onnx"
gmail_thread: "19bd85c5293eeed9"
---

## Summary

Explains ONNX (Open Neural Network Exchange) as the bridge between the framework a model is trained in (PyTorch, TensorFlow) and wherever it has to run (a C++ service, a phone, a GPU runtime, CPU-only servers). An ONNX file is a saved computation graph with a standard operator set, explicit tensor shapes, metadata and weights; ONNX Runtime then optimises that graph, splits it across hardware backends and executes it. The issue lists the caveats and ends with a short item on Ollama adding Anthropic Messages API compatibility, so Claude Code can run on local open-weight models.

## Key takeaways

- The flow to remember: train in PyTorch or TensorFlow, export to ONNX, run anywhere with ONNX Runtime; this avoids writing custom export logic for every deployment target.
- ONNX is only a format; ONNX Runtime does the work (graph optimisations, partitioning across execution providers, running each subgraph).
- Caveats: not every framework op maps to an ONNX operator, execution-provider coverage varies by hardware, partitioning is heuristic, startup can be slower for complex models, mixed precision can cause small numeric drift, and custom ops need extra work, so validate outputs before production.
- Ollama now speaks the Anthropic Messages API, so tools built for Claude (such as Claude Code's agent loop and tool use) can point at local models.

## Links

- [Claude Code with Anthropic API compatibility](https://ollama.com/blog/claude) — Ollama's announcement that its server accepts Anthropic Messages API calls, letting Claude Code run against local open models. (not read: fetch limit)

## Packages and tools

- [ONNX](https://github.com/onnx/onnx) — Open format for ML models: computation graph, standard operators and weights. · area: ai-llm
- [ONNX Runtime](https://github.com/microsoft/onnxruntime) — Cross-platform inference engine for ONNX models with pluggable execution providers. · area: ai-llm
- [onnxruntime-node](https://www.npmjs.com/package/onnxruntime-node) — Node.js bindings for ONNX Runtime, for serving exported models from a Node backend. · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — Local model runner; now offers an Anthropic-compatible API ([docs](https://docs.ollama.com/api/anthropic-compatibility)). · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent that can now be pointed at Ollama-served models. · area: ai-llm

## Worth learning next

- Running an exported ONNX model inside a Node.js service with onnxruntime-node and measuring latency against a Python server.
- Checking numeric drift between the original framework and ONNX Runtime with a fixed test set.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-portable-ml-models-with-onnx
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bd85c5293eeed9)
