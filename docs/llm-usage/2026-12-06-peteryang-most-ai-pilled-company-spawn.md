---
title: "How I Built the Most AI-Pilled Company in the World | Jacob Sansbury"
source: "Peter Yang (Behind the Craft)"
date: 2026-12-06
topic: llm-usage
tags: [coding-agents, ai-adoption, ai-spend, agent-design]
link: "https://creatoreconomy.so/p/how-i-built-the-most-ai-pilled-company-jacob-sansbury"
gmail_thread: "1a24be11641aaf62"
---

## Summary

A podcast episode with the founder of Spawn, a 10-person company that runs most of its engineering through a fleet of Claude agents living in Slack. The free part of the post and the episode outline cover letting agents ship to production without human approval, hourly agent-run tests of core user flows, measuring the return on token spend, and running with no wikis, docs or dashboards. The detailed write-up of the five main agents is behind the paywall, so this note covers only the free preview and chapter list.

## Key takeaways

- Each agent is a long-running Claude instance with its own name and memory that can spawn hundreds of helper agents, so the unit of work is a persistent, named agent in a chat channel rather than a one-off coding session.
- Scale quoted: about $3.1M on tokens in one month (roughly 30x payroll, about $32M a year) and 70,000+ PRs in a month for a 10-person team.
- Shipping straight to production without human review only works when automated checks carry the weight: agents exercise the core user flows every hour as a safety net.
- Token spend is treated as an investment with a measured ROI, not a cost to minimise.
- With agents holding the context, the team skips wikis, docs and dashboards and asks agents instead; human taste is kept for product judgement.

## Links

- [How I Built the Most AI-Pilled Company in the World](https://creatoreconomy.so/p/how-i-built-the-most-ai-pilled-company-jacob-sansbury) — The free preview gives the team size and token spend and says each Slack agent is a long-running Claude instance with memory that can launch many helpers; the five-agent breakdown is for paid subscribers. (partly read: paywall)
- [Full episode on YouTube](https://youtu.be/LD0UjRTQSEk) — The 33-minute interview with two live demos: the agent fleet in Slack and building a game inside Spawn. (not read: from issue text)

## Packages and tools

- [Spawn](https://www.spawn.co/) — The guest's product and company, run largely by a fleet of Claude agents in Slack · area: ai-llm
- [Claude](https://claude.ai/) — The model behind each long-running agent in the fleet · area: ai-llm
- [Slack](https://slack.com/) — Chat workspace where the agents live and take requests · area: utilities

## Worth learning next

- Guardrails for agent-shipped changes: canary deploys, feature flags and automated rollback when an agent merges without review.
- Synthetic monitoring of core user flows (scheduled end-to-end checks) as the gate for autonomous changes.
- Agent memory and orchestration patterns for long-running agents that spawn sub-agents.

## Source

- Issue on the web: https://creatoreconomy.so/p/how-i-built-the-most-ai-pilled-company-jacob-sansbury
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24be11641aaf62)
