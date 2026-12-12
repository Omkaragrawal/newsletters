---
title: "How to Build an AI Code Assistant"
source: "System Design One"
date: 2026-11-24
topic: ai-engineering
tags: [coding-agents, llm-inference, latency, system-design, evals]
link: "https://newsletter.systemdesign.one/p/how-to-build-ai-coding-assistant"
gmail_thread: "1a20d66efa3dbc40"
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

## Links

- [How to Build an AI Code Assistant](https://newsletter.systemdesign.one/p/how-to-build-ai-coding-assistant) — The guest post itself, which has no outbound content links beyond the guest author's own book, company and channel; the free part sets out the three modes (autocomplete, chat, agent), the shared architecture and the 300 ms autocomplete budget with FIM, speculative decoding, prefix caching and acceptance versus retention, and Parts 2 to 6 including the local build are for paid subscribers.

## Packages and tools

- [GitHub Copilot](https://github.com/features/copilot) — AI coding assistant; GitHub calls completion its most used feature and measures accepted and retained characters. · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor named as an existing assistant with autocomplete, chat and agent modes. · area: ai-llm
- [Windsurf](https://windsurf.com) — AI code editor named as an existing assistant. · area: ai-llm
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) — Anthropic's agentic coding tool, named as an existing assistant. · area: ai-llm
- [OpenAI Codex](https://openai.com/codex/) — OpenAI's coding agent, named as an existing assistant. · area: ai-llm
- [Sourcegraph Cody](https://sourcegraph.com/cody) — Coding assistant whose team cut single-line completion p75 latency from 1.8 s to under 900 ms and ranks open tabs by similarity for context. · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — Local model runner that the post's practical build uses for inference. · area: ai-llm
- [Qwen2.5-Coder](https://github.com/QwenLM/Qwen2.5-Coder) — Code model family with FIM tokens, used for the build's completion path. · area: ai-llm
- [Code Llama](https://github.com/meta-llama/codellama) — Meta's code models, some variants of which support fill-in-the-middle. · area: ai-llm
- [DeepSeek Coder](https://github.com/deepseek-ai/DeepSeek-Coder) — Code models with FIM-capable variants listed for autocomplete. · area: ai-llm

## Worth learning next

- Latency budgeting for LLM features in a Node.js API (debounce, TTFT, streaming).
- Sandboxing and approval gates for agent tool execution.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/how-to-build-ai-coding-assistant
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a20d66efa3dbc40)
