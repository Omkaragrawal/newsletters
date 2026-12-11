---
title: "How to Build an AI Code Assistant"
source: "System Design One"
date: 2026-11-24
topic: ai-engineering
tags: [coding-agents, llm-inference, latency, system-design, evals]
link: "https://newsletter.systemdesign.one/p/how-to-build-ai-coding-assistant"
---

## Summary

A system design of an AI code assistant split into its three very different modes: autocomplete (constrained by latency), chat over a codebase (constrained by finding the right context) and agent mode (constrained by trust). The free part designs the shared architecture and goes deep on autocomplete's ~300 ms budget; the chat, agent, evaluation and build sections are for paid subscribers.

## Key takeaways

- Each mode needs a different model, context strategy and evaluation; a router sends complex chat/agent work to a large model and simple work to a small one, while autocomplete calls a dedicated fill-in-the-middle (FIM) model directly.
- Shared tools: grep/read_file/find_files exploration, AST symbol lookup, and optional embedding RAG for large repos; agents run in isolated containers with command allowlists, path restrictions and approval-gated diffs.
- The autocomplete budget is split across debounce, context assembly, tokenisation, time-to-first-token (usually dominant) and streaming, so context gathering competes with inference; send only cursor-adjacent code, open tabs, recent edits and imports, ranked by relevance.
- FIM models generate between prefix and suffix using special tokens (for example Qwen's `<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), avoiding the duplicated or misplaced output chat models produce.
- Speculative decoding speeds token generation and prefix caching cuts prompt processing; a fast 1-3B model usually beats a 7B model that misses the deadline on a third of requests.
- Measure retention (accepted characters that survive later edits), not just acceptance rate, which rewards trivial suggestions.

## Worth learning next

- Latency budgeting for LLM features in a Node.js API (debounce, TTFT, streaming).
- Sandboxing and approval gates for agent tool execution.
