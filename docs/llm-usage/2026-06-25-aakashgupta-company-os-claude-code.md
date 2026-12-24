---
title: "How to Build a Company OS in Claude Code with Jiaona Zhang, CPO at Laurel AI"
source: "Product Growth (Aakash Gupta)"
date: 2026-06-25
topic: llm-usage
tags: [claude-code, agent-skills, ai-adoption, ai-native-teams, ai-pm]
link: "https://www.news.aakashg.com/p/company-os-jz"
gmail_thread: "19efb2766a44ce72"
---

## Summary

A podcast episode and write-up with Jiaona Zhang, CPO at Laurel AI, on running a whole company on a "Company OS" in Claude Code so that even customer-success staff ship to production. The OS is one GitHub repo with a folder per team, a skill file per activity, and those skills loaded into Claude's organisation settings so everyone has them by default. The post then covers how to spread AI use beyond engineering, a "captain" model for feature ownership with two review tracks, and a four-level scale for judging how AI-native a person or team really is.

## Key takeaways

- Build the ontology before the tooling: map each function's work to categories and tasks, mark which should get more human time and which should be automated, and let that map define the repo's folder structure.
- A skill file is an opinionated Markdown guide to how your company does one task (a renewal email, a support triage), not a generic prompt; uploaded at the org level, one person's best workflow becomes everyone's default.
- Deliver skills where people already work: a daily Slack brief lists each meeting with the skill to use for it.
- Give AI adoption a dedicated owner ("AI Operations", described as the new BizOps), and use a company-wide hackathon to prove non-engineers can build.
- Each feature gets one end-to-end captain (engineering, design or PM, whoever owns the hardest problem); small scoped work goes through a fast PR-review track, while changes to core interactions or architecture get a full strategy and architecture review.
- A four-level AI maturity scale (chat, workflow automation, building apps, shipping shared apps to customers) plus a screen-share test in interviews shows where someone really is within a minute.

## Links

- [I spent 100s of hours building a PM OS for you](https://www.news.aakashg.com/p/pm-os) — Earlier guide to a personal PM operating system in Claude Code, the first step this post builds on. (not read: fetch limit)
- [I spent the last week building an OS in Claude Code (Team OS)](https://www.news.aakashg.com/p/team-os-cc) — Earlier guide extending the PM OS to a whole product team. (not read: fetch limit)
- [PM guide to shipping your first pull request](https://www.news.aakashg.com/p/pm-guide-ship-production) — How a PM gets a change through review and into production with coding agents. (not read: fetch limit)
- [Laurel raises $100M Series C](https://www.laurel.ai/resources-post/ai-time-platform-laurel-raises-100-million-to-transform-the-professional-services-industry) — Laurel's funding announcement for its AI time-tracking platform for professional services. (not read: fetch limit)
- [AI Agents for PMs](https://www.news.aakashg.com/p/ai-agents-pms) — Guide to building first workflow automations as a PM (level 2 of the maturity scale). (not read: fetch limit)
- [How to Become a Builder PM](https://www.news.aakashg.com/p/how-to-become-a-builder-pm) — Episode with Mahesh Yadav on moving from workflows to building real apps. (not read: fetch limit)
- [Episode transcript: How to build an AI-native team](https://www.aakashg.com/how-to-build-ai-native-team/) — Full transcript of this conversation. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent the Company OS runs on; skills are loaded via Claude's org settings. · area: ai-llm
- [Devin](https://devin.ai) — Coding agent whose reviewers channel Laurel uses for the fast PR track. · area: ai-llm
- [Laurel](https://www.laurel.ai/) — AI time-tracking platform built by the guest's company. · area: utilities

## Worth learning next

- Writing and versioning agent skill files in a shared repo, with review, the same way as code.
- Setting up two review tracks for agent-written PRs in your own team (fast scoped track vs architecture review).

## Source

- Issue on the web: https://www.news.aakashg.com/p/company-os-jz
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19efb2766a44ce72)
