---
title: "Process migrations, shared skills, and weekly readings!"
source: "Refactoring"
date: 2026-11-02
topic: engineering-career
tags: [engineering-leadership, agent-skills, team-practices, migration, ai-adoption]
link: "https://refactoring.fm/p/process-migrations-shared-skills"
---

## Summary

A Monday Ideas edition with two leadership ideas and three readings. First, Will Larson's framing (from LDX3) that every change to how a team delivers software, from manual gates to CI/CD to agentic workflows, should be run like a code migration. Second, OpenAI's Charlie Guo on spreading AI productivity from a few power users to the whole team by treating agent skills like code. Readings include Anthropic replacing git with a custom source control system for agent-scale commit volume.

## Key takeaways

- Run process changes like migrations: understand why people work the current way, get buy-in (Larson started a Jira-to-Linear move with the biggest Jira fans), draw hard lines on what the platform team supports, and keep working the long tail after the "main" cutover.
- Three tiers of agent skills: personal (local folder), project (in the repo, shared by contributors) and organization (internal repos vetted by IT/security). Version them, give them owners and an update process like any code.
- Tooling alone won't make people share AI workflows; if engineers fear looking like they cut corners or are stack-ranked on AI use, they hoard tricks. Leaders need to reward sharing.
- Sponsor data (DX, 500+ orgs): AI made PRs more frequent and more than twice as large, and time to first review more than doubled; review and release are the new bottleneck.
- Reading notes: Anthropic went from ~2,500 to 30,000+ merged changes/day and built its own source control system for always-online agents; Steve Yegge argues for cheap models on tight rails, one case type at a time, scored against humans.

## Worth learning next

- Set up project-level agent skills (e.g. CLAUDE.md/skills folders) in a team repo with owners and review, and measure adoption.
- Review-capacity metrics (PR size, time to first review) once a team adopts coding agents.
