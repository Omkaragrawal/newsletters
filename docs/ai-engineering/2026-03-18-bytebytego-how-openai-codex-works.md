---
title: "How OpenAI Codex Works"
source: "ByteByteGo"
date: 2026-03-18
topic: ai-engineering
tags: [codex, agent-harness, agent-loop, prompt-caching, context-compaction, json-rpc]
link: "https://blog.bytebytego.com/p/how-openai-codex-works"
gmail_thread: "19d019574e9084e2"
---

## Summary

A walk through OpenAI's own engineering posts on Codex, its coding agent. The model (codex-1, an o3 variant tuned for software work) is one part; most of the engineering is the harness around it. The article covers the agent loop of inference and tool calls, how the prompt is layered from several sources and why its size grows quadratically over a conversation, how prompt caching and compaction keep that affordable, and how the team moved from exposing Codex over MCP to a bidirectional JSON-RPC "App Server" that every surface (CLI, VS Code, desktop, web, Xcode, JetBrains) shares.

## Key takeaways

- The agent loop: build the prompt, call the model, and if it returns a tool call (shell command, test run, linter, type checker), execute it, append the output and call again, until the model returns a message; one "fix the auth bug" request can take dozens of iterations.
- The prompt is stacked in layers with roles (system, developer, user): system message, tool definitions, model instructions, developer config, sandbox rules, AGENTS.md contents, environment (cwd, shell), and finally the user's text, so it is large before the user types anything.
- Resending full history each turn makes total payload grow quadratically. OpenAI accepts this to keep requests stateless and support Zero Data Retention, and relies on prompt caching: because new content is only appended, the old prompt is an exact prefix and computation stays close to linear.
- The cache prefix is fragile: changing model, tools or sandbox config mid-conversation breaks it, and a bug that listed MCP tools in inconsistent order was enough to wreck cache hits. Keep tool lists deterministically ordered.
- When the context window fills, Codex compacts history into a smaller representation (an encrypted payload carrying the model's latent state), so long threads degrade and starting a fresh thread per task often works better.
- MCP couldn't carry rich agent interactions (streaming progress, pausing for approval, emitting diffs), so Codex core is wrapped in a bidirectional JSON-RPC App Server over stdio; the server can ask the client for "allow/deny" approval mid-turn, and the backward-compatible protocol lets partners ship clients on their own release cycles.

## Links

- [Introducing Codex](https://openai.com/index/introducing-codex/) — OpenAI's launch post for the cloud coding agent: each task runs in an isolated sandbox preloaded with the repository, and several tasks can run in parallel. (not read: fetch limit)
- [Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop) — OpenAI's engineering post on the loop, prompt layering, statelessness, prompt caching and compaction. (not read: fetch limit)
- [Unlocking the Codex harness: how we built the App Server](https://openai.com/index/unlocking-the-codex-harness) — OpenAI's post on why MCP wasn't enough and how the JSON-RPC App Server serves every Codex client. (not read: fetch limit)

## Packages and tools

- [OpenAI Codex](https://github.com/openai/codex) — OpenAI's coding agent: CLI, IDE extensions, desktop and web, sharing one core · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Tool protocol the team first tried for IDE integration · area: ai-llm

## Worth learning next

- Check your own LLM calls for cache-breaking changes in the prompt prefix (tool order, timestamps, config) and measure cache hit rates.
- Design a small JSON-RPC over stdio protocol for a Node.js agent with server-to-client approval requests.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-openai-codex-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d019574e9084e2)
