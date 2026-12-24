---
title: "How ChatGPT Optimizes its Agent Loop: Harness, API, and Inference"
source: "ByteByteGo"
date: 2026-07-29
topic: ai-engineering
tags: [agent-harness, prompt-caching, websockets, speculative-decoding, kv-cache, prefill-decode]
link: "https://blog.bytebytego.com/p/how-chatgpt-optimizes-its-agent-loop"
gmail_thread: "19fae7a59584f2e6"
---

## Summary

ByteByteGo spoke with the OpenAI engineers behind Codex and ChatGPT Work about how they cut the cost per successful agent task. An agent request passes through three layers: the harness (runs the tool loop and owns the conversation), the API layer (auth, rate limits, tokenisation, safety checks, streaming) and the inference layer (GPU fleets running the model). A single task can loop through these layers 100+ times, and most of the waste is repeated work: resending history, retokenising text, reprocessing prompts. The article explains the optimisation at each layer and closes with OpenAI's lessons: keep designs simple, use the agent to optimise its own stack, and optimise end to end.

## Key takeaways

- The unifying principle is "never pay for the same work twice": the harness sends only what is new, the API tokenises only the delta, and inference routes conversations back to the GPU that already holds their cache.
- Per-call overhead compounds in agent loops: one extra second per model call adds about half a minute to a long task.
- Harness: a persistent WebSocket replaces per-call HTTPS (no repeated TCP/TLS handshakes), and follow-up messages carry only the new tool output plus a `previous_response_id`, so the server rebuilds the context from stored state.
- Prompt caching needs byte-identical prefixes: Codex once serialised MCP tool definitions from a hash map in a non-deterministic order, which silently broke cache hits. Keep history append-only and keep volatile state (like approval settings) out of the prompt.
- Deferred tool discovery keeps hundreds of MCP/integration schemas out of the prompt; the model gets core tools plus one `tool_search` tool, backed by plain BM25 lexical search rather than embeddings. Schema compaction and conversation compaction shrink context further.
- Code Mode lets the model write a small JavaScript program that calls several tools in parallel and returns only the final result, saving round trips and keeping intermediate data out of context.
- API layer: with server-side state, tokenisation cost becomes close to O(1) per call (only the new items) instead of O(conversation length); safety classifiers run in parallel with prefill so they hide inside time-to-first-token.
- Hardware detail matters: behind identical Kubernetes machine labels, older Broadwell CPUs gave about 20% worse TTFT and used about twice the CPU of newer Ice Lake chips, so OpenAI now weights traffic and capacity planning by CPU generation.
- Inference: cache-aware routing balances "least busy machine" against "machine that already has this conversation's KV cache"; eviction policies are tested against production traces; speculative decoding is judged by average acceptance length; prefill (compute-bound) and decode (memory-bound) run on separate fleets with the KV cache shipped between them.

## Links

- [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/) — Independent benchmark site the article cites for comparing coding agents on score and cost per task (the email only had a tracking link to the index page). (not read: fetch limit)

## Packages and tools

- [Codex](https://openai.com/codex/) — OpenAI's coding agent whose harness, API and inference stack the article describes. · area: ai-llm
- [Crusoe Serverless Fine-Tuning](https://crusoe.ai/) — Sponsor: fine-tuning billed per training token with early stopping instead of per GPU-hour. · area: ai-llm

## Worth learning next

- Prompt-cache-friendly prompt layout in your own LLM calls: stable system prompt and tool order first, append-only history, volatile data last.
- WebSocket vs SSE for streaming LLM responses from a Node.js backend, including reconnects during deploys.
- How KV caches, prefill/decode disaggregation and speculative decoding work in serving engines like vLLM.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-chatgpt-optimizes-its-agent-loop
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fae7a59584f2e6)
