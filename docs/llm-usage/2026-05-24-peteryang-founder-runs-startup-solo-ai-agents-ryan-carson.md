---
title: "How This 5x Founder Runs His Startup Solo With AI Agents (OpenClaw, Codex, Devin) | Ryan Carson"
source: "Peter Yang (Behind the Craft)"
date: 2026-05-24
topic: llm-usage
tags: [openclaw, ai-agents, solo-founder, codex, agent-skills]
link: "https://creatoreconomy.so/p/how-this-5x-founder-runs-his-startup-solo-with-ai-agents-ryan-carson"
gmail_thread: "19e5a53b8841cb85"
---

## Summary

Peter Yang interviews Ryan Carson, a serial founder building his newest startup alone with AI agents. Ryan demos how OpenClaw acts as his "chief of staff" (inbox, calendar, sales outreach) and how he uses Codex and Devin to ship around ten pull requests a day while he sleeps. The episode's framing is that agents are really cron jobs plus markdown files, and that building the system of agents is the actual startup work. The free part of the write-up details the first of ten takeaways; the rest is paywalled.

## Key takeaways

- An "agent" in this setup is a scheduled job plus a markdown skill file: each skill teaches the agent one job, and a cron schedule decides when it runs.
- Ryan's four chief-of-staff skills: an executive assistant that checks email every 15 minutes and flags important mail or calendar clashes on Slack; a nightly business-development job that finds prospects, logs them in a Google Sheet and sends personalised outreach; a daily task manager that keeps one canonical task list instead of inferring tasks from chat history; and a morning task-prep job that builds the day's list from calendar, unread mail and open outreach.
- Onboard an agent like a new employee: give it explicit context, rules and one source of truth rather than expecting it to guess.
- He prefers Devin among coding agents for running feature work unattended, and treats parallel agent PRs as the way a solo founder gets team-level output.

## Links

- [Episode on YouTube](https://www.youtube.com/watch?v=IDqdVZwAwjw) — The full interview and demos, with chapters on OpenClaw setup (02:25), the most-missed OpenClaw setting (08:14), the overnight meeting-booking cron job (17:06), Devin (24:36) and shipping 10 PRs a day (28:33). (not read: failed)
- [Episode on Apple Podcasts](https://podcasts.apple.com/us/podcast/behind-the-craft/id1736359687) — Audio version of the show. (not read: failed)
- [Episode on Spotify](https://open.spotify.com/episode/5eUSIp3onSz2932IR03lUY) — Audio version of the episode. (not read: failed)
- [Ryan Carson on X](https://x.com/ryancarson) — The guest's profile. (not read: failed)
- [OpenClaw install docs](https://docs.openclaw.ai/install) — Installation guide for OpenClaw, the first step before copying Ryan's skills. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://docs.openclaw.ai/install) — Open-source personal AI agent that runs skills (markdown files) on schedules across email, calendar and chat. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, used to build features and to import Ryan's skill setup. · area: ai-llm
- [Devin](https://devin.ai/) — Cognition's autonomous coding agent; Ryan's preferred tool for unattended feature work. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent, mentioned as an alternative way to copy the setup. · area: ai-llm

## Worth learning next

- Build one small scheduled agent yourself (a cron job that reads a markdown instruction file and calls an LLM with tools) to see how little "agent framework" is really needed.
- Think about guardrails for agents that send email as you: approval steps, rate limits and logging of every outbound action.

## Source

- Issue on the web: https://creatoreconomy.so/p/how-this-5x-founder-runs-his-startup-solo-with-ai-agents-ryan-carson
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e5a53b8841cb85)
