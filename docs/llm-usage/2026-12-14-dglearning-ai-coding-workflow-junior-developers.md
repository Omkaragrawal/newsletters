---
title: "The AI Coding Workflow Every Junior Developer Should Learn"
source: "Cracking the Tech Interview"
date: 2026-12-14
topic: llm-usage
tags: [ai-assisted-coding, code-review, pagination, developer-workflow]
link: "https://dglearning.substack.com/p/the-ai-coding-workflow-every-junior"
gmail_thread: "1a27211932ada584"
---

## Summary

A seven-step loop for coding with an AI assistant without losing understanding: understand the task, plan in plain language, prompt with context one step at a time, read every line, verify by running it, commit small, and reflect. The issue walks through adding cursor pagination to a `GET /orders` endpoint, showing where the assistant quietly got it wrong, then lists red flags in generated code and the situations where the AI should be put away.

## Key takeaways

- Worth reading because it turns "use AI carefully" into a concrete loop you can apply to any backend ticket, with a realistic API example where the AI's bug is subtle rather than obvious.
- Plan before prompting: write the approach in plain language (pattern to follow, defaults, limits, edge cases) so the prompt carries context and you can judge the output against your own plan.
- Prompt one step at a time and read every generated line; in the example the assistant silently clamped an invalid `limit` to the default instead of returning 400, which only a careful read or a test catches.
- Cursor pagination details that matter: follow the existing endpoint's `next_cursor` shape, cap page size (default 20, max 100), break ties on `created_at` with `id`, and back it with an index on (customer, created_at).
- Red flags in AI output: invented APIs, changes you didn't ask for, swallowed errors, weakened or deleted tests, hard-coded values and ignored project conventions.
- Put the AI away when you are learning something new, after two failed prompts on the same problem, for security-sensitive code, and when the requirements are still ambiguous.

## Links

- [The AI Coding Workflow Every Junior Developer Should Learn](https://dglearning.substack.com/p/the-ai-coding-workflow-every-junior) — The post itself, read from the email. It has no outbound content links.

## Worth learning next

- Keyset (cursor) pagination with composite tie-breakers, and how to test its edge cases (duplicate timestamps, invalid limits, last page).

## Source

- Issue on the web: https://dglearning.substack.com/p/the-ai-coding-workflow-every-junior
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27211932ada584)
