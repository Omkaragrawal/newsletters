---
title: "This week on How I AI: Claude Cowork tutorial for non-engineers + Build your own Slack inbox (for $0)"
source: "Lenny's Newsletter (How I AI)"
date: 2026-04-13
topic: llm-usage
tags: [ai-workflows, agent-skills, automation, context-engineering, personal-software]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-claude-cowork"
gmail_thread: "19d87677172ce359"
---

## Summary

The weekly How I AI recap covers two episodes. Yash Tekriwal (Clay) built a custom Slack inbox that cuts 100 to 150 daily notifications to the 30 to 40 that need action, using OpenClaw and Perplexity Computer; his point is to have AI build deterministic tools once rather than redo the same task each time. JJ Englert (Tenex) shows how he runs a "daily operating system" in Claude Cowork: a brain file with his context, reusable skills trained on good and bad examples, and daily briefings that prepare his day. Both use an "anti-to-do list" of hated chores as the backlog for automation.

## Key takeaways

- Use AI to write deterministic code that pulls structured data through APIs, and keep the model only for the fuzzy last step (here, sorting into action-required, need-to-read and FYI); it is cheaper and more predictable than asking a model to categorise every message.
- Triage Slack by source first (DMs, group mentions, threads, channel mentions), then by urgency, to turn notification overload into a short actionable list.
- Start every agent project with a "brain" markdown file describing who you are, how you work and who you work with, so each task starts with your context.
- When building a skill, save good outputs as examples and bad ones as explicit "don't do this" examples; that is how the agent learns subjective preferences.
- Keep an anti-to-do list and spend time each day automating one item off it.
- Yash expects a wave of small, maintained "micro-software" built on top of existing SaaS rather than SaaS dying; personalised apps will fill the gap between platform features and each person's workflow.

## Links

### Yash Tekriwal: custom Slack inbox

- [Taming Slack with a Custom AI-Built Dashboard](https://www.chatprd.ai/how-i-ai/taming-slack-with-a-custom-ai-built-dashboard) — Episode write-up of how the Slack digest and dashboard were built (not read: fetch limit).
- [How to Turn a Text Digest into an Interactive Kanban Dashboard](https://www.chatprd.ai/how-i-ai/workflows/how-to-turn-a-text-digest-into-an-interactive-kanban-dashboard) — Step-by-step workflow for converting the text digest into a kanban-style web dashboard (not read: fetch limit).
- [How to Prototype a Website Redesign Using an AI with Browser Access](https://www.chatprd.ai/how-i-ai/workflows/how-to-prototype-a-website-redesign-using-an-ai-with-browser-access) — Workflow for having a browsing agent study a site and prototype a redesign (not read: fetch limit).
- [How to Build a Custom AI-Powered Text Digest for Slack Notifications](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-a-custom-ai-powered-text-digest-for-slack-notifications) — Workflow for pulling Slack notifications through the API and categorising them into a digest (not read: fetch limit).

### JJ Englert: Claude Cowork daily operating system

- [JJ Englert's Guide to a 'Daily Operating System' with Claude Cowork](https://www.chatprd.ai/how-i-ai/jj-englerts-guide-to-a-daily-operating-system-with-claude-cowork) — Episode write-up covering the brain file, skills and daily briefings (not read: fetch limit).
- [Build a Multi-Persona 'Sub-Advisory Board' for Instant Feedback](https://www.chatprd.ai/how-i-ai/workflows/build-a-multi-persona-sub-advisory-board-for-instant-feedback) — Workflow for getting feedback on work from several AI personas at once (not read: fetch limit).
- [Train Claude Cowork to Write Emails in Your Personal Style](https://www.chatprd.ai/how-i-ai/workflows/train-claude-cowork-to-write-emails-in-your-personal-style) — Workflow for an email-drafting skill trained with good and bad examples (not read: fetch limit).
- [How to Set Up a 'Daily Operating System' in Claude Cowork](https://www.chatprd.ai/how-i-ai/workflows/how-to-set-up-a-daily-operating-system-in-claude-cowork) — Workflow for the morning briefing that plans the day across tools (not read: fetch limit).

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Personal agent used to build the Slack digest tool · area: ai-llm
- [Perplexity Computer](https://www.perplexity.ai/) — Cloud agent that routes subtasks to different models and deploys apps with pre-authenticated connectors · area: ai-llm
- [Claude Cowork](https://claude.com/) — Anthropic's desktop agent for non-coding knowledge work with projects, skills and file access · area: ai-llm
- [Slack API](https://api.slack.com/) — Source of the notification data the digest pulls · area: http-networking

## Worth learning next

- Build a small Node.js Slack digest: pull mentions via the Slack Web API, sort deterministically, and call an LLM only for the final priority label.
- Write a context ("brain") file and two skills with good/bad examples for your own coding agent setup.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-claude-cowork
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d87677172ce359)
