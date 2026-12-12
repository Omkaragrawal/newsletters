---
title: "The Pulse: Details of incident.io's AI spend"
source: "The Pragmatic Engineer"
date: 2026-11-13
topic: llm-usage
tags: [ai-spend, coding-agents, engineering-productivity, code-review, incidents]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-details-of-incidentios"
gmail_thread: "1a1d129ccf1e36b5"
---

## Summary

A data-heavy look at how incident.io adopted AI coding agents over two years: PR volume, review patterns, release frequency, incidents and spend per engineer. The company introduced an "effort point" (a medium-sized PR, scored by a model) to compare AI cost and output across teams, and found productivity gains concentrated among tenured engineers while cost per engineer dropped sharply with a cheaper frontier model.

## Key takeaways

- About 80% of production PRs now contain agent-generated code; parallel agent sessions in separate git worktrees were the step change.
- Versus a year earlier: 3.4x PRs shipped, PR size up 4.8x (22 to 111 lines), PRs with no human reviewer up from 12% to 43%, human comments per effort point down 80%, incidents per 1,000 PRs down 60%.
- Spend peaked at ~$4,500/engineer/month and dropped to ~$1,600 after moving to Opus 5.5 (about 80% Claude, 20% Cursor); roughly $1.6M/year in total.
- Cost per PR varies legitimately by team: infra and AI teams burn more tokens on exploration, benchmarks and evals that don't produce PRs, so no single cost-per-PR target fits all.
- Median engineer output barely moved (+10% PRs/week); tenured engineers gained ~70%. New hires are told to avoid AI for their first month to learn the codebase, as heavy early AI use hurt long-term performance.
- Fewer incidents per change but more overall; most early incidents were review-catchable code bugs (addressed with stricter AI review rules), and now most stem from missing knowledge about production behaviour, so they are building feedback loops for agents to observe production.

## Links

- [The Pulse: Details of incident.io's AI spend](https://newsletter.pragmaticengineer.com/p/the-pulse-details-of-incidentios) — The article itself, which has no outbound content links beyond the company's homepage: two years of incident.io data on PR volume, review patterns, releases, incidents and AI spend per engineer, measured with a model-scored "effort point" unit.

## Packages and tools

- [incident.io](https://incident.io/) — Incident management startup that shared its internal AI spend and output data for the analysis · area: observability
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent, where most of incident.io's AI spend goes · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor named among the tools incident.io engineers used · area: ai-llm
- [Cursor Bugbot](https://cursor.com/bugbot) — Cursor's automated PR review bot, named in the review-pattern data · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — AI coding assistant named in the history of incident.io's AI adoption · area: ai-llm

## Worth learning next

- Running multiple coding-agent sessions in parallel with git worktrees.
- Defining team metrics for AI-assisted delivery (cycle time, escaped defects, review load) as a backend lead.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-details-of-incidentios
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d129ccf1e36b5)
