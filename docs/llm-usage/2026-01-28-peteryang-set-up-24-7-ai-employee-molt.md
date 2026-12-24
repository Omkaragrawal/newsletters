---
title: "Full Tutorial: Set Up Your 24/7 AI Employee in 20 Minutes"
source: "Peter Yang (Behind the Craft)"
date: 2026-01-28
topic: llm-usage
tags: [personal-agents, agent-security, prompt-injection, agent-permissions, ai-workflows]
link: "https://creatoreconomy.so/p/full-tutorial-set-up-your-247-ai-employee-clawd-molt"
gmail_thread: "19c04f27cda4673e"
---

## Summary

Peter Yang shows how to set up Molt (formerly Clawd), a free open-source AI assistant that runs on your own computer, uses your Claude subscription and takes tasks by text from messaging apps. He demos five uses (summarising his X timeline, drafting and sending email, a weekly briefing from Gmail, Calendar and Drive, building and deploying a website from one chat message, and building memory from his planning documents) and lists what others use it for. The free part covers where to run it and how to run it safely; the step-by-step install guide is for paid subscribers, with the video covering the same ground.

## Key takeaways

- Run it on a dedicated machine you can leave on (an old laptop with sleep disabled, a $5-10/month VPS such as Hetzner, or a $500 Mac Mini); start with hardware you already own.
- Give the agent its own identity: a separate Apple ID, Gmail and Google account, then share only specific Docs, Sheets and Drive files with it instead of granting your main accounts.
- The reason is prompt injection: an agent that reads your email can be told by a malicious message to delete files or leak data, so limit what it can reach.
- The most useful patterns are pull-together briefings across mail, calendar and docs, and remembered personal context; giving it control of physical devices (one user connected a smart oven) is where caution should be highest.

## Packages and tools

- [Moltbot / OpenClaw](https://www.molt.bot/) — Open-source personal AI agent controlled from messaging apps, using a Claude subscription, with access to mail, docs, GitHub and the browser. · area: ai-llm
- [Hetzner Cloud](https://www.hetzner.com/cloud) — Low-cost VPS host suggested for running the agent 24/7. · area: devops-infra

## Worth learning next

- Threat-modelling a personal agent: which accounts and write actions it gets, and how injected instructions in email or web pages could abuse them.
- Running long-lived agents on a small VPS with process supervision and scoped credentials.

## Source

- Issue on the web: https://creatoreconomy.so/p/full-tutorial-set-up-your-247-ai-employee-clawd-molt
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c04f27cda4673e)
