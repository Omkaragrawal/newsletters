---
title: "This week on How I AI: I gave Claude Code our entire codebase. Our customers noticed."
source: "Lenny's Newsletter (How I AI)"
date: 2026-04-06
topic: llm-usage
tags: [claude-code, coding-agents, mcp, knowledge-management, ai-workflows]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-i-gave-claude"
gmail_thread: "19d6355d07a91557"
---

## Summary

Episode notes for How I AI with Al Chen, a field engineer at Galileo who answers deep technical questions from enterprise customers. He loads all 15 of Galileo's repositories into one workspace and queries them with Claude Code, combined with Confluence (through MCP) and Slack, so he can give accurate, current answers without waiting on stale docs or interrupting engineers. The episode covers why code beats docs as a source of truth, turning support threads into knowledge-base articles, and where the human still adds value.

## Key takeaways

- Treat the code as the documentation: a daily script (16 lines, itself written by Claude Code) pulls the latest main branch of all 15 repos each morning, so answers come from current code rather than outdated docs.
- Keep a "customer quirks" page (each customer's secrets handling, namespaces, encryption, air-gapped setup) and have custom Claude Code commands read it first, so deployment answers are tailored per customer instead of generic.
- Layer sources: custom commands check Confluence docs via MCP first, then fall back to the repos, mixing official docs, tribal knowledge and real implementation.
- Convert detailed Slack support threads into abstracted help articles with one click (Pylon); these end up deeper and fresher than official docs because they skip PR review overhead.
- Engineering interruptions drop to near zero; engineers are pinged only to validate answers or when the knowledge lives only in meetings or hallway talk.
- The human step stays: proofread, strip AI tells like "in summary", trim to what the customer needs, and validate complex answers you don't fully understand.

## Links

- [How Al Chen uses Claude Code and 15 repos to answer any customer question](https://www.chatprd.ai/how-i-ai/claude-code-and-repos-to-answer-any-customer-question) — Written walkthrough of the episode's setup: all repos in one editor, a daily pull script and custom commands that answer customer questions from code. (not read: fetch limit)
- [Automatically create a knowledge base from Slack support threads](https://www.chatprd.ai/how-i-ai/workflows/automatically-create-a-knowledge-base-from-slack-support-threads) — Step-by-step workflow for turning resolved support conversations into reusable help articles. (not read: fetch limit)
- [How to use AI to answer customer questions from your entire codebase](https://www.chatprd.ai/how-i-ai/workflows/how-to-use-ai-to-answer-customer-questions-from-your-entire-codebase) — Workflow for querying many repositories plus a customer-quirks page to produce tailored technical answers. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's agentic coding CLI, used here to query 15 repos and run custom commands. · area: ai-llm
- [Confluence](https://www.atlassian.com/software/confluence) — Team wiki, reached from Claude Code through an MCP server for deployment docs. · area: utilities
- [Pylon](https://www.usepylon.com/) — B2B support platform used to turn Slack threads into help-centre articles. · area: utilities
- [Galileo](https://galileo.ai/) — The guest's company, an AI evaluation and observability platform. · area: ai-llm

## Worth learning next

- Writing custom Claude Code slash commands that read a fixed context file before searching a multi-repo workspace.
- Connecting an internal wiki to a coding agent through MCP, and keeping a script that syncs every repo's main branch daily.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-i-gave-claude
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d6355d07a91557)
