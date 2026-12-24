---
title: "how to openclaw"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-04-06
topic: llm-usage
tags: [ai-agents, openclaw, self-hosting, ai-tools]
link: "https://www.stayingahead.com/p/how-to-openclaw"
gmail_thread: "19d62b84357ce26e"
---

## Summary

A sponsored walkthrough for running the OpenClaw self-hosted assistant somewhere other than your laptop. The argument is that a local agent dies when the machine sleeps or the IP changes and shares state with everything else, while a raw VPS costs hours of setup (Node, env vars, SSL, process supervision). The issue then steps through Hostinger's one-click OpenClaw plan (pick an AI provider key or built-in credits, choose Telegram or WhatsApp, launch an isolated Docker container, pair a Telegram bot from BotFather) and closes with the trade-offs. Three tools of the week open the issue.

## Key takeaways

- An always-on agent needs to live on infrastructure that stays up: scheduled workflows and 3 a.m. messages fail if the agent runs on a dev machine.
- Self-hosting an agent on a VPS means owning provisioning, Node install, secrets in env vars, SSL and a process manager that restarts on crash, plus fixing breakages after updates.
- Telegram is the easiest channel for a personal agent because it uses official bot APIs; WhatsApp needs a dedicated number and can flag unusual activity.
- Managed one-click hosting trades control for convenience: custom Docker setups or unusual dependencies hit friction, and you depend on the host's uptime; a VPS stays the answer when full self-sovereignty matters.
- Giving the agent live web access (scraping/search built in) is what makes it useful from day one, versus answering only from training data.

## Links

### Tools of the week

- [Straude](https://straude.com/) — A daily coding log that totals token counts, estimated API spend and streaks from Claude Code and Codex, sending only aggregate numbers while prompts and code stay local.
- [AutoAgent](https://github.com/kevinrgu/autoagent) — Open-source loop where a meta-agent edits a single-file agent harness (prompts, tools, orchestration), runs benchmark tasks in Docker and keeps a change only if the score improves, hill-climbing overnight; the human steers by editing `program.md`.

### Background

- [Claude Code memory docs](https://code.claude.com/docs/en/memory) — Linked from the issue's banner; Anthropic's docs on how Claude Code stores and loads project memory. (not read: failed)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Self-hosted AI assistant that connects to WhatsApp, Telegram, Slack and Discord. · area: ai-llm
- [Straude](https://straude.com/) — Usage and spend tracker for Claude Code and Codex. · area: ai-llm
- [AutoAgent](https://github.com/kevinrgu/autoagent) — Meta-agent that auto-tunes an agent harness against benchmarks. · area: ai-llm
- [Hostinger OpenClaw hosting](https://www.hostinger.com/openclaw-hosting) — Managed one-click OpenClaw in an isolated Docker container (the issue's sponsor). · area: devops-infra

## Worth learning next

- Running a long-lived Node.js agent process under a supervisor (systemd, PM2 or a container restart policy) with secrets kept out of the image.
- Benchmark-driven harness tuning: build a small eval set before letting an agent rewrite prompts or tools.

## Source

- Issue on the web: https://www.stayingahead.com/p/how-to-openclaw
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d62b84357ce26e)
