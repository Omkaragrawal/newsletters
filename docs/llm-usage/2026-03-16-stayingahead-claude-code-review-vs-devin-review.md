---
title: "fixed code review"
source: "Staying Ahead"
date: 2026-03-16
topic: llm-usage
tags: [ai-code-review, code-review, claude-code, developer-productivity]
link: "https://www.stayingahead.com/p/fix-ai-code-with-ai"
gmail_thread: "19cf6c5c3bab99a7"
---

## Summary

Argues that AI has moved the bottleneck from writing code to reviewing it: code output per engineer at Anthropic reportedly grew 200%, while the same stretched senior reviewers now face bigger and more PRs, leading to the "Lazy LGTM" problem of approving diffs nobody fully understood. It compares two tools launched weeks apart: Anthropic's Claude Code Review, which runs parallel agents for a deep automated review, and Cognition's Devin Review, which rebuilds the review interface to help humans understand a PR. It also lists three other AI review tools.

## Key takeaways

- Anthropic's internal numbers for Claude Code Review: PRs with substantive review comments rose from 16% to 54%; PRs over 1,000 lines got findings 84% of the time (about 7.5 issues), PRs under 50 lines 31% of the time (about 0.5 issues), and under 1% of findings were marked incorrect.
- Claude Code Review dispatches a team of agents per PR, scales the number of agents with diff size, cross-checks findings to cut false positives and posts one consolidated comment plus inline notes; reviews take about 20 minutes and cost roughly $15 to $25 in tokens each (research preview for Team and Enterprise).
- Devin Review reorders the diff logically instead of alphabetically by file, hides code that was only moved or renamed, adds inline chat with full codebase context, grades flags red/yellow/gray, and can hand a flagged bug to the Devin agent to fix as a new commit for approval; it was free at launch.
- They solve different halves of the problem: automated depth for high PR volume (Claude Code Review) versus comprehension for reviewers who can't tell what changed (Devin Review); big teams may run both.
- A one-line change that looked routine was flagged as critical because it would have broken authentication, the kind of bug tired human reviewers miss.

## Links

- [Claude Code Review docs](https://code.claude.com/docs/en/code-review) — Setup and usage docs for Claude Code's multi-agent PR review. (not read: fetch limit)
- [Devin Review](https://devinreview.com/) — Cognition's review interface with logical diff ordering, inline chat and agent hand-off. (not read: fetch limit)
- [Podcast to watch this week (YouTube)](https://youtu.be/keEi0LoZwL0) — The video podcast the issue recommends. (not read: failed)

## Packages and tools

- [Claude Code Review](https://code.claude.com/docs/en/code-review) — Multi-agent automated PR review in Claude Code, billed per token. · area: ai-llm
- [Devin Review](https://devinreview.com/) — AI-assisted PR review UI from Cognition that can pass fixes to the Devin agent. · area: ai-llm
- [CodeRabbit](https://coderabbit.ai/) — AI code review for GitHub and GitLab with PR summaries, inline comments and reports. · area: ai-llm
- [Greptile](https://greptile.com/) — Codebase-aware AI code review that uses context beyond the diff. · area: ai-llm
- [Cursor BugBot](https://cursor.com/bugbot) — Cursor's automated PR bug finder with fixes in the editor. · area: ai-llm

## Worth learning next

- Adding an AI reviewer to a Node.js repo's CI and measuring signal versus noise (findings accepted vs dismissed).
- Keeping PRs small and reviewable when agents write most of the code: stacked PRs and clear PR descriptions.

## Source

- Issue on the web: https://www.stayingahead.com/p/fix-ai-code-with-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cf6c5c3bab99a7)
