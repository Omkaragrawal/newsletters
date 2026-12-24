---
title: "EP201: The Evolution of AI in Software Development"
source: "ByteByteGo"
date: 2026-02-07
topic: llm-usage
tags: [coding-agents, ai-assisted-coding, git, browser-automation, prompt-injection]
link: "https://blog.bytebytego.com/p/ep201-the-evolution-of-ai-in-software"
gmail_thread: "19c38f416866361e"
---

## Summary

This weekly refresher has three short explainers plus a video and a course promo. It describes three waves of AI in coding: chat assistants you paste code into, in-editor autocomplete models, and coding agents that work end to end across a repository. It then shows the difference between `git fetch` and `git pull` with a commit diagram, and outlines how agentic browsers such as OpenAI's Atlas and Perplexity Comet are built in four layers: perception, reasoning, security and execution.

## Key takeaways

- The three waves differ in scope: chat assistants need you to copy code and apply fixes by hand, autocomplete (Copilot, Cursor Tab) only predicts the next tokens, and agents (Claude Code, Codex) search the repo, edit many files and loop until tests pass.
- `git fetch` only downloads remote commits and moves `origin/main`; `git pull` is fetch plus merge, so it also changes your local branch. Fetch first when you want to inspect changes before applying them.
- Agentic browsers read the page from the accessibility tree first and fall back to a screenshot sent to a vision model only when the tree is incomplete or ambiguous, which keeps most steps cheap and structured.
- Splitting the reasoning layer into separate read-only, navigation and data-entry agents improves reliability and lets you attach different safety rules to each role.
- Prompt-injection defence in agentic browsers is deterministic: domain allowlists, restricted actions and confirmation steps, enforced outside the model.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, given as an example of the agent wave · area: ai-llm
- [Codex CLI](https://github.com/openai/codex) — OpenAI's coding agent, given as an example of the agent wave · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — In-editor completion assistant from the autocomplete wave · area: ai-llm
- [Cursor](https://cursor.com/) — AI editor whose Tab completion is cited as the autocomplete wave · area: ai-llm
- [ChatGPT Atlas](https://chatgpt.com/atlas) — OpenAI's agentic browser used as the architecture example · area: ai-llm
- [Perplexity Comet](https://www.perplexity.ai/comet) — Perplexity's agentic browser used as the architecture example · area: ai-llm
- [Git](https://git-scm.com/) — Version control; the `fetch` vs `pull` explainer · area: cli-terminal

## Worth learning next

- Design an agent tool layer with role-split permissions (read-only vs write) and a confirmation step for risky actions, for any agent you add to a backend.
- Make `git fetch` plus a reviewed merge or rebase your default on shared branches.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep201-the-evolution-of-ai-in-software
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c38f416866361e)
