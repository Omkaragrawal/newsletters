---
title: "Claude PM Masterclass from Former FAANG AI PM Jyothi Nookula"
source: "Product Growth (Aakash Gupta)"
date: 2026-07-14
topic: llm-usage
tags: [claude, claude-skills, mcp, ai-automation, product-management, agents]
link: "https://www.news.aakashg.com/p/the-complete-claude-stack-for-pms"
gmail_thread: "19f5dbe06adc6314"
---

## Summary

A podcast episode and written guide with Jyothi Nookula, an AI PM who won her company's hackathon with Claude Code, on getting measurable value from a Claude seat. It frames the Claude ecosystem as five layers to climb in order: models, surfaces, knowledge (projects, skills, memory), integrations (MCP) and agents. The agent layer covers scheduled automations, a GAN-style adversarial evaluator loop and a personal "chief of staff" knowledge base served over a local MCP server.

## Key takeaways

- Model choice rule of thumb: default to the mid model (Sonnet) for most work, use the top model only when depth genuinely fails, and push high-volume triage, tagging and scheduled jobs to the cheapest (Haiku) to save tokens.
- Skills beat prompts: a skill is a saved playbook with a when-to-use trigger, a checklist and numbered steps; split it into several files once it passes about 500 lines, write it yourself (AI-written skill files reportedly underperform), version it like code and review it when output quality drifts.
- Adversarial agent loop: one agent builds, a second hunts for flaws against broad criteria, and the first revises until it passes, borrowing the generator/discriminator idea from GANs.
- A "chief of staff" agent needs more than connectors: a structured knowledge base (people, meetings, documents, priorities, patterns) with extraction templates, fed first by the highest-signal sources (meeting transcripts), with an MCP server on top.
- Scheduled desktop automations only run while the laptop is on, so time them to working hours; they can replace brittle multi-node no-code flows.
- Connect the tools you use daily, not every MCP available; use plan mode to design a build before any code is written.

## Links

- [Build your PM operating system](https://www.news.aakashg.com/p/pm-os) — Aakash's earlier guide to a PM OS in Claude Code with pre-built skill files; recommended as the place to run most work. (not read: fetch limit)
- [Claude Code Team OS](https://www.news.aakashg.com/p/team-os-cc) — Earlier guide to a shared team workspace in Claude Code. (not read: fetch limit)
- [Company OS](https://www.news.aakashg.com/p/company-os) — Earlier guide to a company-wide Claude setup. (not read: fetch limit)
- [Job Search OS](https://www.news.aakashg.com/p/job-search-os) — Aakash's Claude Code workspace for running a job search. (not read: fetch limit)
- [Steal 6 of my Claude Skills](https://www.news.aakashg.com/p/steal-6-of-my-claude-skills) — Aakash's open-sourced Claude skills to clone and adapt. (not read: fetch limit)
- [You should build a PM GitHub](https://www.news.aakashg.com/p/you-should-build-a-pm-github) — Argument for versioning PM artefacts and skills in Git so bad changes can be rolled back. (not read: fetch limit)
- [Claude automations for PMs](https://www.news.aakashg.com/p/claude-automation-pms) — Guide to scheduled Claude automations such as morning briefs, end-of-day wraps and standup briefs. (not read: fetch limit)
- [You should be using Claude Cowork](https://www.news.aakashg.com/p/you-should-be-using-claude-cowork) — Guide to Cowork in the desktop app, the starting point for scheduled agents. (not read: fetch limit)
- [n8n vs Claude Code](https://www.news.aakashg.com/p/n8n-vs-claude-code) — Comparison of no-code workflow tools with Claude-driven automations. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent; used here for hackathon builds, the PM OS and the chief-of-staff KB. · area: ai-llm
- [Claude Cowork](https://www.anthropic.com/) — Desktop-app agent mode that runs scheduled tasks against connected tools. · area: ai-llm
- [Claude Design](https://www.anthropic.com/) — Claude surface for decks and prototypes that follow an uploaded brand guide, with a visual editor. · area: ai-llm
- [Hyperagent](https://www.news.aakashg.com/p/the-complete-claude-stack-for-pms) — Sponsor tool for turning recurring PM work into reusable agents. · area: ai-llm
- [Granola](https://www.granola.ai/) — Meeting-notes tool whose transcripts feed the chief-of-staff knowledge base. · area: ai-llm
- [n8n](https://github.com/n8n-io/n8n) — Workflow automation tool that scheduled Claude automations can replace. · area: devops-infra

## Worth learning next

- Write one multi-file skill for a recurring backend task (for example incident write-ups or PR descriptions) and version it in Git.
- Build a small local MCP server over a folder-structured knowledge base and query it from a desktop client.

## Source

- Issue on the web: https://www.news.aakashg.com/p/the-complete-claude-stack-for-pms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f5dbe06adc6314)
