---
title: "The Sequence Radar - Issue 940: Last Week in AI: Opus 5.5 Gets Leaner, Meta Goes Wearable, Washington Talks to Beijing, and Claude Explores DNA"
source: "TheSequence"
date: 2026-09-27
topic: ai-engineering
tags: [ai-news, digest, agent-memory, benchmarks, sandboxing]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-940-last"
gmail_thread: "1a0e28f75b3088ea"
---

## Summary

TheSequence's weekly radar. The editorial ties together Claude Opus 5.5 (Anthropic reports about 40% lower cost than Opus 5 and 30%+ faster output), Meta bringing its Muse agent to AI glasses, proposed US-China AI incident notification, and Claude agents finding a CRISPR-like phage enzyme system. The research section covers DeepSeek's sandbox platform for agentic RL, just-in-time agent memory, SWE-bench memorisation, a benchmark for agent "taste", generated RL environments and experimental understanding; the news section is mostly funding and revenue items.

## Key takeaways

- Cheaper agent runs widen what is worth delegating: Opus 5.5 is priced at $4/$20 per million input/output tokens, available as `claude-opus-5-5` on the Claude API, Bedrock, Google Cloud and Microsoft Foundry.
- SWE-bench scores are inflated by memorisation: rewriting problems, remapping namespaces and reordering layouts while keeping behaviour cut Pass@1 by 6-14 points, and human checks found leakage evidence in over 65% of Verified instances.
- Just-in-time memory (store raw episodes, have a trained curator build a task-specific payload at read time) beat write-time skill/summary memory by up to 16 points while cutting input tokens about 50%.
- DeepSeek's DSec sandbox runs about 3M sandboxes a day at 380K+ concurrency; on-demand image loading finished an 8,192-container burst 1.71x faster than eager pulls with 57% fewer disk writes.
- Agents lack "taste" at decision forks: the best frontier model picked the better branch only 59.7% of the time, more reasoning did not help, and distilled advice doubled a fixed executor's SWE-bench Pro success.
- News: Devin passed $1B ARR, Lovable about $600M ARR, Snorkel AI raised $350M; Oracle sent a force-majeure notice on its New Mexico Stargate campus.

## Links

- The research papers (DSec, JIT Mem, SchrodingerRepo, Taste-Bench, VHD-Play, WhatWorkedBench), the Opus 5.5 and Meta Connect announcements and the news items are linked through tracking redirects that could not be resolved, so they are omitted.

## Worth learning next

- Evaluating coding agents on your own repo rather than trusting public benchmark scores.
- Read-time memory curation vs write-time skill files for agent memory design.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-issue-940-last
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e28f75b3088ea)
