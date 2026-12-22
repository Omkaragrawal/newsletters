---
title: "Coding Challenge #151 - Open Source Maintainer Agent"
source: "Coding Challenges"
date: 2026-12-19
topic: ai-engineering
tags: [coding-challenge, ai-agents, a2a, mcp, tool-calling, open-source]
link: "https://codingchallenges.substack.com/p/coding-challenge-151-open-source"
gmail_thread: "1a28d8b3d9e827d2"
---

## Summary

AI has made pull requests cheap to write but no cheaper to review, and maintainers are drowning (Ghostty reports a tenfold rise in low-quality contributions; curl ended its bug bounty, tldraw auto-closes external PRs). This challenge proposes a per-repository maintainer agent that contributors' agents consult before opening an issue or PR. It is built in six steps: a CLI that answers from the README, tools for code, docs and issues, an A2A server, an Agent Card for discovery, use from a coding agent, and A2A tasks for multi-turn investigations.

## Key takeaways

- Give the LLM retrieval tools (list files, read file, search code, search issues, read an issue with comments) instead of stuffing the whole repo into context, and truncate or summarise large tool results.
- The agent must say "I don't know" when its sources don't answer, and cite the files, docs or issue numbers it used; check the citations exist.
- Issue text, comments and files are written by strangers: treat them as data, not instructions, and test what happens when an issue says "ignore your previous instructions".
- Protocol choice: plain REST or an existing GitHub MCP server for the agent's own tools (decide by who controls the tool, how many tools you'll connect and how much plumbing you want to own), A2A for letting other people's agents talk to yours.
- A2A building blocks: an Agent Card at `/.well-known/agent-card.json` describing skills and endpoint; synchronous messages for quick answers; tasks moving through submitted, working, input-required, completed and failed for longer investigations, where the client replies on the same task.
- Log every tool call: watching what the agent chooses to look at is the fastest way to improve it. Before exposing it publicly, add auth, rate limiting and persistent task storage.

## Links

- [Coding Challenge #151 - Open Source Maintainer Agent](https://codingchallenges.substack.com/p/coding-challenge-151-open-source) — The challenge itself with all six steps and test commands. (not read: from issue text)
- The Agent Communication Matrix: When MCP, A2A, and Plain REST Each Win (Oracle Developers blog) — The sponsor's article giving a framework for when to use each of the three approaches; the email links it only through a tracked redirect. (not read: from issue text)
- [Agent2Agent (A2A) protocol](https://a2a-protocol.org/) — The open protocol specification; the challenge says to focus on Agent Cards, messages and tasks. (not read: from issue text)
- A2A CLI — A command-line A2A client suggested for coding agents that lack native A2A support; linked only through a tracked redirect. (not read: from issue text)
- Coding Challenges Shared Solutions — The GitHub repo where readers list their solutions; linked only through a tracked redirect. (not read: from issue text)

## Packages and tools

- [Ollama](https://ollama.com/) — Runs LLMs locally; any model used needs tool-calling support. · area: ai-llm
- [GitHub MCP Server](https://github.com/github/github-mcp-server) — Official MCP server exposing GitHub repos, code and issues as tools; one option for Step 2. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent to connect to the maintainer agent in Step 5. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI coding agent, the other example contributor agent. · area: ai-llm
- [curl](https://curl.se/) — Used to send A2A requests and fetch the Agent Card. · area: cli-terminal
- [jq](https://jqlang.org/) — Used to inspect JSON responses during testing. · area: cli-terminal

## Worth learning next

- Build the challenge in Node.js: a CLI plus an HTTP server with tool calling against the GitHub REST API, then an A2A endpoint and Agent Card.
- Prompt-injection defences for agents that read untrusted content (issue trackers, emails, web pages).
- Long-running task state machines (submitted, working, input-required, completed) and where to persist them.

## Source

- Issue on the web: https://codingchallenges.substack.com/p/coding-challenge-151-open-source
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28d8b3d9e827d2)
