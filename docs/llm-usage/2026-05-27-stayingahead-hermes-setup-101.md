---
title: "hermes setup 101"
source: "Staying Ahead"
date: 2026-05-27
topic: llm-usage
tags: [hermes-agent, agent-memory, agent-skills, self-hosting, ai-agents]
link: "https://newsletter.stayingahead.com/p/hermes-setup-101"
gmail_thread: "19e696b37918febe"
---

## Summary

A hands-on setup guide for Hermes, Nous Research's open-source agent, written as a sponsored walkthrough for Hostinger's one-click Docker template. The useful part is why Hermes is popular: after each task it writes its own notes as skill files and keeps a user profile, so recurring work gets cheaper and better over time. The author shows a server deployment reachable from Telegram and three test tasks (a Hacker News PDF brief, a thumbnail grid, a script written in the author's voice).

## Key takeaways

- Hermes' main feature is self-written memory: after a task it saves what it did and what worked as a skill file, and updates a user profile, so similar tasks later start from its own notes.
- Ending a prompt with "write down what you learned" is what makes it record the workflow as a reusable skill.
- Run it on an always-on server (VPS) rather than a laptop: it survives lid closes and network drops, keeps memory across restarts, and can be reached over Telegram, Slack, WhatsApp, Discord or Signal.
- Self-hosting keeps API keys, chat history and business context on your own machine; set a strong gateway key from the first install.
- OpenRouter is the simplest model backend (200+ models behind one key); Telegram is connected via a BotFather token plus your Telegram user ID.
- Claims in the issue (unverified): one user saw preferences picked up by day 5 of code reviews, another cut token spend by 90% because context no longer had to be rebuilt each session.

## Links

- [Hermes Agent on GitHub](https://github.com/nousresearch/hermes-agent) — The open-source agent from Nous Research, past 140k stars per the issue (not read: fetch limit).
- [Hermes Agent quickstart](https://hermes-agent.nousresearch.com/docs/getting-started/quickstart) — Official getting-started guide, including connecting messaging channels (not read: fetch limit).
- [Hermes Agent full setup video](https://www.youtube.com/watch?v=3JkcN6rldpc) — The author's 10-minute video walkthrough of the same setup (not read: failed).

## Packages and tools

- [Hermes Agent](https://github.com/nousresearch/hermes-agent) — Open-source, self-improving agent that writes skill files and a user profile after tasks; runs on a server and talks over chat apps · area: ai-llm
- [OpenRouter](https://openrouter.ai/) — One API key for 200+ LLMs, suggested as the model backend · area: ai-llm
- [Docker](https://www.docker.com/) — Hermes is deployed from a prebuilt Docker template · area: devops-infra

## Worth learning next

- Compare Hermes' skill-file memory with Claude Code skills and CLAUDE.md, and what it means for long-lived agent context.
- Securing a self-hosted agent gateway (keys, network exposure, secrets on the VPS).

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/hermes-setup-101
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e696b37918febe)
