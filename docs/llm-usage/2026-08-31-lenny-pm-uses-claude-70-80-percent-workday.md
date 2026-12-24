---
title: "How I AI: How this PM uses Claude to handle 70% to 80% of his workday"
source: "Lenny's Newsletter (How I AI)"
date: 2026-08-31
topic: llm-usage
tags: [claude-cowork, self-improving-agents, context-engineering, ai-workflows, product-management, podcast]
link: "https://www.lennysnewsletter.com/p/how-i-ai-how-this-pm-uses-claude"
gmail_thread: "1a05860dec7f230a"
---

## Summary

How I AI episode with Daniel Blum, a product manager at Melio, who built a self-improving assistant on Claude and Cowork that he says handles 70% to 80% of his workday. It manages his Notion board, plans his week, scans Slack and email for context, writes a morning brief that flags unknown terms, and learns from the gap between its drafts and what he actually sends. He packaged it as a plugin that onboards other Melio employees in about 15 minutes.

## Key takeaways

- Architecture beats tool choice: the system becomes powerful once it can update its own core files and connect to the tools you already use, whichever assistant it runs on.
- Context is a maintained system, not a one-off setup: months of voice memos, decks and brain dumps went into per-area context files, refreshed on a recurring schedule to keep the gap with reality small.
- A strong morning brief surfaces what it doesn't know: it finds unfamiliar terms or projects in Slack, email and notes and asks targeted questions before saving the answers.
- Learn from edits, not explicit feedback: a weekly skill diffs the AI's drafts against the versions actually sent and uses the differences to improve future drafts.
- Treat friction as telemetry: every skill logs moments of correction, and a weekly loop ranks the most common problems and proposes fixes, like analytics for internal tools.
- Expect a slow start: the first weeks feel worse than doing it yourself; the payoff came later, with a week of PM work done in a focused day.
- Personalised onboarding (connect tools, map colleagues, learn voice) is what made the setup usable by colleagues; the remaining gap is persistence, so he teaches the system to recognise each task's "closed state".

## Links

- [Claude Cowork for PMs: My Self-Improving Productivity System](https://www.chatprd.ai/how-i-ai/claude-cowork-for-pms-my-self-improving-productivity-system) — Written walkthrough of Daniel's whole setup from the episode. (not read: fetch limit)
- [Create a Meta-Workflow to Continuously Improve Your AI Assistant's Performance](https://www.chatprd.ai/how-i-ai/workflows/create-a-meta-workflow-to-continuously-improve-your-ai-assistant-s-performance) — Step-by-step for the weekly loop that turns logged friction and draft-vs-sent diffs into updates. (not read: fetch limit)
- [Build a Self-Improving AI Morning Brief to Capture Action Items and Learn Company Jargon](https://www.chatprd.ai/how-i-ai/workflows/build-a-self-improving-ai-morning-brief-to-capture-action-items-and-learn-company-jargon) — Workflow for the morning brief that pulls action items and asks about unknown terms. (not read: fetch limit)
- [Automate Your Weekly Planning with an AI-Powered PM Assistant](https://www.chatprd.ai/how-i-ai/workflows/automate-your-weekly-planning-with-an-ai-powered-pm-assistant) — Workflow for weekly planning against the Notion board. (not read: fetch limit)

## Packages and tools

- [Claude Cowork](https://claude.com/product/cowork) — Anthropic's desktop agent that works across files and connected apps; the base of Daniel's system. · area: ai-llm
- [Notion](https://www.notion.so/) — Workspace where the assistant manages his task board. · area: utilities

## Worth learning next

- Building a draft-vs-final diff loop to tune your own agent instructions (CLAUDE.md, skills).
- Keeping context files fresh with scheduled refresh jobs instead of one-time setup.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-how-this-pm-uses-claude
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a05860dec7f230a)
