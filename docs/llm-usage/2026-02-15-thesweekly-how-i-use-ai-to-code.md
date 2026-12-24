---
title: "How I Use AI to Code"
source: "The Software Engineer Weekly"
date: 2026-02-15
topic: llm-usage
tags: [ai-coding, claude-code, testing, code-review, developer-workflow]
link: "https://www.thesweekly.com/p/how-i-use-ai-to-code"
gmail_thread: "19c61b8a7d9357a9"
---

## Summary

Kevin Naughton Jr. describes moving from cautious GitHub Copilot use to handing whole features to Claude Code. He frames English prompts as the next abstraction layer after assembly, C and high-level languages, and says the engineer's job has shifted from doing the work to reviewing it. Tests are the guardrail that makes this safe, and deep knowledge of the system remains the engineer's real value.

## Key takeaways

- Treat AI coding as "grading homework instead of doing it": you supply context and act as the senior reviewer, because checking a solution is far cheaper than producing it.
- Require the agent to write tests for every change it makes; the existing suite catches regressions and the new tests prove the new logic, which is what lets you stop watching every line.
- Let the agent take a full first pass on a task, then review and adjust the diff afterwards, rather than supervising each edit live in the editor.
- You are still the last line of defence: without a solid grasp of how the system works, you are only as good as the model you prompt.
- The value is moving from syntax and API recall to designing systems and orchestrating tools.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent that the author now uses for entire features. · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — AI pair programmer the author started with. · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor he first used to watch changes line by line. · area: ai-llm

## Worth learning next

- A test-first loop for agents on a Node.js service: have the agent write failing tests, then code, and gate merges on CI.
- Reviewing agent diffs effectively: what to check in a large generated change (interfaces, error paths, data access).

## Source

- Issue on the web: https://www.thesweekly.com/p/how-i-use-ai-to-code
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c61b8a7d9357a9)
