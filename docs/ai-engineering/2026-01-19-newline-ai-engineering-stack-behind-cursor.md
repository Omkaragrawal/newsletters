---
title: "The AI Engineering Stack Behind Cursor — and Why it's Changing Who Gets Hired"
source: "newline"
date: 2026-01-19
topic: ai-engineering
tags: [context-engineering, code-search, rag, ai-evals, ai-engineering, career]
link: ""
gmail_thread: "19bd6c5c86c210db"
---

## Summary

A short newline email (mostly a pitch for a live session on landing AI engineering roles) that uses Cursor to describe what "AI engineering" means in 2026. Its point is that Cursor works not because it writes code but because it is a system: it assembles context from the repository, retrieves code by structure, applies patches and then verifies them. The email argues that this system-building skill, not prompting or calling a chat API, is the new hiring bar, and that experienced software engineers are well placed to learn it.

## Key takeaways

- Coding agents succeed through context assembly across related files, neighbouring functions and repository patterns; wrong context collapses the output regardless of the prompt.
- Retrieval over code should follow structure (symbols, imports, call sites, dependency paths); treating code like prose documents is why naive RAG pulls the wrong context with confidence.
- The step most demos skip is verification after generation: does it compile, did behaviour change, did it break a constraint or touch files it should not?
- The stack to learn is context, retrieval, tools, verification, evaluation and observability, built as a system that can be tested and measured.

## Worth learning next

- Structure-aware code retrieval (tree-sitter symbol indexes, call graphs) versus embedding search for a coding assistant.
- Adding automatic verification (build, tests, diff-scope checks) after an agent's patch in CI.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bd6c5c86c210db)
