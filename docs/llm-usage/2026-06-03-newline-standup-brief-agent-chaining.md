---
title: "I walk into standup already knowing my status"
source: "newline"
date: 2026-06-03
topic: llm-usage
tags: [mcp, agent-workflows, prompting, automation]
link: ""
gmail_thread: "19e89a4a62a17985"
---

## Summary

A short newline mail that walks through a scheduled "standup brief" agent. Three official MCP connectors (GitHub, Linear, Slack) do the fetching, and one prompt decides what to ask each tool for and how to compress the result into four bullets posted to Slack before standup. The point the mail stresses is the pattern, chaining a few tools behind one prompt on a schedule, which carries over to other morning briefs. It ends with a pitch for a paid in-person event.

## Key takeaways

- The connectors are commodity plumbing (about 5 minutes each to install); the value is in the prompt that picks the queries and the output shape.
- A useful standup brief answers four fixed questions: reviews waiting on you, your PRs blocked or failing CI, in-progress work due today, and the one item most likely to block a teammate.
- Constrain the output (four bullets, under 150 words, fixed title with the date) so the brief is readable in seconds.
- The same shape works for "what broke overnight", "what shipped" or "what is due today"; only the tools change.
- The limit: the agent can't judge that a deferred review is what is holding up a release; that context lives with the team, not in the APIs.

## Packages and tools

- [GitHub MCP Server](https://github.com/github/github-mcp-server) — Official MCP server for reading PRs, reviews and CI status from GitHub · area: ai-llm
- [Linear MCP](https://linear.app/docs/mcp) — Official MCP server for reading assigned Linear issues · area: ai-llm
- [Slack MCP](https://docs.slack.dev/ai/mcp-server/) — Official MCP server used here to post the brief to a DM · area: ai-llm

## Worth learning next

- Running a scheduled agent (cron or a CI schedule) that calls MCP tools and posts to Slack.
- Writing tool-routing prompts with a fixed output contract.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e89a4a62a17985)
