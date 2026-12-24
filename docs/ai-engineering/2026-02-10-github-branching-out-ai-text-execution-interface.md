---
title: "The era of \"AI as text\" is over. Execution is the new interface."
source: "GitHub (Branching Out, LinkedIn)"
date: 2026-02-10
topic: ai-engineering
tags: [ai-agents, mcp, github-copilot, agent-harness]
link: "https://github.blog/ai-and-ml/github-copilot/the-era-of-ai-as-text-is-over-execution-is-the-new-interface/"
gmail_thread: "19c4884c8d75086e"
---

## Summary

GitHub's LinkedIn newsletter introduces the GitHub Copilot SDK, which exposes the planning and execution engine behind the Copilot CLI as a library you embed in your own application. Instead of building your own orchestration layer (planner, tool wiring, retries, model routing, safety limits), your app passes intent and constraints and the agent plans, edits files, runs commands and recovers from errors. It gives three patterns for using it.

## Key takeaways

- Pattern 1, delegate execution: expose one action such as "prep this repository for release" and pass intent plus constraints instead of hard-coding brittle script steps.
- Pattern 2, runtime context through tools: put domain knowledge in tools or agent skills served over MCP (ownership data, past decisions, internal API schemas) rather than piling behaviour into prompts that are hard to test.
- Pattern 3, run outside the IDE: trigger the agent from events or file changes inside desktop apps, internal tools, background services or SaaS backends, so the agent becomes infrastructure rather than an assistant.
- The pitch is that the orchestration loop is undifferentiated work; reuse a production-tested harness and keep your effort on tools, permissions and constraints.

## Links

- [The era of "AI as text" is over (GitHub blog)](https://github.blog/ai-and-ml/github-copilot/the-era-of-ai-as-text-is-over-execution-is-the-new-interface/) — The same article on GitHub's blog, with the language-specific recipes it points to. (not read: fetch limit)
- [Build an agent into any app with the GitHub Copilot SDK](https://github.blog/news-insights/product-news/build-an-agent-into-any-app-with-the-github-copilot-sdk/) — GitHub's announcement of the SDK and how to build an app with custom tools on it. (not read: fetch limit)

## Packages and tools

- [GitHub Copilot SDK](https://github.com/github/copilot-sdk) — SDK that embeds the Copilot CLI's agent loop (planning, tool calls, file edits, retries) in your own app, with MCP for custom tools. · area: ai-llm
- [GitHub Copilot CLI](https://github.com/github/copilot-cli) — Terminal coding agent whose execution engine the SDK exposes. · area: ai-llm

## Worth learning next

- Embedding an agent loop in a Node.js service: permission boundaries, sandboxed command execution and timeouts.
- Writing MCP servers that expose internal data (service ownership, schemas) safely to agents.

## Source

- Issue on the web: https://github.blog/ai-and-ml/github-copilot/the-era-of-ai-as-text-is-over-execution-is-the-new-interface/
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c4884c8d75086e)
