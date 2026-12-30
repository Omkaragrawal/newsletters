---
title: "Learn 95% of Claude Code in 30 Minutes (Updated for Opus 5.6)"
source: "Peter Yang (Behind the Craft)"
date: 2026-12-23
topic: llm-usage
tags: [claude-code, coding-agents, agent-workflows, multi-agent]
link: "https://creatoreconomy.so/p/learn-95-of-claude-code-in-30-minutes"
gmail_thread: "1a2a36eadd09f30f"
---

## Summary

A free 30-minute video course, with a written outline, on using Claude Code with Opus 5.6, built around making a kids' habit-and-rewards app end to end. After reading Anthropic's recent guides, the author groups 35 tips into three themes: coordinate a team of agents from a project, make Claude verify its own work against a definition of done, and keep instructions short because newer models need fewer of them. The email gives the themes, the video chapters and the first tip; the other 34 written tips are for paid subscribers.

## Key takeaways

- Define what "done" looks like before the agent starts (examples of good output, an end-to-end check) so it can verify its own work and loop until it gets close, instead of you checking every step.
- Run larger work from a project: one coordinator thread plans and starts worker threads, tracks them and reports back, which beats juggling many separate chats.
- Newer models need fewer instructions; prune old rules from your instruction files (Claude Code has a built-in prompt audit for this) rather than piling on more.
- The course flow is a usable template: set up the project, research and design before building, show an example of good and let it loop, make it prove the app works end to end, then automate repeat tasks and turn lessons into skills.

## Links

- Learn 95% of Claude Code in 30 Minutes (video course) — The free half-hour video covering all 35 tips while building the habit-tracking app, with chapters for project setup, design, looping on examples, end-to-end verification and skills. (not read: from issue text; redirect-only link)
- Goodmark app preview — A preview of the finished app, where kids tick off daily tasks for points and spend them on rewards. (not read: from issue text; redirect-only link)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent for the terminal and desktop; projects coordinate worker threads and a prompt audit prunes outdated instructions. · area: ai-llm

## Worth learning next

- Writing verifiable acceptance checks (tests, scripts, screenshots) that a coding agent can run on its own before it reports done.
- Coordinator and worker agent patterns, and when splitting work across threads costs more than it saves.

## Source

- Issue on the web: https://creatoreconomy.so/p/learn-95-of-claude-code-in-30-minutes
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a36eadd09f30f)
