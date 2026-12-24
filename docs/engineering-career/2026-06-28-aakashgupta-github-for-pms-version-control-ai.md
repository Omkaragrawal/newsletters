---
title: "GitHub for PMs: Version Control for Everything You Build With AI"
source: "Product Growth (Aakash Gupta)"
date: 2026-06-28
topic: engineering-career
tags: [version-control, git, claude-md, agent-skills, ai-pm, claude-code]
link: "https://www.news.aakashg.com/p/github-for-pms"
gmail_thread: "19f0abdec53822cf"
---

## Summary

Written with Google AI PM Shubham Saboo (creator of Awesome LLM Apps), the post argues that the files that drive an AI setup (CLAUDE.md, skills, eval criteria, prompt templates) change weekly and silently degrade, so they need version control like code. It proposes three repos per PM: a private workspace for personal context, a shared-tools repo for skills others can fork (with personal and company context stripped), and one repo per project holding the plan, evals and code. It then walks the daily git rhythm (pull, branch, edit, commit, push, PR, merge) driven through Claude Code in plain language. The four concrete workflows (skill rollback, CLAUDE.md pruning, autoresearch tracking, eval versioning), the practice repo and the starter kit are behind the paywall; this note covers the free part.

## Key takeaways

- Treat prompt and agent configuration as code: when a CLAUDE.md or skill that worked last month starts producing worse output, git history shows exactly which line changed and lets you restore the old version in one command, instead of hunting through old chats.
- A private repo is not a privacy strategy: set up `.gitignore` first, remove API keys, `.env` files, customer names, transcripts, HR feedback and Slack exports, run a secret scan, and only then push.
- Split repos by audience and lifespan: personal workspace (your context), shared tools (context-free, forkable skills, reviewed through PRs), and one repo per initiative so the project's plan, eval criteria and prompt iterations are a complete record when it ships.
- Commit after each change you would want to roll back on its own, with a message that says what and why ("add behaviour contract check to PRD reviewer", not "update").
- Having the workspace on GitHub also means a new machine is set up by cloning, and mobile Claude Code sessions can read the same CLAUDE.md and files.

## Links

- [Build your PM operating system](https://www.news.aakashg.com/p/pm-os) — Aakash's earlier guide to a Claude Code "PM OS" folder of skills, context and templates, which this post puts under git. (not read: fetch limit)
- [You should build a PM GitHub](https://www.news.aakashg.com/p/you-should-build-a-pm-github) — His guide to why PMs should keep a public GitHub, using Shubham Saboo's repo (which helped him get hired at Google) as the example; also filed as [its own note](2026-02-27-aakashgupta-github-got-pm-hired-google.md). (not read: fetch limit)
- [Tool School: GitHub 101](https://hannahstulberg.substack.com/p/tool-school-github-101) — A from-scratch GitHub guide for non-engineers moving to AI coding tools: installing Git, SSH keys and the GitHub CLI, then repos, branches, commits, pull requests and merging, with a practice repo.
- [Ship your first PR](https://www.news.aakashg.com/p/pm-guide-ship-production) — His guide to the code pull-request workflow for PMs, including a PLANNING.md per feature. (not read: fetch limit)
- [Claude Code Team OS](https://www.news.aakashg.com/p/team-os-cc) — Hannah Stulberg's shared team repo at DoorDash with nested CLAUDE.md navigation, shared skills such as customer-call summaries and launch gates, and an upgrade command from a personal PM OS. (not read: fetch limit)
- [10 laws of Claude skills](https://www.news.aakashg.com/p/10-laws-claude-skills) — His rules for writing reusable Claude Code skill files. (not read: fetch limit)
- [Carl Vellotti on CLAUDE.md as persistent context](https://www.news.aakashg.com/p/carl-vellotti-3) — Episode explaining CLAUDE.md as the context file Claude reads every session. (not read: fetch limit)
- [Evals in Claude Code with Aparna Dhinakaran](https://www.news.aakashg.com/p/aparna-dhinakaran-podcast) — Episode on eval criteria as scoring functions. (not read: fetch limit)
- [AI evals explained simply](https://www.news.aakashg.com/p/ai-evals-explained-simply) — His introduction to writing eval criteria for AI features. (not read: fetch limit)
- [PM prompt library](https://www.news.aakashg.com/p/pm-prompt-library) — His collection of prompt templates for PM work. (not read: fetch limit)
- [I open-sourced my Claude Code setup](https://www.aibyaakash.com/p/i-open-sourced-claude-code-setup) — His public repo of shareable skills, the example for the shared-tools repo. (not read: fetch limit)
- [PM .gitignore template](https://drive.google.com/file/d/1AS0Z4YM3WngsWrTlg31TG8X_Jq7XvGEZ/view) — Downloadable ignore file that keeps secrets and sensitive files out of a PM workspace repo. (not read: fetch limit)

## Packages and tools

- [awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) — Apache-2.0 collection of 100+ open-source agents, agent skills, RAG apps, MCP tools and framework crash courses. · area: ai-llm
- [gstack](https://github.com/garrytan/gstack) — Garry Tan's MIT-licensed skill pack that gives Claude Code or Codex a "small engineering team": review, QA, a destructive-command guard, planning skills and a ship command that runs tests and a review panel before opening a PR. · area: ai-llm
- [pm-skills](https://github.com/phuryn/pm-skills) — MIT-licensed marketplace of product-management skills and chained workflows for Claude Code and Cowork, grouped into plugins from discovery to go-to-market and reviewing AI-built code. · area: ai-llm
- [claude-code-pm-course](https://github.com/carlvellotti/claude-code-pm-course) — Source for free interactive courses teaching PMs Claude Code, Cursor, Codex and Antigravity. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent used here to run every git step in plain language. · area: ai-llm

## Worth learning next

- Put your own coding-agent setup (CLAUDE.md, skills, MCP configs) in a git repo with a secret scanner such as gitleaks in a pre-commit hook.
- Version eval criteria alongside prompts so a regression can be traced to the exact prompt or skill change.

## Source

- Issue on the web: https://www.news.aakashg.com/p/github-for-pms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f0abdec53822cf)
