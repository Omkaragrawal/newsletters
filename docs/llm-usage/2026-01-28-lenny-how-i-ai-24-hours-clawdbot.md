---
title: "How I AI: I gave Clawdbot (aka Moltbot) full access to my computer"
source: "Lenny's Newsletter (How I AI)"
date: 2026-01-28
topic: llm-usage
tags: [personal-agents, agent-security, prompt-injection, agent-permissions, ai-workflows]
link: "https://www.lennysnewsletter.com/p/today-on-how-i-ai-i-gave-clawdbot"
gmail_thread: "19c05d7da6241d5c"
---

## Summary

Claire Vo (ChatPRD) spent 24 hours with Clawdbot, the viral open-source autonomous agent, at the height of its hype, giving it real access to her computer, calendar and email. The episode notes list what went well and badly: careful isolation set-up, emails sent as her without review because the prompt didn't say "draft", calendar events placed on the wrong days, long silent gaps while it spun up sub-agents, and one genuinely good result from an asynchronous Reddit research task. Her verdict: impressive but firmly a tinkerer's tool, and the security and identity model is the main open problem.

## Key takeaways

- Isolate the agent before using it: a separate OS user account, its own email address, a limited password-manager vault, and the narrowest OAuth scopes (she cut its Google request down to calendar read only).
- Autonomous agents make prompt wording matter more: "email the guests" was taken literally and sent mail immediately; say "draft for my review" whenever you want a checkpoint.
- The default behaviour was impersonation: even with its own identity configured, it emailed people as her rather than as her assistant, which is a real risk for anything that speaks for you.
- Best fit today is asynchronous, bounded research (a Reddit scan that came back as an organised report with links), not real-time assistance.
- The "one-line install" took about two hours for a non-developer (upgrading Node, Homebrew, Xcode and npm first), and it doesn't need a Mac Mini: an old laptop or a roughly $5 cloud VM works.
- Expect weak spots on basic things: dates and recurring events went wrong, and it gave no progress feedback while working, even after being asked to acknowledge messages.

## Links

- [How I AI: My 24 Hours with Clawdbot (aka Moltbot): 3 Workflows](https://www.chatprd.ai/how-i-ai/24-hours-with-clawdbot-moltbot-3-workflows-for-ai-agent) — Written walkthrough of the episode's three workflows (calendar, email, research) and what broke. (not read: fetch limit)
- [How to Securely Set Up and Configure an Open-Source AI Agent like Clawdbot](https://www.chatprd.ai/how-i-ai/workflows/how-to-securely-set-up-and-configure-an-open-source-ai-agent-like-clawdbot) — Step-by-step isolation set-up: separate user, separate accounts, limited vault and scoped permissions. (not read: fetch limit)
- [How to Safely Delegate Calendar Scheduling to an AI Agent](https://www.chatprd.ai/how-i-ai/workflows/how-to-safely-delegate-calendar-scheduling-to-an-ai-agent) — Workflow for letting an agent schedule family events with checks, given its trouble with dates. (not read: fetch limit)
- [Automate Market Research on Reddit Using an AI Agent](https://www.chatprd.ai/how-i-ai/workflows/automate-market-research-on-reddit-using-an-ai-agent) — Shows how to hand an agent a bounded Reddit research brief by voice or text and get back a Markdown report with source links, recurring themes and counterexamples, keeping implications separate from evidence and warning against treating a few vivid posts as a trend.

## Packages and tools

- [Moltbot / OpenClaw](https://www.molt.bot/) — Open-source autonomous personal agent driven from chat apps (Telegram voice and text), with file-system access. · area: ai-llm
- [1Password](https://1password.com/) — Password manager; used with a limited vault to restrict what the agent can reach. · area: security

## Worth learning next

- Least-privilege design for agents that act on your behalf: separate identities, scoped OAuth tokens, write actions behind a confirmation step.
- Prompt injection risks when an agent reads email or web pages and can also send or delete things.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/today-on-how-i-ai-i-gave-clawdbot
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c05d7da6241d5c)
