---
title: "How to Use NotebookLM with Claude Code"
source: "AI Supremacy"
date: 2026-01-27
topic: llm-usage
tags: [claude-code, context-engineering, documentation, ai-coding, notebooklm]
link: "https://www.ai-supremacy.com/p/how-to-use-notebooklm-with-claude-code-2026"
gmail_thread: "19bff0467a010679"
---

## Summary

A guest guide by the author of a Claude Code newsletter on pairing Google's NotebookLM (a source-grounded RAG assistant that only answers from documents you upload, with citations) with Claude Code. NotebookLM is the "learning layer" and Claude Code the "execution layer": you build understanding of requirements, code and docs in NotebookLM, then give Claude Code precise instructions. It walks through a first notebook, then five workflows (project planning, debugging when Claude is stuck, reviewing generated code, a codebase "dashboard" notebook, and documentation generation), what NotebookLM shipped in 2025, and 15 tips.

## Key takeaways

- Keep learning and implementing in separate tools: explanations and exploration in NotebookLM, implementation in Claude Code, so the coding session's context window isn't filled with "explain this" turns and its usage limits go further.
- When an agent is stuck on a bug, upload the failing file, logs and related modules to a notebook and ask narrow root-cause questions ("what assumptions does this error handling make?"), then return to the agent with a specific fix instruction.
- Verify generated code by having NotebookLM review it under a set goal ("senior reviewer focused on security and performance"), explain its trade-offs, and quiz you; if you fail the quiz you don't understand the code well enough to maintain it.
- Free notebooks hold about 30 sources and paid ones 300, so split a codebase into focused notebooks (frontend, backend, infra, or per module) and keep each under the limit.
- Ask specific questions to get specific citations, and always click through citations; audio and video overviews are explanations, not primary sources.
- Generate docs from the actual code in NotebookLM, then have Claude Code place them as README files and comments, and regenerate when the code changes.

## Links

- [NotebookLM](https://notebooklm.google.com) — Google's source-grounded notebook: upload PDFs, Docs, sites or videos and get cited answers, audio/video overviews, mind maps, flashcards and quizzes. (not read: fetch limit)
- [Claude Code Subagents: The Orchestrator's Dilemma](https://responseawareness.substack.com/p/claude-code-subagents-the-orchestrators) — The author's earlier piece on keeping an orchestrating agent's architectural plan from being buried under implementation detail when it delegates to subagents. (not read: fetch limit)
- [The Science of AI Internal State Awareness: Two Papers That Validate Response-Awareness Methodology](https://responseawareness.substack.com/p/the-science-of-ai-internal-state) — Links two research papers on models' awareness of their own internal states to the author's prompting method. (not read: fetch limit)
- [Claude Code: Response Awareness Methodology](https://responseawareness.substack.com/archive) — Archive of the author's newsletter on orchestration patterns and extensibility in Claude Code. (not read: fetch limit)

## Packages and tools

- [NotebookLM](https://notebooklm.google.com) — Google's document-grounded AI notebook with citations and generated study formats. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's agentic coding CLI. · area: ai-llm

## Worth learning next

- Context engineering for coding agents: what to keep in the main session vs subagents vs external notes.
- Building a small source-grounded RAG over your own repo docs (chunking, embeddings, citations) to see what NotebookLM does under the hood.

## Source

- Issue on the web: https://www.ai-supremacy.com/p/how-to-use-notebooklm-with-claude-code-2026
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bff0467a010679)
