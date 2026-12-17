---
title: "The Ultimate Guide to Cutting Your AI Bill"
source: "Product Growth (Aakash Gupta)"
date: 2026-12-12
topic: llm-usage
tags: [claude-code, ai-cost, prompt-caching, mcp, context-engineering]
link: "https://www.news.aakashg.com/p/how-to-cut-your-ai-bill"
gmail_thread: "1a26988b5d38113d"
---

## Summary

A tested guide to lowering coding-agent spend without losing quality, prompted by Spotify's open-sourced trick for cutting Claude Code token use. The author priced 30 days of his own Claude Code use at about $5,929 at API rates on a $200 seat, found that cache reads and writes were 87% of it, and tested six levers on eight tasks using an improve-quality-first, then-cut-cost method.

## Key takeaways

- The token mix decides the bill more than the token count: input, cache write, cache read and output are priced very differently, and in the author's month caching was 87% of the cost and output 13%. Baseline by model and token type before changing anything.
- Biggest levers are choosing the model and effort level deliberately (max effort cost about 18x medium for +0.41 quality points) and avoiding cold sessions: after an hour the cache expires and re-reading context costs roughly 40x more, so compact before a break.
- Unused MCP servers cost about 20K tokens per session, re-read on every call; turning them off cut job costs 38-50% with quality holding.
- Move content from the root CLAUDE.md into folder-level files: over 34% fewer loaded tokens and 8-26% lower cost.
- Delegating file reading to a cheap subagent (Spotify's Shunt) saved 53-76% on read-heavy coding tasks but added 35% in one repo; it matters far less than model choice.
- Method: climb on quality with evals first, then descend on cost while holding that quality level.

## Links

- [Portal by Spotify cut my Claude Code token usage by 90%](https://engineering.atspotify.com/2026/09/portal-by-spotify-cut-my-claude-code-token-usage-by-90) — Spotify engineering post on delegating file reads to a cheaper model. (not read: from issue text)
- [Shunt plugin (spotify/portal-ai-plugins)](https://github.com/spotify/portal-ai-plugins/tree/main/plugins/shunt) — The open-sourced Claude Code plugin behind the trick. (not read: from issue text)
- [Spotify's 90% trick](https://www.aibyaakash.com/p/spotifys-90-trick) — The author's earlier test of the Spotify approach. (not read: from issue text)
- [Loops for PMs](https://www.news.aakashg.com/p/loops-pms) — Earlier guide on agent loops worth spending tokens on. (not read: from issue text)
- [Graphs](https://www.news.aakashg.com/p/graphs) — Earlier guide on graph-style agent workflows. (not read: from issue text)
- [Claude automations for PMs](https://www.news.aakashg.com/p/claude-automation-pms) — Earlier guide on automations. (not read: from issue text)
- [AI evals](https://www.news.aakashg.com/p/ai-evals) — The eval guide used for the quality baseline. (not read: from issue text)
- [LLM judges for AI PMs](https://www.news.aakashg.com/p/ai-pm-llm-judge) — How the calibrated judge used for scoring was built. (not read: from issue text)
- [Claude Code prompt caching docs](https://code.claude.com/docs/en/prompt-caching) — How caching and cache expiry work in Claude Code, behind the cold-session lever. (not read: from issue text)
- [Anthropic subscriptions offer 5x (SemiAnalysis)](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x) — Study comparing flat-rate seats with API pricing, behind the seat-subsidy lever. (not read: from issue text)
- [How to price AI products](https://www.news.aakashg.com/p/how-to-price-ai-products) — Related guide on AI pricing. (not read: from issue text)
- [Context engineering guide](https://www.news.aakashg.com/p/context-engineering) — Related guide on what to load into context. (not read: from issue text)
- [Harness engineering guide](https://www.news.aakashg.com/p/harness-engineering) — Related guide on structuring the agent harness. (not read: from issue text)

## Packages and tools

- [Claude Code](https://code.claude.com/docs) — Coding agent whose costs were measured; caching, CLAUDE.md layout and MCP servers are the main levers · area: ai-llm
- [Shunt](https://github.com/spotify/portal-ai-plugins/tree/main/plugins/shunt) — Spotify's Claude Code plugin that hands file reading to a cheaper subagent · area: ai-llm

## Worth learning next

- Prompt caching mechanics (cache TTL, cache write vs read pricing) and how to structure prompts so the stable prefix is cached.
- Audit your own MCP servers and CLAUDE.md for per-session token load before reaching for cleverer tricks.

## Source

- Issue on the web: https://www.news.aakashg.com/p/how-to-cut-your-ai-bill
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26988b5d38113d)
