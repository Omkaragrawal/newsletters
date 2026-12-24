---
title: "My changelog writes itself overnight"
source: "newline"
date: 2026-05-30
topic: llm-usage
tags: [scheduled-agents, claude-code, release-notes, automation, prompting]
link: ""
gmail_thread: "19e79a865af5da1e"
---

## Summary

A short newline email describing a nightly agent that writes the team's release notes. A prompt runs on a schedule at 2 AM (the `/schedule` command in Claude Code, or the Scheduled tab in Claude Cowork), reads every pull request merged into main in the last 24 hours (title, description and diff), and appends a grouped entry to `CHANGELOG.md`. The author frames it as a cron job whose payload is an agent that reads diffs instead of a script that copies files. The rest of the mail promotes a paid in-person Claude Code event.

## Key takeaways

- The template for any "do X every night" agent: a fixed prompt plus a clock; aim the same shape at a nightly dependency report or a morning summary of CI failures.
- The prompt groups entries under Added, Fixed and Changed, tells the agent to skip pure refactors, dependency bumps and test-only changes, and to write fixes in plain user language rather than "fixed NPE in handler".
- Expect a week of tuning: early runs keep refactors and use author-only wording; fold each correction back into the prompt until the output is reliable.
- Limits: the agent cannot judge which change is the headline, spot two harmless-looking PRs that together break compatibility, or write migration notes that live only in someone's head.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; its `/schedule` command runs a prompt on a timer. · area: ai-llm

## Worth learning next

- Set up a scheduled agent (or a GitHub Actions cron calling an LLM) that drafts release notes from merged PRs for one of your repos.
- Add a human review step for breaking changes and migrations, which the agent cannot infer from diffs.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e79a865af5da1e)
