---
title: "What is \"loop engineering?\""
source: "The Pragmatic Engineer"
date: 2026-07-14
topic: llm-usage
tags: [loop-engineering, ralph-loop, coding-agents, claude-code, codex, automation]
link: "https://newsletter.pragmaticengineer.com/p/what-is-loop-engineering"
gmail_thread: "19f619d1ee4165f3"
---

## Summary

Gergely Orosz looks into "loop engineering", which trended after Claude Code's creator said his job is now writing loops that prompt Claude rather than prompting it himself. The piece traces the idea to Geoffrey Huntley's "Ralph Wiggum" bash loop, follows how Codex, Hermes and Claude Code shipped a `/goal` command in April and May 2026 that packages the same pattern, and collects about 210 reader replies on loops they actually run. It then covers disappointment and token cost, asks whether looping was a stopgap until harnesses caught up, and suggests context engineering may matter more for most developers. The email is cut at the paywall partway through the examples.

## Key takeaways

- The Ralph loop in its purest form is `while :; do cat PROMPT.md | claude-code ; done`: a goal, a plan of items with success criteria, one item per run, a fresh context window each time, and progress persisted to files (an updated PRD plus a progress log) so each run starts clean and the plan can change.
- It existed to work around context limits (about 200K tokens in mid-2025) and context rot; senior judgement is still needed to steer it.
- `/goal` turns that into one command: a completion condition, how to check it and a budget (for example "reduce p95 checkout latency below 120 ms while keeping the correctness suite green"); after each turn a small fast model checks the condition and starts another turn if it isn't met. `/loop` is the interval version, like `setTimeout`.
- Most real "loops" from ~210 replies are event triggers and cron jobs with an agent inside: Sentry issue to PR (one open PR at a time, Slack ping if unreviewed), pulling the next flaky test and fixing it (one engineer got 13 PRs), pre-triaging alerts before on-call joins, reviewing a design plan repeatedly until no new major issues, nightly e2e failures investigated and fixed with a retry cap, and a framework migration run as a skill on a 30-minute cron.
- Counterpoints: agents drift, a human in the loop often does better, and on API-priced tokens loops get expensive fast; outside AI-infra work, understanding context windows may pay off more than deep loop design.

## Links

- [Loop Engineering (Addy Osmani)](https://addyosmani.com/blog/loop-engineering/) — Defines loop engineering as replacing yourself as the person who prompts the agent by designing the system that does it. (not read: fetch limit)
- [Ralph Wiggum as a "software engineer"](https://ghuntley.com/ralph/) — Geoffrey Huntley's original post on the bash-loop technique and the experiments he ran with it. (not read: fetch limit)
- [Using Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) — OpenAI's guide to persistent Goals with completion conditions, checks, constraints and budgets. (not read: fetch limit)
- [Claude Code scheduled tasks](https://code.claude.com/docs/en/scheduled-tasks) — Docs for running Claude Code on an interval or schedule (`/loop`). (not read: fetch limit)
- Boris Cherny's conference remark, Peter Steinberger's post, Matt Pocock's "Ship working code while you sleep" tutorial, Hermes' and Claude Code's `/goal` release notes, the OpenCode and Pi `/goal` plugins and readers' replies are linked only through redirects. (not read: failed)

## Packages and tools

- [Claude Code](https://code.claude.com/docs/en/scheduled-tasks) — Added `/loop` in March and `/goal` on 12 May 2026. · area: ai-llm
- [Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) — OpenAI's coding agent; shipped Goals (`/goal`) in April 2026. · area: ai-llm
- [Hermes Agent](https://hermes-agent.nousresearch.com/) — Open-source agent framework that shipped its own `/goal` on 2 May 2026. · area: ai-llm
- [OpenCode](https://github.com/sst/opencode) — Open-source coding agent with a community `/goal` plugin. · area: ai-llm
- [n8n](https://github.com/n8n-io/n8n) — Workflow automation, the pre-AI way to run triggers that loops now replace or extend. · area: devops-infra
- [Sentry](https://github.com/getsentry/sentry) — Error tracking whose new issues trigger the issue-to-PR loop. · area: observability

## Worth learning next

- Build one small loop for a real chore (flaky test triage or CI-failure fixes) with a retry cap and a human review gate, and track its token cost.
- Context engineering: what to persist to files between runs so each agent starts with a small, fresh context.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/what-is-loop-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f619d1ee4165f3)
