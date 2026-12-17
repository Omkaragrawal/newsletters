---
title: "I Agentified My Entire Customer Feedback Loop, with Atlassian Principal AI PM Avinoam Zelenko"
source: "Product Growth (Aakash Gupta)"
date: 2026-12-08
topic: engineering-career
tags: [product-management, agents, automation, evals]
link: "https://www.news.aakashg.com/p/automate-customer-feedback-loop"
gmail_thread: "1a252f265817f016"
---

## Summary

A podcast plus written guide on turning in-product feedback into customer calls, recaps and roadmap themes with a few automation rules and two agents. An Atlassian principal PM answers every feedback item with a personal email and calendar link, records calls instead of taking notes, has an agent post a short recap with quotes to a 218-person Slack channel, and has a second agent roll up themes linked to real tickets. The post also shows how to build the same loop outside Atlassian (n8n, Zapier or Claude Code) and stresses trust and evals for agent output.

## Key takeaways

- The design rule worth reusing beyond PM work: use plain automation for repetitive, deterministic steps (trigger, email, Slack post) and use an agent only where judgement is needed (writing the recap, grouping themes).
- Feedback dies in four places: nobody answers it, there is no time for calls, insights stay in private notes, and the roadmap does not change; only 4% of teams can trace every roadmap decision to customer evidence.
- Answering every non-internal feedback item with a personal-looking note and a calendar link yields 3 to 4 customer calls a day; throttle it by leaving only 2 to 3 open hours a week.
- Theme roll-ups that link every item to a real ticket, weighted by the revenue behind it, are hard for opinion to override (example: 2,000 performance tickets worth $200K ARR versus 34 missing-SSO mentions worth $2.4M).
- Trust is the main barrier to agent adoption at scale: add evals, a way for the agent to ask a human, and an optional human-in-the-loop review before posting.

## Links

- [Episode on YouTube](https://youtu.be/k7bTg1mmwUA) — The interview with screenshares of the outreach email, the call recap and the theme roll-up. (not read: from issue text)
- [Atlassian State of Product report](https://www.atlassian.com/software/jira/product-discovery/resources/state-of-product-2027) — Survey of 1,000 product people: AI freed time mostly went to strategy (53%) and least to customer research (39%); the top feedback problems are no standard process (43%) and too many tools (41%). (not read: from issue text)
- [Continuous discovery with Teresa Torres](https://www.news.aakashg.com/p/teresa-torres-podcast) — Earlier episode on weekly customer touchpoints. (not read: from issue text)
- [AI customer research](https://www.news.aakashg.com/p/ai-customer-research) — Earlier guide to AI agents that interview customers for you. (not read: from issue text)
- [In-app surveys guide](https://www.news.aakashg.com/p/in-app-surveys-guide) — Source of the finding that a generic "what can we improve?" prompt gets answered about 3.2% of the time. (not read: from issue text)
- [Customer interviews: advanced techniques](https://www.news.aakashg.com/p/customer-interviews-advanced-techniques) — 2023 piece on PMs too busy with specs to talk to users. (not read: from issue text)
- [Before building a feature, talk to customers (2022 post)](https://www.linkedin.com/posts/aagupta_before-building-a-feature-please-talk-to-activity-6985226470650474497-QQal) — Short post on scope crowding out user time. (not read: from issue text)
- [Team OS](https://www.news.aakashg.com/p/team-os-cc) — Shared team setup in Claude Code, compared to the recap's people-tagging. (not read: from issue text)
- [AI customer intelligence](https://www.news.aakashg.com/p/ai-customer-intelligence) — Guide that suggests weighting feedback themes by revenue. (not read: from issue text)
- [n8n vs Claude Code](https://www.news.aakashg.com/p/n8n-vs-claude-code) — Comparison of workflow tools for building such automations. (not read: from issue text)
- [Zapier AI fluency rubric for PMs](https://www.news.aakashg.com/p/zapier-ai-fluency-rubric-for-pms) — Zapier's rubric for AI skills in product roles. (not read: from issue text)
- [Claude Code for growth](https://www.news.aakashg.com/p/claude-code-for-growth) — Using Claude Code for non-coding product workflows. (not read: from issue text)
- [AI evals](https://www.news.aakashg.com/p/ai-evals) — Guide to evals for agent output. (not read: from issue text)
- [Company OS](https://www.news.aakashg.com/p/company-os) — Sharing agent setups across a company. (not read: from issue text)
- [Hims & Hers evals episode](https://www.news.aakashg.com/p/evals-llm-judge) — The episode whose "80% of conversations resolved" figure readers questioned. (not read: from issue text)

## Packages and tools

- [Jira Product Discovery](https://www.atlassian.com/software/jira/product-discovery) — Atlassian tool that keeps ideas next to the customer quotes and tickets behind them · area: utilities
- [Loom](https://www.loom.com/) — Call recorder that writes notes to a private Confluence page · area: utilities
- [Confluence](https://www.atlassian.com/software/confluence) — Wiki where call notes land for the recap agent to read · area: utilities
- [n8n](https://n8n.io/) — Workflow automation tool for building the loop outside Atlassian · area: devops-infra
- [Zapier](https://zapier.com/) — No-code automation service for the same triggers and posts · area: utilities
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent the author used to build a feedback-loop skill · area: ai-llm

## Worth learning next

- Event-driven automation design: which steps belong in deterministic workflows (queues, webhooks) and which need an LLM call.
- Evaluating an agent that posts to a wide audience: sampling, LLM-as-judge and human review gates.

## Source

- Issue on the web: https://www.news.aakashg.com/p/automate-customer-feedback-loop
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a252f265817f016)
