---
title: "The Four Types of Agent Loops"
source: "Daily Dose of Data Science"
date: 2026-07-14
topic: ai-engineering
tags: [loop-engineering, agents, sparse-attention, kv-cache, inference, mcp]
link: "https://blog.dailydoseofds.com/p/the-four-types-of-agent-loops"
gmail_thread: "19f6174498a2f8a2"
---

## Summary

Three parts. A sponsored opener shows a Hugging Face fine-tuning studio built as an MCP App with the mcp-use SDK, so LLMs can be fine-tuned from inside Claude. The main piece splits "loop engineering" into four structures (turn-based, goal-based, time-based, proactive) defined by what starts a run and what decides it is done. The third explains SparDA, an NVIDIA/MIT transformer change that adds a fourth "Forecast" projection so each layer predicts the KV blocks the next layer needs, letting offloaded cache be prefetched while the current layer computes.

## Key takeaways

- Every agent loop answers two questions: what triggers a run and what decides the work is done. Turn-based leaves both to the human; goal-based (a `/goal` with success criteria and a budget, checked by an evaluator model) automates "done"; time-based (`/loop` locally, `/schedule` in the cloud) automates the trigger; proactive loops automate both and pick a triage-fix-review workflow at run time.
- Match loop to task: exploratory work stays turn-based, measurable outcomes suit goal loops, known recurring chores suit time loops, unpredictable standing duties suit proactive loops; the more you hand off, the less you monitor yourself.
- In sparse attention with CPU-offloaded KV cache, the attention query drives block selection, so a layer can't fetch its blocks until it is already running and the GPU stalls on the copy at every layer of every decode step.
- SparDA's Forecast head (one per GQA group, no per-head softmax scoring) from layer L picks blocks for layer L+1, so the copy runs on a separate CUDA stream overlapped with compute. It adds 33.5M parameters to an 8B model (0.41%), trained with a KL loss against the original selector.
- Reported results: decode up to 1.7x and prefill up to 1.25x faster than the sparse offload baseline, +6.5 on long reasoning for NOSA-8B, and up to 5.3x decode throughput because freed GPU memory allows bigger batches. The lookahead only pays off during decode with offload.
- mcp-use ties any MCP tool to a React widget (MCP Apps standard) and handles registration, prop mapping, bundling and hot reload.

## Links

- [The four types of agent loops](https://blog.dailydoseofds.com/p/prompt-context-harness-and-loop-engineering) — The publication's fuller breakdown of loop engineering alongside prompt, context and harness engineering. (not read: fetch limit)
- [SparDA paper](https://arxiv.org/abs/2606.04511) — NVIDIA and MIT's paper adding a Forecast projection that predicts the next layer's KV blocks for prefetching under CPU offload. (not read: fetch limit)
- [KV caching in LLMs, explained visually](https://www.dailydoseofds.com/p/kv-caching-in-llms-explained-visually/) — First-principles explainer on why models cache keys and values, why the cache grows per token, and the speed difference with and without it. (not read: fetch limit)
- [Hugging Face fine-tuning studio MCP App](https://github.com/patchy631/ai-engineering-hub/tree/main/finetune-studio-mcp-app) — Code for the studio that searches the HF Hub, formats chat templates, sets LoRA and training options and runs on AutoTrain from inside Claude. (not read: fetch limit)

## Packages and tools

- [mcp-use](https://github.com/mcp-use/mcp-use) — Open-source full-stack framework for MCP Apps: tool handlers paired with React widgets, bundling and hot reload. · area: ai-llm
- [AutoTrain](https://github.com/huggingface/autotrain-advanced) — Hugging Face's managed training service that runs the studio's fine-tuning jobs. · area: ai-llm

## Worth learning next

- Map your own recurring engineering chores (flaky tests, CI fixes, alert triage) onto the four loop types and pick the cheapest one that fits.
- KV-cache offload and prefetch in inference servers (vLLM, SGLang) and how sparse attention changes memory pressure at long context.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-four-types-of-agent-loops
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f6174498a2f8a2)
