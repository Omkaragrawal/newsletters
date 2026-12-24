---
title: "Build Agents That Don't Fail in Production"
source: "Daily Dose of Data Science"
date: 2026-04-10
topic: ai-engineering
tags: [customer-facing-agents, agent-guardrails, parlant, agent-reliability, web-scraping]
link: "https://blog.dailydoseofds.com/p/build-agents-that-dont-fail-in-production"
gmail_thread: "19d7442aa3cf9c58"
---

## Summary

Walks through building a compliant loan-approval chat agent with Parlant, an open-source framework for customer-facing agents that follow instructions strictly. It defines the agent and domain terms, a multi-step "journey" for the conversation, and condition-action guidelines, then shows the agent refusing every attempt to talk it into approving a loan. The sponsor slot covers Bright Data's open-source skills plugin that gives coding agents live web data.

## Key takeaways

- The two failure modes of customer-facing agents are escalating to a human too quickly and confidently misleading the user; severity matters as much as frequency, since even the worst 0.001% can be costly.
- Real incidents: an agent that wiped a production database (Replit), Zillow's $304M loss from its home-buying model, and a $365k settlement after AI auto-rejected older applicants.
- Model the conversation as a journey (determine loan type, collect details, call eligibility tool, end or request docs, process docs, end or approve) so the agent follows the intended flow.
- Encode business rules as condition-action guidelines rather than prose in one prompt; you can inspect which guideline drove each reply.
- You cannot vibe-prompt a production agent: treat agent behaviour as something engineered and tested at scale.

## Links

- [Parlant](https://github.com/emcie-co/parlant) — Open-source Python framework for customer-facing agents built from guidelines, journeys and tools. (not read: fetch limit)
- [Bright Data skills](https://github.com/brightdata/skills) — Sponsor: skills plugin that lets Claude Code, Cursor, Windsurf and 40+ agents scrape pages as Markdown, run searches returning JSON and extract data from 40+ platforms, handling bot checks and JS rendering. (not read: fetch limit)

## Packages and tools

- [parlant](https://github.com/emcie-co/parlant) — Framework for instruction-following conversational agents (journeys, guidelines, tool calls, reasoning traces) · area: ai-llm
- [Bright Data skills](https://github.com/brightdata/skills) — Live web access skills for coding agents · area: ai-llm

## Worth learning next

- Model a multi-step support or onboarding flow as a state machine your agent must follow, with tools as the only way to change state.
- Red-team tests for an agent: scripted attempts to push it past a business rule, run in CI.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-agents-that-dont-fail-in-production
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d7442aa3cf9c58)
