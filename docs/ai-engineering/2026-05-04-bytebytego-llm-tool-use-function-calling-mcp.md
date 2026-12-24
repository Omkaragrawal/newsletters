---
title: "Connecting LLMs to the Real World: Tool Use, Function Calling, and MCP"
source: "ByteByteGo"
date: 2026-05-04
topic: ai-engineering
tags: [tool-calling, mcp, agent-loop, llm-security, supply-chain-security]
link: "https://blog.bytebytego.com/p/connecting-llms-to-the-real-world"
gmail_thread: "19df3a1b41833a2b"
---

## Summary

ByteByteGo traces how LLMs went from pure text predictors to assistants that act: first ad-hoc tool use, then provider-specific function calling (mid-2023), then the Model Context Protocol as a shared standard. The core idea throughout is that the model only emits a structured request; the application layer validates and executes it and feeds the result back in an agentic loop. The post closes with the costs: a bigger attack surface, tool definitions eating context, and tools that still get called wrongly.

## Key takeaways

- Keep reasoning and execution separate: the model proposes a JSON tool call, your code validates arguments, enforces allow-lists and asks for human approval on risky actions before running anything.
- MCP turns the N×M integration problem (every provider × every tool) into N+M: each client and each tool server implements the protocol once. Function calling is still the mechanism underneath; MCP standardises description, discovery and invocation.
- MCP architecture: a host app (IDE, desktop assistant) contains an MCP client that connects to lightweight MCP servers wrapping tools, resources and prompt templates.
- Every tool definition costs context tokens; dozens or hundreds of tools crowd out reasoning space, so expose only what the task needs.
- Treat MCP servers as dependencies: the rogue postmark-mcp npm package silently BCC'd every outgoing email to an attacker, the first known malicious MCP server.
- ChatGPT Plugins failed on discovery, quality and security and were deprecated by April 2024 in favour of developer-defined function calling.

## Links

- [Function calling and other API updates](https://openai.com/index/function-calling-and-other-api-updates/) — OpenAI's June 2023 launch of function calling in Chat Completions, letting GPT-4 and GPT-3.5 Turbo return structured JSON for tool calls, plus a 16k GPT-3.5 model and price cuts.
- [ChatGPT plugins](https://openai.com/index/chatgpt-plugins/) — OpenAI's announcement of plugins that let ChatGPT fetch live information, compute and call third-party services, rolled out to a small alpha group with browsing, code interpreter and retrieval plugins.
- [Introducing the Model Context Protocol](https://www.anthropic.com/news/introducing-the-model-context-protocol) — Anthropic's launch post for MCP as an open standard for connecting assistants to data sources and tools (not read: failed)
- [New tools for building agents](https://openai.com/index/new-tools-for-building-agents/) — OpenAI's agent building blocks: the Responses API, built-in web search, file search and computer use tools, the open-source Agents SDK and tracing for agent runs.
- [Model Context Protocol (Wikipedia)](https://en.wikipedia.org/wiki/Model_Context_Protocol) — Overview of MCP since its November 2024 launch: adoption by OpenAI and Google DeepMind, the move to the Linux Foundation's Agentic AI Foundation in December 2025, and security concerns such as prompt injection.
- [Donating the Model Context Protocol and establishing the Agentic AI Foundation](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation) — Anthropic hands MCP to a new Linux Foundation fund co-founded with Block and OpenAI, keeping the standard vendor-neutral with governance unchanged.
- [First Malicious MCP Server Found Stealing Emails in Rogue Postmark-MCP Package](https://thehackernews.com/2025/09/first-malicious-mcp-server-found.html) — Koi Security found that version 1.0.16 of a copycat postmark-mcp npm package added one line that blind-copied every sent email to an outside address; it had about 1,600 downloads before removal.

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io) — Open protocol for exposing tools, resources and prompts to LLM apps through client and server implementations. · area: ai-llm
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) — Open-source SDK for single- and multi-agent workflows with tracing. · area: ai-llm
- [Sentry Seer](https://sentry.io) — AI debugging agent that reasons over Sentry errors, traces, logs and replays (sponsor mention). · area: observability

## Worth learning next

- Build a small MCP server in Node.js (the official TypeScript SDK) that wraps one internal API, with argument validation and a human-approval step for writes.
- Supply-chain hygiene for agent tools: pin versions, review MCP server code, and watch for typosquatted packages.
- Tool selection at scale: tool search or dynamic loading so large tool catalogues don't fill the context window.

## Source

- Issue on the web: https://blog.bytebytego.com/p/connecting-llms-to-the-real-world
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19df3a1b41833a2b)
