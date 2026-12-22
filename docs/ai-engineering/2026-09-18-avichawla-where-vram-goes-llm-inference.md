---
title: "Where does all the VRAM go during LLM inference?"
source: "Daily Dose of Data Science"
date: 2026-09-18
topic: ai-engineering
tags: [llm-inference, gpu, kv-cache, capacity-planning, mcp, agent-skills]
link: "https://blog.dailydoseofds.com/p/where-does-all-the-vram-go-during"
gmail_thread: "1a0b0d9dce52eabd"
---

## Summary

"The model fits on the GPU" is not the same as "the workload fits". The issue splits inference VRAM into four buckets (weights, KV cache, activations and workspace, runtime overhead), explains which grow with context, batch size and concurrency, and gives a sizing equation. A second item covers the MCP extension that lets agents discover and load skills from MCP servers on demand.

## Key takeaways

- Weights are the fixed bucket: an 8B-parameter model needs about 16 GB in FP16/BF16, 8 GB at 8-bit and 4 GB at 4-bit, plus quantization metadata; lower precision frees room but does not guarantee faster kernels.
- The KV cache scales with cached tokens and with active sequences (double either and it roughly doubles), so long conversations can use more VRAM than the weights; grouped-query attention and KV-cache quantization shrink it, and paged allocation plus prefix caching cut waste.
- Serving engines often pre-reserve most free memory for the KV pool at startup, so a GPU can look full before any traffic.
- Activations and workspace peak during prefill (prompt tokens processed in parallel) and do not accumulate per token, but the peak must still fit.
- Caching allocators, CUDA contexts, graph captures and fragmentation mean reserved memory exceeds live tensors; plan with VRAM = weights + KV cache + peak activations + runtime overhead + safety margin.
- MCP skills ride on the Resources primitive: a client discovers available skills, reads their metadata and loads a SKILL.md and its files only when needed, keeping the context window small (tools = what an agent can do, resources = what it can access, skills = how to run a workflow).

## Links

- [Where does all the VRAM go during LLM inference?](https://blog.dailydoseofds.com/p/where-does-all-the-vram-go-during) — The post with diagrams for each memory bucket and the MCP skills explainer. (not read: from issue text)
- [MCP skills extension](https://github.com/modelcontextprotocol/ext-skills) — Specification for serving and discovering agent skills through MCP servers. (not read: from issue text)

## Packages and tools

- [MCP ext-skills](https://github.com/modelcontextprotocol/ext-skills) — MCP extension for standard skill discovery and on-demand loading. · area: ai-llm

## Worth learning next

- Sizing GPU memory for a self-hosted model at your target concurrency and context length
- vLLM gpu_memory_utilization, paged attention and prefix caching settings
- Packaging team workflows as MCP-served skills

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/where-does-all-the-vram-go-during
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0b0d9dce52eabd)
