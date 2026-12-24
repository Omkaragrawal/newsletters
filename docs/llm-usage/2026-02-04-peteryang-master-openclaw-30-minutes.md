---
title: "Master OpenClaw in 30 Minutes (Safe Setup + 5 Real Use Cases + Memory)"
source: "Behind the Craft (Peter Yang)"
date: 2026-02-04
topic: llm-usage
tags: [personal-agents, agent-security, least-privilege, cron, agent-memory]
link: "https://creatoreconomy.so/p/master-openclaw-in-30-minutes-full-tutorial"
gmail_thread: "19c291178c4a938e"
---

## Summary

Peter Yang shows how he runs OpenClaw, an open source personal AI assistant, as an "AI employee" he texts from his phone, with a video tutorial and a written guide. He recaps a five-step safe setup, then walks through five delegated tasks: creating calendar invites, editing shared Google Docs and Sheets, replying by voice using free Edge TTS voices, a 6:30 AM daily briefing built from calendar, Linear, X and memory via cron jobs, and a Friday email report of YouTube and Substack stats. The Google Workspace connection steps and the memory and "soul" personalisation are behind the paywall.

## Key takeaways

- Safe setup in five steps: run the bot on a dedicated machine, give it its own Apple and Gmail identities, run `clawdbot security audit --deep` and follow its fixes, grant read access to your main account but write access only to selected files, and never share the bot or add it to group chats or websites.
- Least privilege is the core idea: the bot can read the calendar and edit only documents explicitly shared with it, not the whole Drive.
- Scheduled jobs (cron) turn an assistant into something proactive, such as a morning brief or weekly report, instead of something you have to prompt.
- Where there is no API (Substack stats), the bot was made an admin and used a browser to pull the data; where there is public data (YouTube) it used `yt-dlp`.
- It feels like onboarding an employee you train over time rather than using an app, which is why the author prefers it to one-off vibe-coded tools.

## Links

- [Video tutorial on YouTube](https://youtu.be/ji_Sd4si7jo) — The full walkthrough: safe setup, the five use cases, Google Workspace connection and memory personalisation. (not read: failed)
- [Amphetamine](https://apps.apple.com/us/app/amphetamine/id937984704) — Free macOS app used to keep the bot's Mac awake around the clock. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Open source, self-hosted personal AI assistant reachable from messaging apps, with memory, scheduled jobs and a built-in security audit. · area: ai-llm
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) — CLI for downloading videos and metadata from YouTube and other sites; used here to pull public video stats. · area: cli-terminal
- [edge-tts](https://github.com/rany2/edge-tts) — Uses Microsoft Edge's online text-to-speech voices for free; gave the bot a voice. · area: ai-llm
- [Amphetamine](https://apps.apple.com/us/app/amphetamine/id937984704) — Keeps a Mac from sleeping. · area: utilities

## Worth learning next

- Threat-modelling a personal agent with tool access: separate identities, scoped OAuth grants and prompt-injection risk from group chats and web pages.
- Scheduling agent jobs reliably (cron, retries, notifications), similar to backend job schedulers.

## Source

- Issue on the web: https://creatoreconomy.so/p/master-openclaw-in-30-minutes-full-tutorial
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c291178c4a938e)
