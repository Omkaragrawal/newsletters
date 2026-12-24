---
title: "meet my ea"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-03-24
topic: llm-usage
tags: [personal-agents, automation, ai-workflow]
link: "https://www.stayingahead.com/p/meet-my-ea"
gmail_thread: "19d200206cec9ce3"
---

## Summary

A hands-on look at Recipes, a new feature of Poke, an AI assistant that lives in iMessage and SMS. Recipes turn it from reactive (you text, it answers) into proactive: you describe an automation in plain English, Poke works out which accounts to connect, builds it and runs it on a schedule. The author builds three (a Strava check that praises or mocks you each morning, a weekly-priority reminder loop, and a 7 pm list of important unanswered emails across several Gmail accounts), lists a few community recipes, and notes an SDK for builders. A short news strip links Zuckerberg building a CEO agent, OpenAI courting private equity, and a Claude announcement.

## Key takeaways

- Proactive scheduled agents defined in one sentence ("every evening at 7 pm, list important emails I haven't replied to") replace a lot of hand-built automation; asking for a dry run right away is a cheap way to check one.
- A single-priority loop works: ask for one weekly priority on Sunday, remind daily until it's marked done.
- Recipes are shareable links with a creator payout (up to $1 per active user), which the author compares to WeChat mini programs, but delivered over SMS and iMessage so it reaches every phone.
- For custom integrations, data sources or event-driven automations there is an SDK started with `npx poke`.
- The recipe library is still thin and mostly personal productivity.

## Links

- [This AI can be your EA (earlier issue)](https://www.stayingahead.com/p/this-ai-can-be-your-ea) — The author's first review of Poke as an inbox-aware assistant in iMessage. (not read: fetch limit)
- [Mark Zuckerberg is building an AI agent to help him be CEO (WSJ)](https://www.wsj.com/tech/ai/mark-zuckerberg-is-building-an-ai-agent-to-help-him-be-ceo-eddab2d5) — News item in the issue's headline strip. (not read: paywall)
- [OpenAI offers private equity firms a 17.5% guaranteed return (Forbes)](https://www.forbes.com/sites/josipamajic/2026/03/23/openai-offers-private-equity-firms-a-175-guaranteed-return-to-win-the-enterprise-ai-race-against-anthropic/) — Report that OpenAI offered PE firms a guaranteed return to win enterprise AI deals against Anthropic. (not read: fetch limit)
- [Claude announcement on X](https://x.com/claudeai/status/2036195789601374705) — Third headline item; content only shown as an image in the mail. (not read: failed)
- [Mood Checker recipe](https://poke.com/r/9D-TXBZ-q0o) — Community recipe for a daily emotional check-in with a weekly summary of highs and lows. (not read: fetch limit)
- [Calendar Links recipe](https://poke.com/r/MfIUBoMB2kc) — Community recipe that creates scheduling links across cal.com, Notion Calendar and Google Calendar. (not read: fetch limit)

## Packages and tools

- [Poke](https://poke.com/) — AI assistant over iMessage and SMS; Recipes add scheduled, proactive automations and an SDK (`npx poke`). · area: ai-llm
- [Strava](https://www.strava.com/) — Fitness tracker connected in the first recipe. · area: utilities

## Worth learning next

- How scheduled agent tasks should handle auth, idempotency and missed runs (the same problems as cron jobs, plus LLM variability).

## Source

- Issue on the web: https://www.stayingahead.com/p/meet-my-ea
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d200206cec9ce3)
