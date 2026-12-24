---
title: "EP215: The Anatomy of an AI Agent"
source: "ByteByteGo"
date: 2026-05-16
topic: ai-engineering
tags: [ai-agents, context-engineering, api-design, grpc, graphql, git]
link: "https://blog.bytebytego.com/p/ep215-the-anatomy-of-an-ai-agent"
gmail_thread: "19e316d76d811cc6"
---

## Summary

This week's system design refresher has five items. A video explains prompt injection. The lead piece breaks an AI agent into a brain (the LLM), planning, tools, memory and the loop that ties them together, plus guardrails. A REST vs GraphQL vs gRPC comparison gives each style's trade-offs and a rule of thumb. A "burger" diagram lists the nine sources Claude Code assembles into the context window before each model call. The last item contrasts `git fetch`, `git pull` and `git pull --rebase`.

## Key takeaways

- An agent is a while-loop: the LLM picks an action, the system runs it (usually a tool call, often over MCP), the result is evaluated and fed back, until a final answer; the change from chatbot to agent is that the model makes choices instead of writing text.
- Guardrails scale with autonomy: sandboxing, human checkpoints, token limits, output validation and scope limits are what stop an agent loop from becoming expensive chaos.
- Claude Code treats context as scarce and builds it from nine layers: system prompt, environment info (git status, date), a four-level CLAUDE.md hierarchy (managed, user, project, local), up to five auto-retrieved memory files, path-scoped rules loaded lazily, tool and skill metadata with deferred tool definitions, conversation history, tool results, and compacted summaries of older turns.
- API rule of thumb: REST for public APIs and broad compatibility (cache-friendly but chatty, prone to over- or under-fetching), GraphQL when clients need flexible aggregated views (but resolvers, N+1 queries, caching and query-cost limits get harder), gRPC for internal service-to-service calls where latency matters (protobuf contracts and HTTP/2 streaming, but needs gRPC-Web for browsers and is harder to debug).
- `git fetch` only updates `origin/*` and is safe for inspection; `git pull` fetches then merges with a merge commit; `git pull --rebase` replays your local commits on top for a linear history, best before opening a PR.

## Links

- Prompt Injection, Clearly Explained (YouTube) and the sponsor slot are linked only through Substack redirects. (not read: failed)
- The rest of the issue is self-contained text and diagrams with no further content links.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, whose nine-layer context assembly is diagrammed. · area: ai-llm
- [gRPC](https://grpc.io/) — RPC framework over HTTP/2 with protobuf contracts and streaming. · area: http-networking
- [GraphQL](https://graphql.org/) — Query language letting clients request an exact data shape from one endpoint. · area: http-networking
- [Git](https://git-scm.com/) — Version control; fetch, pull and pull --rebase compared. · area: cli-terminal

## Worth learning next

- Guarding against N+1 queries in a Node.js GraphQL server (DataLoader) and adding query-cost limits.
- Context layering for your own agents: which instructions are always loaded and which load lazily by path or task.
- Adding output validation and token budgets around an agent loop before giving it more autonomy.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep215-the-anatomy-of-an-ai-agent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e316d76d811cc6)
