---
title: "The Pulse: 'Tokenmaxxing' as a weird new trend"
source: "The Pragmatic Engineer"
date: 2026-04-23
topic: engineering-career
tags: [ai-adoption, llm-cost, developer-productivity, engineering-culture, metrics]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-tokenmaxxing-as-a-weird-6b2"
gmail_thread: "19dbb4d51c4815b0"
---

## Summary

A free excerpt from The Pulse on "tokenmaxxing": engineers burning AI tokens to climb usage leaderboards or avoid being flagged as not AI-native. Meta's internal "Claudeonomics" leaderboard tracked more than 85,000 employees, who used 60.2 trillion tokens in 30 days (about $900M at Anthropic list prices), and engineers described waste, throwaway work and even outages from careless AI code; Meta took it down after press coverage. Microsoft and Salesforce dashboards push similar behaviour, with Salesforce showing minimum expected spend per tool. Shopify is the counterexample: it renamed its leaderboard a usage dashboard, added circuit breakers for runaway agents and has leaders ask top spenders what they built.

## Key takeaways

- Token count is the new lines-of-code metric: once it becomes a target, engineers game it (asking the agent questions already answered in docs, prototyping features they will throw away, defaulting to agents for work faster by hand).
- Put a circuit breaker on AI spend: Shopify cuts off a person's access when daily spend spikes, then restores it if the spike was deliberate; this caught runaway agents and even infra bugs.
- Look at "whose tokens cost the most" per request rather than "who spent the most" overall; expensive individual tokens pointed Shopify to deep, interesting work.
- Scale of the waste: 60.2T tokens in 30 days at Meta; Salesforce set expected minimums of $100 on Claude Code and $70 on Cursor per week and later lifted maximums.
- A cynical but plausible motive: high internal usage generates real-world traces that can train the company's own coding models.
- When rolling out AI tools, use usage dashboards to encourage experimentation early, then review high spenders' outcomes instead of ranking people by volume.

## Links

- The Information's report on Meta's token leaderboard — Source of the "Session Immortal"/"Token Legend" ranks, the 85,000-employee leaderboard and the 60.2 trillion token figure. (not read: link not resolved)
- The Pragmatic Engineer Podcast with Farhan Thawar (Shopify) — Episode where Shopify's Head of Engineering described celebrating top token users and reviewing why they spend what they do. (not read: link not resolved)
- Last week's full issue of The Pulse — The paid issue this excerpt came from (one of four topics). (not read: link not resolved)
- This week's The Pulse — Covers token spend breaking budgets at 15 companies, AI vendors (GitHub Copilot, Anthropic) limiting less profitable individual users while business spend grows about 10x, and low morale at Meta amid layoffs and employee tracking. (not read: link not resolved)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent whose spend Salesforce tracks against minimum and maximum targets · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor with per-engineer spend targets at Salesforce · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Personal agent; Meta engineers ran an OpenClaw-like internal agent that burned tokens for little outcome · area: ai-llm

## Worth learning next

- Design per-user AI spend limits with alerting and an override flow (a budget circuit breaker) for an internal LLM gateway.
- Outcome metrics for AI-assisted engineering (lead time, change failure rate) instead of usage counts.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-tokenmaxxing-as-a-weird-6b2
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dbb4d51c4815b0)
