---
title: "6 LLM Deployment Formats in Production"
source: "Daily Dose of Data Science"
date: 2026-07-30
topic: ai-engineering
tags: [model-deployment, gguf, onnx, model-serving, data-leakage, llmops]
link: "https://blog.dailydoseofds.com/p/6-llm-deployment-formats-in-production"
gmail_thread: "19faf9bc575f6819"
---

## Summary

The main piece explains the six file formats LLMs ship in for production and the trade-off running through them: the faster a model file runs, the fewer machines can run it, because speed comes from baking hardware-specific choices into the file. That is why labs build the same model several times, once per chip or runtime. A second section covers data leakage in ML pipelines: how it sneaks in through train/test contamination, preprocessing fitted on the whole dataset and target-derived features, and how to catch it. The issue opens with a sponsored segment on agent web search.

## Key takeaways

- Rule of thumb: stay as portable (high on the list) as your latency budget allows, because each step down trades hardware flexibility for speed.
- Pickle (`.pt`) and safetensors both hold raw weights and run anywhere Python runs; pickle is executable instructions, so loading an untrusted checkpoint can run a malicious payload, while safetensors stores plain numbers laid out for memory.
- GGUF (llama.cpp's format) bundles weights, tokenizer and chat template in one file so llama.cpp or Ollama can run it with no ML framework installed.
- ONNX fixes the operations and their order but leaves the hardware open; the runtime picks CPU, CUDA or an NPU at load time.
- MLX targets Apple silicon's unified CPU/GPU memory so weights are never copied, and TensorRT compiles to machine code for one specific NVIDIA GPU, so the file will not load on another architecture.
- Data leakage: fit scalers and encoders on the training split only, split before any processing, keep chronological order for time-series validation, and treat any feature not available at prediction time as a leak.
- Leak detectors: a steep drop from validation to holdout, one feature with overwhelming importance, or a nonsensical setup (like predicting 2019 with a 2020 model) that still scores well.

## Links

- The issue links each of the 14 parts of Daily Dose of DS's LLMOps crash course (building blocks, decoding, prompting, context engineering, memory, evals, fine-tuning, inference optimisation, serving with vLLM) and parts 1 and 6 of its 18-part MLOps course; the email only had tracking links for these.

## Packages and tools

- [safetensors](https://github.com/huggingface/safetensors) — Safe, fast tensor storage format from Hugging Face that cannot run code on load. · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — C/C++ LLM inference engine that runs GGUF files without a Python ML stack. · area: ai-llm
- [Ollama](https://ollama.com/) — Local LLM runner built on llama.cpp and GGUF. · area: ai-llm
- [ONNX Runtime](https://onnxruntime.ai/) — Cross-platform runtime for ONNX models on CPU, GPU and NPUs. · area: ai-llm
- [MLX](https://github.com/ml-explore/mlx) — Apple's array framework for machine learning on Apple silicon. · area: ai-llm
- [TensorRT](https://developer.nvidia.com/tensorrt) — NVIDIA's compiler and runtime for GPU-specific optimised inference. · area: ai-llm

## Worth learning next

- Safe model loading in production: why `torch.load` on untrusted files is a supply-chain risk and how safetensors avoids it.
- Choosing between GGUF/Ollama, ONNX Runtime and vLLM for self-hosting a model behind a Node.js API.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/6-llm-deployment-formats-in-production
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19faf9bc575f6819)
