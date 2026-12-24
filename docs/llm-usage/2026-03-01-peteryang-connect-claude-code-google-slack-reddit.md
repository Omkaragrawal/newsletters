---
title: "Full Tutorial: Connect Claude Code to Google, Slack, Reddit, and More in 40 Min (MCPs, Skills)"
source: "Peter Yang (Behind the Craft)"
date: 2026-03-01
topic: llm-usage
tags: [claude-code, mcp, agent-skills, developer-workflow, ai-workflows]
link: "https://creatoreconomy.so/p/connect-claude-code-to-google-slack-reddit-carl-vellotti"
gmail_thread: "19ca9f12182b84f6"
---

## Summary

A video episode in which Carl Vellotti shows Peter Yang how he connects Claude Code to Google Workspace, Linear, Slack and Reddit so routine work happens from the terminal: prepping for meetings from calendar and docs, turning PRDs into Linear tickets, posting Slack status updates and watching subreddit threads. He also demos a daily-standup command that pulls from several tools, the folder layout of his "Claude Code personal OS", a "consult the council" skill that asks several AI agents for opinions, and getting Claude Code to draw system design diagrams. The email cuts off after the first of ten takeaways; the rest is in the video and on the web post.

## Key takeaways

- Give the agent a fixed folder structure so it always knows where to look and write: /context (company, product docs, goals), /projects (one folder per initiative with PRDs and research), /templates (PRD, Slack update, meeting notes formats), /tools (capabilities like image generation), /workflows (multi-step processes) and /_temp (drafts).
- Wiring MCP servers and skills for the tools you live in (calendar, docs, tickets, chat) turns the terminal agent into one interface for routine updates.
- A single "daily standup" command that gathers data from several tools is a good first automation: high frequency, low risk, mostly reading.
- Templates for recurring outputs (status updates, tickets) keep agent-written artefacts consistent and cut review time.
- Asking several agents for a view on the same question ("council") is a cheap way to surface disagreement before deciding.

## Links

- [How Carl set up his personal OS in Claude Code](https://amankhan1.substack.com/p/how-carl-set-up-his-personal-os-in) — A separate write-up of the same folder-based personal OS setup, found by search because the email's repo link was cut off. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, used here as a general work assistant. · area: ai-llm
- [Linear](https://linear.app/) — Issue tracker; tickets are created from PRDs through Claude Code. · area: devops-infra
- [Granola](https://www.granola.ai/) — AI meeting notes app with prompt "recipes" over meeting context (the episode's partner). · area: ai-llm

## Worth learning next

- Setting up MCP servers for the tools you use daily (GitHub, Slack, your tracker) with read-only scopes first.
- Writing a Claude Code skill or slash command for a repetitive engineering chore, such as a standup summary from git and tickets.

## Source

- Issue on the web: https://creatoreconomy.so/p/connect-claude-code-to-google-slack-reddit-carl-vellotti
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ca9f12182b84f6)
