---
title: "Community updates: taking time off, AI club, and next events"
source: "Refactoring"
date: 2026-08-28
topic: engineering-career
tags: [engineering-leadership, delegation, developer-wellbeing, coding-agents, documentation]
link: "https://refactoring.fm/p/community-updates-taking-time-off"
gmail_thread: "1a047327c407a73b"
---

## Summary

Luca Rossi's first monthly recap of the Refactoring community's live sessions. The August Mastermind discussed how a leader takes time off without the team stalling, and landed on a handover model with a named deputy. The August AI Club shared three stories: Claude skills that cut agent verbosity, treating the codebase as the single source of truth during a legacy migration, and the observation that reviewing model output tires people faster than doing the work. The rest lists the next members-only events.

## Key takeaways

- Before leave, mentally walk the one or two weeks you'll be away and write conditional guidance ("if X, do Y; only call me if Z"), then hand over three things explicitly: open projects and what each needs, people and who covers whom, and processes you own that need a temporary owner.
- Appoint one deputy for everything you didn't foresee, who makes the unexpected calls and is the only person allowed to escalate to you; some handovers turn out to work well enough to keep after you return.
- Glancing at Slack and replying on Slack are different: a reply signals you are reachable and sets an example that's hard to walk back.
- On a 25-year-old app migration, telling agents that the code is the source of truth and docs, tickets and transcripts are only "best-effort context" stopped stale meeting notes from misleading them; the "why" behind decisions is the documentation worth writing on purpose, since agents can't rebuild it from code.
- Some teams have agents update docs as they ship, plus a nightly pass that checks whether yesterday's changes left the docs behind.
- Constant review of model output creates a different, faster kind of fatigue than creative work; responses ranged from speeding up, to protecting the human thinking parts, to deliberately doing less.

## Links

The email carries Substack tracking redirects that couldn't be resolved, and the fetch budget was used up. Event RSVP and community sign-up links are left out.

- Mastermind thread on taking time off — The full write-up of the August Mastermind discussion, inside the paid community. (not read: link not resolved)
- Claude skill that leads with the next action — A small skill that bans preamble so the agent's reply starts with what to do next. (not read: link not resolved)
- Claude skill for simplified technical English — Rewrites output into the controlled register used in aircraft manuals to curb verbosity. (not read: link not resolved)
- August AI Club notes — Full notes from the AI Club session. (not read: link not resolved)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent the shared verbosity-reducing skills were written for. · area: ai-llm

## Worth learning next

- Writing a handover doc and on-call style escalation rules for a team lead's leave.
- Architecture decision records as the "why" layer that agents and new teammates can't infer from code.

## Source

- Issue on the web: https://refactoring.fm/p/community-updates-taking-time-off
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a047327c407a73b)
