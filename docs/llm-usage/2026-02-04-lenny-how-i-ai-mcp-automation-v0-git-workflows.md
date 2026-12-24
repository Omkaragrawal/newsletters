---
title: "This week on How I AI: Automate the tasks you hate + \"Anyone can cook\": How v0 is bringing Git workflows to vibe coding"
source: "Lenny's Newsletter (How I AI)"
date: 2026-02-04
topic: llm-usage
tags: [mcp, ai-workflows, vibe-coding, automation, agent-skills]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-automate-the"
gmail_thread: "19c296d466084cde"
---

## Summary

The weekly recap of two How I AI episodes hosted by Claire Vo. Reid Robinson, an AI product manager at Zapier, shows how he pairs Zapier's MCP connectors with Claude Projects so Claude runs CRM updates, meeting prep and customer-feedback synthesis for him. Vercel CEO Guillermo Rauch shows v0 working as a production tool with branches, preview deployments and pull requests, and explains that the skills.sh marketplace for agent skills was built entirely inside v0.

## Key takeaways

- Treat MCP servers as "app connectors for your AI": each one lets the model read from or act in an app; the jargon matters less than which tools you wire in.
- Tool-heavy workflows get reliable when a Claude Project holds persistent instructions on which tools to call, in what order, and how to handle the data, instead of re-explaining in every chat.
- Find automation targets by asking "if an assistant could run while I sleep, what would it do?"; the answer is usually the hated chores such as CRM hygiene and meeting prep.
- v0 now runs a Git workflow (branch, preview, PR, review, merge), which lets non-engineers make reviewed production changes without a local environment.
- A three-sentence prompt ("add a five-star rating, put it in the sidebar, be mindful of abuse") produced a working feature, and the abuse hint led v0 to add rate limiting; short prompts work when they name the non-functional concern.
- skills.sh, a marketplace of agent skills with about 35,000 community submissions, was designed and built in v0 and deployed on Vercel.

## Links

### Reid Robinson (Zapier): MCPs for the work you hate

- [Reid Robinson's Zapier workflows for CRM automation, meeting prep and feedback loops](https://www.chatprd.ai/how-i-ai/zapier-workflows-for-crm-automation-meeting-prep) — ChatPRD's written walkthrough of the episode's three workflows built on Claude Projects and Zapier MCP. (not read: fetch limit)
- [Automate CRM updates with Claude Projects and Zapier MCPs](https://www.chatprd.ai/how-i-ai/workflows/automate-crm-updates-with-claude-projects-and-zapier-mcps) — Step-by-step setup in which Claude logs meeting notes and updates CRM records through Zapier tools. (not read: fetch limit)
- [Create an automated AI meeting prep assistant with Zapier](https://www.chatprd.ai/how-i-ai/workflows/create-an-automated-ai-meeting-prep-assistant-with-zapier) — Workflow that gathers context on attendees and accounts ahead of each meeting. (not read: fetch limit)
- [Build a self-improving customer feedback knowledge base](https://www.chatprd.ai/how-i-ai/workflows/build-a-self-improving-customer-feedback-knowledge-base) — Workflow that collects and synthesises customer feedback into a knowledge base that keeps updating. (not read: fetch limit)

### Guillermo Rauch (Vercel): vibe coding to production with v0

- [Guillermo Rauch on how to vibe code to production with v0](https://www.chatprd.ai/how-i-ai/vercel-ceo--guillermo-rauchs-production-ready-v0-workflows) — Written summary of the episode's production v0 workflows. (not read: fetch limit)
- [Build a complex interactive 3D application with an AI-powered debugging loop](https://www.chatprd.ai/how-i-ai/workflows/build-a-complex-interactive-3d-application-with-an-ai-powered-debugging-loop) — Workflow for iterating on a 3D app by feeding errors back to the model. (not read: fetch limit)
- [Build and ship production features using a Git-based AI workflow with v0](https://www.chatprd.ai/how-i-ai/workflows/build-and-ship-production-features-using-a-git-based-ai-workflow-with-v0) — Workflow for branching, previewing and opening PRs from v0. (not read: fetch limit)

## Packages and tools

- [Zapier MCP](https://zapier.com/mcp) — Exposes Zapier's app integrations as MCP tools for AI clients. · area: ai-llm
- [Claude Projects](https://www.anthropic.com/news/projects) — Claude workspaces with persistent instructions and files, used here to steer multi-tool workflows. · area: ai-llm
- [v0](https://v0.app) — Vercel's AI app builder, now with branches, previews and pull requests. · area: ai-llm
- [skills.sh](https://skills.sh) — Vercel's marketplace of agent skills, built in v0. · area: ai-llm

## Worth learning next

- Write a project-level instruction file for one recurring backend chore (for example on-call summaries) and wire the needed MCP tools.
- Review how AI-built changes from non-engineers should pass through PR review, previews and rate limiting before production.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-automate-the
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c296d466084cde)
