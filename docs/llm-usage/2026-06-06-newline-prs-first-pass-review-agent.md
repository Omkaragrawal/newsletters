---
title: "My PRs get a first-pass review before I open them"
source: "newline"
date: 2026-06-06
topic: llm-usage
tags: [ai-code-review, code-review, mcp, github, agent-permissions]
link: ""
gmail_thread: "19e9df03b0934b76"
---

## Summary

A short practical note on running an agent as the first-pass reviewer on every new pull request, triggered by a webhook or a 15-minute schedule through the GitHub MCP server. The agent reads the diff and description, checks them against a written review rubric and posts one comment: a two-line summary, the risky bits and where a human should look first. The mail stresses the "read from a system, work, write back to the same system" pattern, because the written-back reviews become a searchable memory. It ends with a promo for a paid in-person event, not covered here.

## Key takeaways

- A first-pass PR reviewer posts exactly one comment (two-line summary, risk bullets, "look here first" list) and is told never to approve, merge or formally request changes.
- Put the review rubric in the prompt as concrete checks: error handling vs happy path, tests for new behaviour, leftover secrets or debug logs, anything touching /billing or /auth flagged loudly, consistency with neighbouring files.
- Writing results back into GitHub gives the agent memory: past reviews and every risky change to /auth stay searchable, so the process compounds over months.
- The hard part is not the prompt but the rubric itself: rules that catch race conditions or changes that will hurt in six months grow from your own codebase and review standards.

## Packages and tools

- [GitHub MCP Server](https://github.com/github/github-mcp-server) — Lets the agent read a PR's diff and post a review comment · area: ai-llm

## Worth learning next

- Writing a team review rubric that an agent can apply (and keeping it versioned in the repo)
- Triggering agent jobs from GitHub webhooks vs scheduled polling, and scoping their permissions

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e9df03b0934b76)
