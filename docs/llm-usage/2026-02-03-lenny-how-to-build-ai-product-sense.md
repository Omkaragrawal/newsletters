---
title: "How to build AI product sense"
source: "Lenny's Newsletter"
date: 2026-02-03
topic: llm-usage
tags: [cursor, coding-agents, tool-calling, ai-product, context-engineering, mcp]
link: "https://www.lennysnewsletter.com/p/how-to-build-ai-product-sense"
gmail_thread: "19c23c4d0a4da259"
---

## Summary

Tal Raviv and Aman Khan argue that the fastest way to build intuition for AI products is to do everyday, non-technical work inside a coding agent such as Cursor or Claude Code, because these tools show their reasoning, tool calls and context window instead of hiding them. The post is an interactive tutorial: you can paste a prompt into Cursor's agent mode and have it fetch and teach the rest of the post step by step. The free part walks through Cursor's three panes (agent chat, editor, file explorer), Ask versus Agent mode, editing a file with the agent, comparing models on the same task, and asking the agent to list its tool calls and available tools, then explains MCP. Steps 7 to 10, which build a small personal operating system with RAG, memory and context engineering, are for paid subscribers only.

## Key takeaways

- Coding agents are a better learning tool than chat UIs because you can watch tool calls, reasoning and context filling up, and you hit the same failures (such as context rot) that AI product teams hit.
- Ask the agent "walk me through each step you used" and "list every tool available to you": most coding-agent work runs on a small set of file tools like `read_file` and `search_replace`.
- Models differ in tool-calling behaviour, not just answer quality: in their test Gemini used three tool calls where Opus used two, OpenAI models stumbled on Cursor's `apply_patch`, and Claude refused to rewrite copyrighted lyrics unless framed as parody.
- The harness (Cursor, the "MCP client") runs the tools; the LLM only emits text asking for them. Think of an agent as a three-way group chat between a human, an LLM and tools.
- MCP is a standard plug so each SaaS vendor builds one connector that works with every LLM, but most agent tools are not MCP.
- Keeping knowledge in files the agent edits (rather than long chat histories) makes chats disposable and the knowledge base improve daily.

## Links

- [Build AI Product Sense interactive tutorial](https://buildaiproductsense.com/magicschoolbus) — The version of the post that the Cursor prompt fetches so the agent can tutor you through it. (not read: fetch limit)
- [Build your personal AI copilot](https://www.lennysnewsletter.com/p/build-your-personal-ai-copilot) — Earlier post on creating an AI thinking partner in ChatGPT or Claude projects, cited for the core concepts. (not read: fetch limit)
- [Cursor blog: Codex model harness](https://cursor.com/blog/codex-model-harness) — Cursor's post on tuning its harness for OpenAI's Codex models, cited as the reason `apply_patch` failures are now rarer. (not read: fetch limit)
- [Everyone should be using Claude Code](https://www.lennysnewsletter.com/p/everyone-should-be-using-claude-code) — Lenny's post on using Claude Code for non-technical tasks, cited for agents running terminal commands on non-coding requests. (not read: fetch limit)
- [Surge AI: RL environments and the real world](https://surgehq.ai/blog/rl-envs-real-world) — Cited for the point that tool calling is a separate model skill from reasoning or writing quality. (not read: fetch limit)
- [AI agents are a WhatsApp group](https://www.talraviv.co/p/ai-agents-whatsapp-group) — Tal Raviv's explainer framing an agent as a group chat between a human, an LLM and tools. (not read: fetch limit)

## Packages and tools

- [Cursor](https://cursor.com/download) — AI code editor with Ask and Agent modes and a model picker across providers; used here as a learning environment for non-coding work. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's terminal coding agent, recommended for long-running delegated tasks. · area: ai-llm

## Worth learning next

- How agent harnesses implement tool calling and MCP clients (useful when building agents on a Node.js backend).
- Context rot and context engineering: why long sessions forget facts and how memory and retrieval fix it.
- Comparing models on tool-calling reliability for your own agent workflows.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-to-build-ai-product-sense
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c23c4d0a4da259)
