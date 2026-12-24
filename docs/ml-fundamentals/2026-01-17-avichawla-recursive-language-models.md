---
title: "Recursive Language Models"
source: "Daily Dose of Data Science"
date: 2026-01-17
topic: ml-fundamentals
tags: [long-context, context-engineering, research-papers, mcp, subagents]
link: "https://blog.dailydoseofds.com/p/recursive-language-models"
gmail_thread: "19bc8a586434e78d"
---

## Summary

The issue explains Recursive Language Models (RLMs), an inference approach from MIT aimed at "context rot", the drop in recall and reasoning as inputs grow even when they fit the window. Instead of sending the whole context with the query, an RLM stores the context as a variable in a Python REPL and gives the model tools to peek at it, grep it, split it and call itself recursively on the pieces, so the root call only ever sees its query, its code and sub-call results. A worked example filters 5,000 support tickets with a regex before a sub-call classifies the 50 relevant lines. A short opener covers Dynamic FastMCP, a library for MCP tools whose descriptions change per user or tenant.

## Key takeaways

- Treat long context as data to explore programmatically, not text to stuff into one prompt: peek at structure, filter with regex or keywords, partition, then recurse on small chunks.
- Each recursive call works like a function call: a smaller sub-problem in, a result back to the parent, keeping the root context window small throughout.
- Reported results: an RLM on GPT-5-mini beat plain GPT-5 on hard long-context benchmarks (over double the correct answers on some), at lower cost per query, and held up past 10M tokens; the paper reports median gains on GPT-5 of 26% over compaction and 13% over Claude Code.
- This mirrors how coding agents already work (list files, grep, read only the relevant snippets), so the same pattern applies to any agent you build over large corpora.
- Static MCP tool descriptions can't adapt to who is calling; generating them per user or tenant at request time helps the model pick the right tool on multi-tenant servers.

## Links

- [Dynamic FastMCP](https://github.com/ragieai/dynamic-fastmcp) — Ragie's Python library extending the official MCP SDK so tool descriptions and behaviour depend on user, tenant and request path; mounts on FastAPI with auth and powers Ragie's multi-tenant MCP server.
- [Making MCP tool use feel natural with context-aware tools](https://www.ragie.ai/blog/making-mcp-tool-use-feel-natural-with-context-aware-tools) — Ragie's write-up on why generic static tool descriptions leave LLMs guessing, especially when each customer's data differs.
- [Recursive Language Models (paper)](https://arxiv.org/abs/2512.24601) — Zhang, Kraska and Khattab keep the prompt outside the model and let it inspect, split and call itself on parts; RLMs beat frontier models and long-context scaffolds at similar cost, and a post-trained RLM-Qwen3-8B gains 28.3% over its base model.
- [rlm (code)](https://github.com/alexzhang13/rlm) — The `rlms` Python package (3.11+) that swaps a normal LLM call for a recursive one, with local, Docker, Modal, E2B and other REPL environments and OpenAI, Anthropic, OpenRouter or vLLM backends.

## Packages and tools

- [rlms](https://github.com/alexzhang13/rlm) — Inference engine for Recursive Language Models with pluggable REPL sandboxes and model backends. · area: ai-llm
- [dynamic-fastmcp](https://github.com/ragieai/dynamic-fastmcp) — Context-aware MCP tools whose descriptions vary by user, tenant and request; integrates with FastAPI. · area: ai-llm
- [FastAPI](https://fastapi.tiangolo.com/) — Python web framework the MCP server mounts onto. · area: web-frameworks
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent cited as already working the RLM way (grep and read only what is needed). · area: ai-llm

## Worth learning next

- Building an agent tool loop over a large dataset in Node.js: expose search/filter tools instead of loading everything into context.
- Sub-agent patterns in Claude Code and how they keep the main context small.
- Multi-tenant MCP server design: per-tenant tool descriptions and authorisation.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/recursive-language-models
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bc8a586434e78d)
