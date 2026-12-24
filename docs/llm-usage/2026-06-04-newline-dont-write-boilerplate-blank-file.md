---
title: "I don't write boilerplate from a blank file"
source: "newline (fullstack.io)"
date: 2026-06-04
topic: llm-usage
tags: [few-shot, prompting, ai-assisted-coding, code-generation]
link: ""
gmail_thread: "19e8f18dc6bfdeab"
---

## Summary

A short newline email arguing that few-shot prompting is the most under-used move for AI-assisted coding. Instead of asking a model to write "clean" code or listing principles, paste two or three of your own route handlers (with their tests) and ask for a new one in the same shape. Because the model continues the pattern it was just shown, the output matches your validation, error format, naming and test style. The email ends by promoting a paid in-person workshop.

## Key takeaways

- Paste 2-3 real files plus their tests and ask for "a fourth in the same shape"; you get code in your repo's conventions, not the model's average style.
- Abstract instructions ("follow clean code") give the model nothing to continue except the generic average of its training data; concrete examples do.
- Add explicit negatives ("do NOT introduce a new library", "do NOT invent a different error format", "copy the closest pattern if the examples don't cover a case"); they stop the model drifting back to common defaults.
- Reuse the same trusted files as an answer key: ask whether a new draft matches or drifted, and turn each correction into a new example or a new negative.
- Limit: few-shot copies surface style, not system fit (performance limits, production-only edge cases, deliberate oddities), so review is still needed.

## Worth learning next

- Building a small prompt library of "golden" handler, test and migration examples for a Node.js service.
- Combining few-shot examples with CLAUDE.md or AGENTS.md conventions for coding agents.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e8f18dc6bfdeab)
