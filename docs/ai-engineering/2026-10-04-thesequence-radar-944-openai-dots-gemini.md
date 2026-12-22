---
title: "The Sequence Radar - Issue 944 — Last Week in AI: OpenAI Connects the Dots, Gemini Levels Up, and Agents Cash In"
source: "TheSequence"
date: 2026-10-04
topic: ai-engineering
tags: [llm-news, ai-agents, agent-harness, decision-models, research-papers]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-944-last"
gmail_thread: "1a1069e0b1b0968a"
---

## Summary

TheSequence's weekly radar frames the week as AI "getting an expense account": OpenAI's DevDay (persistent Dots agents, GPT-6.1 Sol, Ultrafast mode, ChatGPT Space), Gemini 4 Argon's million-token outputs, Meta's new enterprise platform, AMD buying World Labs and big agent funding rounds. It summarises five research papers on agent harnesses and search, lists tech releases such as NVIDIA's agent safety platform and the open Strands Decider 2B, and ten news items.

## Key takeaways

- RRSI (Google Cloud AI Research): letting an agent harness rewrite itself overfits the evolve set; regularising the search (annealed edit budgets, a leakage critic, a cost rule, pruning) gave +4.0 points on evolved suites and +3.4 on six held-out ones with about 36% fewer policy tokens.
- CorpusMap (Microsoft): an offline layer of entity pages linking every document that mentions a recurring entity lets agents follow shared paths instead of rediscovering relations per query, improving quality while using about 0.43 to 0.65x the input tokens.
- Mid-Harness (NVIDIA): sample several candidate terminal actions and verify them before execution; with a strong verifier at N=8, a 9B model's TerminalBench-Lite pass@1 rose from 50% to 68%.
- GPT-6.1 Sol claims near-Astra agentic coding at about one-fifth of Astra's token price ($2/$10 per million, $0.10 cached input).
- Strands Decider 2B is an open 2B decision model (pointer head) that picks among fixed options with confidence in tens of milliseconds locally, aimed at routing, tool selection and guardrails.
- Restate (durable execution for long-running agent and backend workflows, from the Apache Flink creators) raised a $20M Series A; durable execution keeps showing up as agent infrastructure.

## Worth learning next

- Verify-before-execute patterns for agent tool calls
- Durable execution engines (Restate, Temporal) for long-running Node.js workflows

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-issue-944-last
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1069e0b1b0968a)
