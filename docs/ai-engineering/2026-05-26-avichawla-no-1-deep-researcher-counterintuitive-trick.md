---
title: "The No. 1 Deep Researcher Beats Claude and ChatGPT Using a Counterintuitive Trick"
source: "Daily Dose of Data Science"
date: 2026-05-26
topic: ai-engineering
tags: [deep-research, multi-agent, ai-agents, agent-architecture]
link: "https://blog.dailydoseofds.com/p/the-no-1-deep-researcher-beats-claude"
gmail_thread: "19e60c36f5b35450"
---

## Summary

Avi Chawla looks at the open-source deep-research agent in Onyx, ranked first on DeepResearch Bench. Its key choice is that the orchestrator agent has no search or browsing tools at all, which forces it to plan and delegate instead of answering from the first few results. The system is kept to two agent levels and runs a three-phase pipeline: decompose, research in parallel isolated agents, then a deterministic merge of citations. It is contrasted with OpenAI's single long tool-calling chain and with the orchestrator-researcher designs of Anthropic and Google, whose orchestrators keep search access.

## Key takeaways

- Remove search from the orchestrator: an orchestrator that can search will start answering itself and skip proper decomposition; without tools it must write self-contained briefs for each research agent.
- Keep the agent hierarchy two levels deep, because each hand-off through another agent distorts information via summarisation and reinterpretation.
- Pipeline shape: phase 1 splits the query into up to 6 research directions (no tools, so no premature answers); phase 2 runs 3 isolated research agents, each with up to 8 search-read-think cycles, producing cited intermediate reports; phase 3 is deterministic code that renumbers and deduplicates citations into one map.
- A single model doing many sequential tool calls tends to waste cycles on low-value searches and lose the high-level strategy.
- Research agents can also search internal sources (Confluence, Slack and 100+ connectors) while enforcing document-level permissions.

## Links

- [Onyx on GitHub](https://github.com/onyx-dot-app/onyx) — Open-source AI platform whose deep-research implementation is described here, including connectors to enterprise tools. (not read: fetch limit)

## Packages and tools

- [Onyx](https://github.com/onyx-dot-app/onyx) — Open-source enterprise search and chat platform with a deep-research agent ranked No. 1 on DeepResearch Bench. · area: ai-llm
- [Strands Agents](https://strandsagents.com/) — AWS's open-source agent harness SDK with hooks, guardrails and observability (sponsor). · area: ai-llm

## Worth learning next

- Build a small orchestrator-worker research agent where the planner has no tools and workers return cited JSON, then merge citations in plain code.
- Measure how answer quality changes when you add or remove tools from the coordinating agent.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-no-1-deep-researcher-beats-claude
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e60c36f5b35450)
