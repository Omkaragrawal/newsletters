---
title: "Turn Claude Code into Your AI Analyst in 50 Min | Sumeet Marwaha"
source: "Peter Yang (Behind the Craft)"
date: 2026-01-18
topic: llm-usage
tags: [claude-code, data-analysis, context-window, mcp, agent-skills]
link: "https://creatoreconomy.so/p/build-an-ai-data-analyst-with-claude-code-sumeet"
gmail_thread: "19bd1a9a7e72a210"
---

## Summary

Interview with Sumeet Marwaha, Head of Data at Brex, on using Claude Code as a data analyst that answers questions and finds insights without anyone writing SQL. He maps analysis into four stages (Monitor, Explore, Craft, Impact), demos building a startup-funding MCP server in three queries, explains why data agents get confused, connects Claude to Slack and Drive for context, and shares Brex data on which AI coding tools are winning. Only the first two of ten takeaways are free; the rest is behind the paywall or in the video.

## Key takeaways

- The top failure mode for a data agent is blowing up the context window: one query returning 10,000+ rows can fill it in a single step, so cap result sizes (for example a skill enforcing "limit 50 on joins") and tell the agent to manage its tokens.
- Add 2-3 minute query timeouts that make the agent rewrite slow queries instead of waiting.
- Use the agent at every stage: Monitor (run queries on a schedule and flag changes), Explore (pull context from Slack, Linear and code when a metric moves), Craft (run follow-up investigations to build the story), Impact (size changes from past experiments and code).
- Business context from chat and docs (via connectors) matters as much as database access for correct answers.

## Links

- [Episode on YouTube](https://youtu.be/L3vmxY7mkNQ) — The full 50-minute interview with the demos (startup-funding MCP, Series B prediction, Brex AI tool stats). (not read: failed)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent used here as a data analyst with skills and MCP connectors. · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io) — Protocol used to build the startup-funding data server in the demo. · area: ai-llm

## Worth learning next

- Writing a Claude Code skill that enforces row limits and timeouts for SQL against Postgres.
- Building a small read-only MCP server over an analytics database.

## Source

- Issue on the web: https://creatoreconomy.so/p/build-an-ai-data-analyst-with-claude-code-sumeet
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bd1a9a7e72a210)
