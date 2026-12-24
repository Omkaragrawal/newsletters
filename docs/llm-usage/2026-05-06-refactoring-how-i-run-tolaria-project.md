---
title: "How I Run the Tolaria Project"
source: "Refactoring"
date: 2026-05-06
topic: llm-usage
tags: [open-source, coding-agents, bug-triage, developer-productivity, workflows]
link: "https://refactoring.fm/p/how-i-run-the-tolaria-project"
gmail_thread: "19dfc1dd8be95f02"
---

## Summary

Luca Rossi describes the workflows he built to keep up with Tolaria, his open-source desktop app for markdown knowledge bases, after it hit about 10K GitHub stars in two weeks and drew 200+ issues, 150+ PRs and 150+ feature requests while he worked on it part-time. The agenda covers inputs, a single prioritised backlog that coding agents can pull from, validation, release and analytics. Free preview only: the email covers the inputs section; the backlog, validation, release and analytics parts are behind the paywall.

## Key takeaways

- Map every input channel first (user bug reports, feature requests, contributor PRs, Sentry crash reports, your own ideas) and normalise them into two kinds of work: bugs and features.
- Bugs and features need different homes: bugs need only reproduction and a fix (he runs a zero-bugs policy on GitHub Issues), while features need voting, status updates, specs and a vision filter (a separate Canny board).
- The split shows in the numbers: two weeks in, 15 of 200 bugs were open but 81 of 150 feature requests, because features carry far more decisions.
- An in-app "contribute" panel that routes people to the right channel by the kind of help they offer cuts down misfiled issues.
- The goal of the backlog step is one prioritised list from which agents can take work, which makes human validation the next bottleneck to manage.

## Links

- [Tolaria](https://github.com/refactoringhq/tolaria) — The open-source, git-first app for managing large markdown knowledge bases for people and AI agents that the post is about (not read: fetch limit).
- [Introducing Tolaria](https://refactoring.fm/p/introducing-tolaria) — The earlier Refactoring post announcing the app; found by search as background (not read: fetch limit).
- [Star History](https://www.star-history.com) — Ranking of fast-growing GitHub repos, where Tolaria placed tenth in a week (not read: fetch limit).

## Packages and tools

- [Tolaria](https://github.com/refactoringhq/tolaria) — Desktop app (Mac, Linux, Windows) for markdown knowledge bases, built largely with AI coding · area: utilities
- [Canny](https://canny.io) — Feature-request board with voting and status updates, used here for features separate from bugs · area: utilities
- [Sentry](https://sentry.io) — Crash and error telemetry, one of the inputs that spawns bug work · area: observability

## Worth learning next

- Issue triage automation with coding agents: labelling, reproduction and draft fixes from a single backlog.
- Release and changelog workflows that close the loop back to every input channel.

## Source

- Issue on the web: https://refactoring.fm/p/how-i-run-the-tolaria-project
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dfc1dd8be95f02)
