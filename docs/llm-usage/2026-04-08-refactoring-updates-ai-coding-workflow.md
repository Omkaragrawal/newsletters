---
title: "Updates to my AI Coding Workflow"
source: "Refactoring"
date: 2026-04-08
topic: llm-usage
tags: [ai-coding, claude-code, coding-agents, code-health, adr, knowledge-management]
link: "https://refactoring.fm/p/updates-to-my-ai-coding-workflow"
gmail_thread: "19d6bf0ef5de33f6"
---

## Summary

A one-month follow-up to Refactoring's popular AI coding workflow post. The author is turning his side project Tolaria, an opinionated personal knowledge management app built for working with agents, into a free open-source product, and reports its numbers after about seven weeks of agent-written code. He explains how he now runs OpenClaw and Claude Code separately and asynchronously rather than having one steer the other. The email stops at the paywall just as it reaches the coding workflow details (CI gates, ADRs, specs, spending and his CLAUDE.md).

## Key takeaways

- Output after about seven weeks of agents writing all the code: 1,526 commits (~30 a day), ~70K lines, ~3,000 tests at ~85% coverage, 9.5/10 code health in CodeScene and 40+ ADRs, with the author writing no code and reading little of it.
- CI gates on code health and test coverage are still the highest-leverage part of the workflow; they are what keep quality up while volume grows 2.5x in a month.
- Having one agent constantly steer another was very token-expensive; the split now is a broad-context agent for specs, status and ideas, and Claude Code for coding, ADRs, docs and QA, with the first only restarting the second if it stalls.
- Knowledge management is a core agent problem: agents need a reliable, current collaboration surface (meeting notes linked to people, voice notes into tasks, articles split into atomic ideas) more than they need more intelligence.
- ADRs (architecture decision records) were called the best recent addition, giving agents a record of why core tech choices were made (details behind the paywall).

## Links

- The links (the earlier AI coding workflow post, Tolaria, a Karpathy post on personal knowledge setups, the weekly digests, podcast and community pages) were tracking redirects only and could not be resolved. (not read: fetch limit) The earlier post is filed here as [My AI coding workflow](2026-02-25-refactoring-my-ai-coding-workflow.md).

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, used for all coding, docs, ADRs and QA · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal agent used for specs, status checks and brainstorming · area: ai-llm
- [CodeScene](https://codescene.com/) — Code health analysis used as a CI quality gate · area: devops-infra

## Worth learning next

- Add code-health and coverage gates to CI before letting agents write most of the code.
- Keep ADRs in the repo as agent context for why decisions were made.

## Source

- Issue on the web: https://refactoring.fm/p/updates-to-my-ai-coding-workflow
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d6bf0ef5de33f6)
