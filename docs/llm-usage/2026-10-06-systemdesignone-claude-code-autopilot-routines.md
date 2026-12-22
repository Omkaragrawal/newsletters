---
title: "Claude Code on Autopilot: Schedule It Once and Walk Away"
source: "The System Design Newsletter"
date: 2026-10-06
topic: llm-usage
tags: [claude-code, scheduled-agents, automation, headless-mode, guardrails]
link: "https://newsletter.systemdesign.one/p/claude-code-website-monitoring-routine"
gmail_thread: "1a111913600a3a34"
---

## Summary

Part 4 of a Claude Code series (#188), by guest author Gencay: running Claude on a schedule with Claude Code Routines (called Scheduled Tasks in Cowork). It explains local versus cloud routines, the headless `claude -p` mode underneath, and builds a daily website check from one prompt that reports to Slack. Free preview only; the GitHub watcher, remote dispatch, and the guardrails section are for paid members. A partner webinar slot sits near the top.

## Key takeaways

- A scheduled agent is a different kind of worker: the job runs whether you are there or not, so the tasks worth scheduling are the ones you keep postponing (uptime checks, repo watching, weekly reports).
- Local routines run on your machine and need it awake; cloud routines run on Anthropic's servers with the laptop closed and add triggers (schedule, Git event, API) and delivery (push, email, Slack), plus optional auto-fix of pull requests from CI and review comments.
- Every scheduled job is built on headless mode, `claude -p`, which runs Claude with no chat window.
- A routine can be created by prompting: "every morning at 8, open these pages, check broken links, layout problems and console errors; report one line saying clean, otherwise list only real issues to Slack." Claude asks a few clarifying questions and approvals before creating it, and "Run now" plus History let you test it.
- Design the report for a reader who was asleep: one line when clean, only real issues otherwise. The teaser lists permission, key and connector guardrails and a validation harness (tests and hooks checking the agent's work) as the trust layer.

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent with local and cloud Routines and headless `claude -p` mode · area: ai-llm

## Worth learning next

- Running `claude -p` from cron or CI with a restricted tool allowlist
- Writing hooks and tests that validate an unattended agent's output

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/claude-code-website-monitoring-routine
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a111913600a3a34)
