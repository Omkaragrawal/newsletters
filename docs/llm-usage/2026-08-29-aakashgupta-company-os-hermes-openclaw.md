---
title: "How to build a Company Operating System with Hermes and OpenClaw"
source: "Product Growth (Aakash Gupta)"
date: 2026-08-29
topic: llm-usage
tags: [agent-memory, openclaw, ai-pm, context-engineering, agent-guardrails]
link: "https://www.news.aakashg.com/p/company-os-hermes-openclaw"
gmail_thread: "1a04a86f053938e4"
---

## Summary

A podcast episode and write-up with the CPO of OLX Uzbekistan, who has run an always-on "Company OS" agent for five months and open-sourced its skeleton. OpenClaw is the base runtime (Slack and Telegram gateways, a scheduler, persistent identity) and Hermes adds self-improvement by turning frequently requested tasks into skills. The build has five steps: measure context coverage, scaffold the repo with Claude Code, wire three layers of memory, write a precedence-ordered list of "imperatives", and publish to GitHub so the agent can be changed from a phone. Each step comes with a copyable prompt, and the piece closes on use cases (stakeholder gatekeeper, board-member models, morning digest, recruiting pipeline) and on what stays the PM's job.

## Key takeaways

- Start with a metric: have the agent score its own retrievable knowledge of industry, business and customers, counting its five biggest unknowns per area as zeros; at about 54% coverage it acts like a junior-to-mid PM, and 70-90% is needed for strategy-level work.
- Three memory layers, built bottom up: append-only raw daily transcripts that are never summarised (summarising was found to cost 20-25% recall), embeddings with hybrid keyword-then-vector retrieval and supersession (a new memory at 0.93+ similarity replaces the old, corrections retire stale facts), and a knowledge graph on top that feeds the coverage metric.
- Keep the always-loaded MEMORY.md a short index, because every line is paid for on every message.
- Imperatives work as a precedence hierarchy (truth, then the user's interests, then doing the work, then style), every rule tied to the real failure that caused it, with named antipatterns such as "fake helpful" and "confident guessing".
- Anything that is really a permission (who it may email, whose calendar it may touch) belongs in hard code gates in the tool layer, not in a prompt.
- Ingest only meetings explicitly marked for it, never 1:1s by default: an opt-in privacy gate is part of the design.
- The knowledge graph doubles as a management tool: clusters with little overlap reveal teams that aren't talking to each other.

## Links

- [Interview transcript](https://www.aakashg.com/how-a-cpo-built-a-company-operating-system-with-openclaw-and-hermes/) — Full transcript of the conversation behind the write-up. (not read: fetch limit)
- [PM OS in Claude Code](https://www.news.aakashg.com/p/pm-os) — Earlier guide to a personal PM operating system in Claude Code. (not read: fetch limit)
- [Team OS in Claude Code](https://www.news.aakashg.com/p/team-os-cc) — Earlier guide to a shared team operating system. (not read: fetch limit)
- [Company OS](https://www.news.aakashg.com/p/company-os) — Earlier Claude Code version of a company-wide operating system. (not read: fetch limit)
- [Hermes agent guide](https://www.news.aakashg.com/p/hermes-agent-guide) — Guide to the self-improving Hermes agent that generates skills from repeated requests. (not read: fetch limit)
- [OpenClaw guide](https://www.news.aakashg.com/p/openclaw-guide) — Guide to OpenClaw, the always-on agent runtime used as the base. (not read: fetch limit)
- [Claude Code memory system](https://www.news.aakashg.com/p/claude-code-memory-system) — How to build a layered memory for an agent. (not read: fetch limit)
- [Corporate Waters](https://corpwaters.substack.com/) — The guest's own newsletter, including his OpenClaw guide. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Always-on agent runtime with Slack and Telegram gateways, a scheduler and persistent identity. · area: ai-llm
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Self-improving agent that turns frequently requested tasks into reusable skills. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Used to scaffold the skeleton repo, write USER.md and MEMORY.md, and wire memory. · area: ai-llm

## Worth learning next

- Hybrid retrieval with supersession: exact keyword lookup first, vector fallback, and a similarity threshold that retires outdated memories.
- Put agent permissions in code (allow-lists for recipients, scopes per tier) rather than in system prompts.

## Source

- Issue on the web: https://www.news.aakashg.com/p/company-os-hermes-openclaw
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a04a86f053938e4)
