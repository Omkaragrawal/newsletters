---
title: "How to Use OpenClaw as an Engineering Leader"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-04-06
topic: llm-usage
tags: [openclaw, personal-agents, engineering-leadership, agent-security, automation]
link: "https://newsletter.eng-leadership.com/p/how-to-use-openclaw-as-an-engineering"
gmail_thread: "19d5fcb08570d9a2"
---

## Summary

Gregor Ojstersek sets up OpenClaw, the open-source personal agent you talk to through a messaging app, on a dedicated Mac mini and runs three test projects: a Twilio script that phones him, a technical specification refined over three rounds, and a full implementation of that spec pushed to a separate GitHub account. He walks through the install (Xcode CLI tools, Homebrew, Node.js 24, the install script, `openclaw onboard --install-daemon`, the local gateway dashboard, Telegram pairing) and shares what went wrong: rate limits on a single provider, cost, and hallucinations. He ends with concrete ways an engineering leader can use it.

## Key takeaways

- Isolate the agent: run it on a wiped, separate machine or a VM with its own email, Apple ID and GitHub account, never on your daily laptop, because it gets broad access to the whole computer.
- Configure several model providers (Anthropic, OpenAI, Gemini and others) so OpenClaw can fail over when one hits rate limits; a large build exhausted a single Anthropic key quickly.
- Model choice is a cost lever: switching from Sonnet 4.6 to Haiku cut cost sharply with similar results on his tasks.
- On real codebases, treat the agent like a new engineer: give it a GitHub account scoped to specific repos, have it open PRs, review and comment, and never grant direct write access to main.
- Leader use cases: throwaway internal tools and proofs of concept, pre-meeting briefs from the calendar, daily project-status summaries from Jira or Linear, a morning cron listing PRs open more than two days, and turning an incident Slack thread into a retrospective draft.
- Agents don't replace judgment: you still need solid engineering fundamentals to tell when the proposed approach is wrong.

## Links

- [OpenClaw](https://github.com/openclaw/openclaw) — The open-source personal AI assistant the article installs; it runs on your own device, talks through WhatsApp, Slack, Discord or Telegram, and can split work across sub-agents. (not read: fetch limit)
- [ClawHub](https://clawhub.com/) — The public registry of OpenClaw skills (the article cites more than 46k), where you can also publish your own. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Self-hosted autonomous assistant controlled via messaging apps, with sub-agents, skills, cron jobs and a local gateway dashboard · area: ai-llm
- [ClawHub](https://clawhub.com/) — Skill registry for OpenClaw · area: ai-llm
- [Homebrew](https://github.com/Homebrew/brew) — macOS package manager used to install Node.js 24 for OpenClaw · area: cli-terminal
- [Twilio](https://www.twilio.com/) — Telephony API the agent scripted to place a phone call · area: http-networking

## Worth learning next

- Least-privilege setups for autonomous agents: separate accounts, scoped repo access, secrets handling and PR-only workflows.
- Multi-provider LLM routing and fallback when rate limits hit, applicable to any Node.js service calling LLM APIs.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-to-use-openclaw-as-an-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d5fcb08570d9a2)
