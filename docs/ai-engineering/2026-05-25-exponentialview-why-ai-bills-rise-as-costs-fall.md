---
title: "Why AI bills rise as costs fall"
source: "Exponential View"
date: 2026-05-25
topic: ai-engineering
tags: [ai-agents, token-costs, inference, llm-economics]
link: "https://www.exponentialview.co/p/data-to-start-your-week-one-ai-task-many-bills"
gmail_thread: "19e5e27d56df6b9d"
---

## Summary

Exponential View's data edition on why AI spending is hard to forecast even as token prices collapse. Demand for tokens is highly elastic, and agents consume far more tokens than chatbots because of hidden work: re-reading context every turn, tool calls and retries. The email shows only the first part; the rest of the analysis is for paid subscribers.

## Key takeaways

- Tokens processed per quarter grew about 17,000x over four years while prices collapsed; demand is elastic enough that total spend rises, with much of the growth from Chinese providers such as ByteDance and Alibaba.
- Token amplification: a 10-turn coding agent that re-reads its full context each turn can use up to about 55x the tokens of a single-turn query for the same task.
- Active inference may be only 15-20% of total token use; the rest is invisible work (browsing, file loads, validation) that users and budgets rarely model.
- Agents make roughly 5 to 25 tool calls per task, and each adds context, tokens, API cost and a higher chance of a retry; budget agent workloads per task, not per prompt.

## Links

- The links in the email (last week's piece on "tokenmaxxing" for CFOs, and the sources for the inference-share and tool-call figures) are tracking redirects only. (not read: fetch limit)

## Worth learning next

- Prompt caching and context compaction to cut repeated-context token costs in agent loops.
- Per-task cost tracking for LLM features in a Node.js backend (token metering, budgets, alerts).

## Source

- Issue on the web: https://www.exponentialview.co/p/data-to-start-your-week-one-ai-task-many-bills
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e5e27d56df6b9d)
