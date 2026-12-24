---
title: "Agents Need a New Kind of Web Search"
source: "Daily Dose of Data Science"
date: 2026-07-17
topic: ai-engineering
tags: [agents, web-search, retrieval, token-cost, agent-memory, rag]
link: "https://blog.dailydoseofds.com/p/agents-need-a-new-kind-of-web-search"
gmail_thread: "19f6ca2f799b8df1"
---

## Summary

Argues that an agent's cost is driven less by the model than by what each search call returns. Typical search APIs return links and short snippets, so the agent must fetch, strip and read whole pages itself, and in a multi-hop loop every hop re-bills the growing context. The issue measures one question three ways (from memory, a web-search loop, and an "owned index" that returns pre-cleaned full documents), compares SERP, neural-search and owned-index responses, and recommends chaining open web search for discovery with a full-document index for depth. A second section traces the path from RAG to agentic RAG to read-write agent memory. The piece is written with a search vendor (Seltz).

## Key takeaways

- The "retrieval tax": tokens spent fetching and cleaning pages before reasoning. On one known-answer question: about 600 tokens from memory, about 6,900 via an owned index, about 3,750 for one web-search hop and about 28,700 for three hops (over 4x the index).
- Each loop hop re-sends everything already read, so cost grows with hops; returning finished documents instead of pointers stops paying for the same pages twice.
- Some answers only exist across records (for example "accounts that hired a data/AI leader last quarter" needs full role histories joined with dated news); snippets can't be joined.
- Use the right retrieval shape per step: open web search for discovery and freshness, a structured full-document index once you know what you need.
- RAG is read-only and one-shot, agentic RAG is read-only via tool calls, agent memory is read-write via tool calls and brings new problems: memory corruption, forgetting policy, and procedural/episodic/semantic memory types.

## Links

- [Seltz](https://seltz.ai/) — Web index that crawls ahead of time and returns structured full documents through people, news (date-windowed) and wiki scopes; the issue notes the people scope is strongest below the most senior executives. (not read: fetch limit)
- [Graphiti](https://github.com/getzep/graphiti) — Open-source framework for building real-time knowledge graphs, offered as a base for agent memory. (not read: fetch limit)

## Packages and tools

- [Seltz](https://seltz.ai/) — Search API returning pre-processed full documents for agents (people, news, wiki scopes). · area: ai-llm
- [Graphiti](https://github.com/getzep/graphiti) — Open-source temporal knowledge-graph framework for agent memory. · area: ai-llm

## Worth learning next

- Instrument token usage per tool call in an agent loop to see how much is retrieval versus reasoning.
- Agent memory design: what to write, when to forget, and how to stop bad memories from compounding.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/agents-need-a-new-kind-of-web-search
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f6ca2f799b8df1)
