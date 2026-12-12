---
title: "Process migrations, shared skills, and weekly readings!"
source: "Refactoring"
date: 2026-11-02
topic: engineering-career
tags: [engineering-leadership, agent-skills, team-practices, migration, ai-adoption]
link: "https://refactoring.fm/p/process-migrations-shared-skills"
gmail_thread: "1a19b887a7a217af"
---

## Summary

A Monday Ideas edition with two leadership ideas and three readings. First, Will Larson's framing (from LDX3) that every change to how a team delivers software, from manual gates to CI/CD to agentic workflows, should be run like a code migration. Second, OpenAI's Charlie Guo on spreading AI productivity from a few power users to the whole team by treating agent skills like code. Readings include Anthropic replacing git with a custom source control system for agent-scale commit volume.

## Key takeaways

- Run process changes like migrations: understand why people work the current way, get buy-in (Larson started a Jira-to-Linear move with the biggest Jira fans), draw hard lines on what the platform team supports, and keep working the long tail after the "main" cutover.
- Three tiers of agent skills: personal (local folder), project (in the repo, shared by contributors) and organization (internal repos vetted by IT/security). Version them, give them owners and an update process like any code.
- Tooling alone won't make people share AI workflows; if engineers fear looking like they cut corners or are stack-ranked on AI use, they hoard tricks. Leaders need to reward sharing.
- Sponsor data (DX, 500+ orgs): AI made PRs more frequent and more than twice as large, and time to first review more than doubled; review and release are the new bottleneck.
- Reading notes: Anthropic went from ~2,500 to 30,000+ merged changes/day and built its own source control system for always-online agents; Steve Yegge argues for cheap models on tight rails, one case type at a time, scored against humans.

## Links

- [How AI is Changing Engineering Management](https://refactoring.fm/p/how-ai-is-changing-engineering-management) — Research-backed look at how the engineering manager role is shifting: the core areas of product, tech, process and team stay, AI speeds up information work but complicates reviews and quality, and managers must decide what to do with the freed time.
- [Will Larson's blog](https://lethain.com/) — Home of Will Larson, author of An Elegant Puzzle and Staff Engineer, who writes about engineering management, strategy and processes.
- [The Best Ideas from LDX3 and ProductLab](https://refactoring.fm/p/the-best-ideas-from-ldx3-and-productlab) — Luca's conference notes, including Will Larson on running delivery changes like migrations, Meg Adams on hard conversations, Camille Fournier on management with AI, Justin Reock on AI metrics and n8n's founder on AI adoption.
- [Building With Agents Today with Charlie Guo](https://refactoring.fm/p/building-with-agents-today-with-charlie) — Podcast episode 69 with OpenAI developer experience engineer Charlie Guo on the Codex team, sharing AI workflows across a team, and the economics of coding agents.
- [Redesigning source control at Anthropic](https://www.anthropic.com/engineering/redesigning-source-control) — Anthropic explains why merges growing from about 2,500 to over 30,000 a day pushed it to build Scion, an in-house version control system designed for always-online agent clients, and how the five-month migration went.
- [Hunger beats tenure: Advice for junior engineers](https://felixrieseberg.com/hunger-beats-tenure-advice-for-junior-engineers/) — Felix Rieseberg says coding interviews no longer give signal on his team and argues junior engineers can stand out by proposing bold ideas and backing one with a fast prototype.
- [The Counting House](https://yegge.ai/essays/the-counting-house/) — Steve Yegge's framework for applying AI to high-volume back-office work: stateless models on tight rails, a policy table and orchestrator, tiers of autonomy, and QA that scores the model against human workers.

## Packages and tools

- [Jira](https://www.atlassian.com/software/jira) — Issue tracker that Will Larson's team migrated away from · area: utilities
- [Linear](https://linear.app) — Issue tracker that was the target of that migration · area: utilities
- [Git](https://git-scm.com) — Version control system that Anthropic outgrew at agent-scale commit volume · area: devops-infra
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, whose team Charlie Guo discusses when talking about sharing agent skills · area: ai-llm

## Worth learning next

- Set up project-level agent skills (e.g. CLAUDE.md/skills folders) in a team repo with owners and review, and measure adoption.
- Review-capacity metrics (PR size, time to first review) once a team adopts coding agents.

## Source

- Issue on the web: https://refactoring.fm/p/process-migrations-shared-skills
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a19b887a7a217af)
