---
title: "WebMCP By Google, Clearly Explained!"
source: "Daily Dose of Data Science"
date: 2026-08-31
topic: ai-engineering
tags: [webmcp, browser-agents, agent-tools, mcp, inference-serving]
link: "https://blog.dailydoseofds.com/p/webmcp-by-google-clearly-explained"
gmail_thread: "1a058102c6f23f1a"
---

## Summary

Avi Chawla explains WebMCP, a browser API from the Chrome and Edge teams that lets a website declare its own actions (search, add to cart, book) with names, descriptions and JSON Schema inputs, so a visiting agent calls them instead of clicking around screenshots. He places it among six ways an agent can reach an app (raw API, backend MCP server, computer use, browser automation, WebMCP, the site's own assistant) and shows both the JavaScript and the HTML-form way to register tools. The issue opens with Superlinked's open-source SIE, an inference engine that serves many small models from one GPU process.

## Key takeaways

- The six agent-to-app paths differ on three axes: whose agent does the work, what the user must configure, and what the agent receives; WebMCP is the only one that lets you bring your own agent, needs no setup and gives typed, named actions.
- WebMCP tools run inside the user's existing browser session, so there is no API key or separate login for the agent, and the tool list can change with state (read-only tools when logged out, cart and checkout after sign-in).
- Registering a tool is one `document.modelContext.registerTool({ name, description, inputSchema, execute })` call whose `execute` reuses the same function your button already calls; plain forms need only `toolname` and `tooldescription` attributes and the browser builds the schema.
- Because inputs are JSON Schema, the same tool definitions work with Claude, GPT and Gemini tool calling.
- It is early: one browser family ships it behind a trial, the spec is not final, and today only the browser's own agent calls these tools.
- On self-hosting: one server per model (vLLM for the LLM, TEI for embeddings, FastAPI wrappers for the rest) keeps idle GPU memory reserved; serving all models from one process with load-on-demand and LRU eviction is the structural fix, claimed at about 4x lower cost.

## Links

- [WebMCP (Chrome for Developers docs)](https://developer.chrome.com/docs/ai/webmcp) — The official documentation for the WebMCP browser API, its imperative and declarative (form) APIs and how to try it. (not read: fetch limit)

## Packages and tools

- [WebMCP](https://developer.chrome.com/docs/ai/webmcp) — Browser API for sites to expose typed actions to visiting agents via `document.modelContext.registerTool` or form attributes. · area: ai-llm
- [SIE (Superlinked Inference Engine)](https://github.com/superlinked/sie) — Apache 2.0 server running 85+ models (embedders, rerankers, extractors, small LLMs) behind one OpenAI-compatible API with encode, score, extract and generate calls and LRU model eviction. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM inference server. · area: ai-llm
- [Text Embeddings Inference (TEI)](https://github.com/huggingface/text-embeddings-inference) — Hugging Face server for embedding models. · area: ai-llm

## Worth learning next

- Exposing an existing Node.js-backed web app's actions as WebMCP tools and as a backend MCP server, and when each fits.
- Agent authorization when tools run in the user's session: CSRF, confirmation steps and limiting destructive actions.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/webmcp-by-google-clearly-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a058102c6f23f1a)
