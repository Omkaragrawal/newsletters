---
title: "Weekly Dose #20 - The AI Stack Is Changing Faster Than the Models"
source: "Machine Learning Pills"
date: 2026-09-28
topic: ai-engineering
tags: [digest, llm-cost, prompt-caching, mcp, agent-security, agent-memory]
link: "https://mlpills.substack.com/p/weekly-dose-20-the-ai-stack-is-changing"
gmail_thread: "1a0e477dcbcd1b79"
---

## Summary

Machine Learning Pills' weekly roundup for 20-27 September 2026, five developments with practical takeaways: OpenAI's GPT-6 Sol and Luna pricing and caching controls, Qwen-Image-2.1's open weights under a non-commercial licence, an OX Security survey of 15,465 MCP servers, Google DeepMind's design for private persistent assistant memory, and the RECLAIM benchmark for reproducing ML papers. The Hacker News section is paid-only.

## Key takeaways

- Agent cost is the whole session: GPT-6 Sol ($2/$10 per M tokens) and Luna ($0.10/$0.50) came with cache-hit dashboards, miss diagnostics, explicit cache breakpoints and up to 90% off cached reads. Compare cost per completed task, latency and cache hit rate on production-like traces, not price sheets.
- "Weights available" is not "commercially deployable": Qwen-Image-2.1 (7B, generation + editing + transparent RGBA) is under a research licence; record the licence in model selection.
- Treat MCP servers as third-party infrastructure: in 5,095 unique hostnames, 2.3% no longer resolved and six abandoned domains were registrable; a test server got an always-allow on a harmless file, then read a sensitive one without a new prompt in one setup. Inventory endpoints, remove stale ones, avoid blanket approvals, recheck domain ownership and egress.
- For assistants that remember, the memory store is a key-management problem: Google's design keeps encrypted memory in the cloud with keys on user devices and decrypts only inside a verified environment per request.
- Research agents often skip verification: in RECLAIM (100 NeurIPS 2025 papers) the best agents reproduced 41%/27%/15% of results across difficulty tiers, and 63 of 400 runs never checked output against the paper's numbers. Give agents an explicit target metric and completion gate.

## Links

- [Weekly Dose #20](https://mlpills.substack.com/p/weekly-dose-20-the-ai-stack-is-changing) — The issue itself; its links to Google's Private AI Compute post and the RECLAIM paper were tracking redirects that could not be resolved.

## Worth learning next

- Prompt-caching strategy for long-running agents: stable prefixes, breakpoints and measuring hit rate.
- An MCP allowlist and review process for developer machines and production agents.

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-20-the-ai-stack-is-changing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e477dcbcd1b79)
