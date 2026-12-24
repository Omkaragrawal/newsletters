---
title: "How I AI: How the founder of Morning Brew built a Claude content machine that never runs out of ideas"
source: "Lenny's Newsletter (How I AI)"
date: 2026-07-20
topic: llm-usage
tags: [claude, ai-workflows, ai-writing, feedback-loops, ai-slop, how-i-ai]
link: "https://www.lennysnewsletter.com/p/how-i-ai-how-the-founder-of-morning"
gmail_thread: "19f8018cb3fe2e37"
---

## Summary

Claire Vo talks with Alex Lieberman, co-founder of Morning Brew and Tenex, about the content system he built in Claude. An "Oracle" scans a week of his Slack, Notion, Gmail and meeting notes plus the accounts he follows and ranks daily content ideas; AI interviewer personas pull specifics out of him; a drafting agent writes against a Markdown voice guide; a "Writer's Council" of personas scores drafts until they clear 9 out of 10; and a lessons loop learns from his final edits. The episode also covers employee advocacy as a distribution channel for a bootstrapped company.

## Key takeaways

- Build a reinforcement loop: after each piece, diff the AI draft against what you published, extract general lessons and (with approval) append them to a permanent lessons file, so the system stops repeating mistakes.
- Codify voice in a Markdown file (top posts, hook formulas, structures, language patterns) and draft against it, so output matches the person rather than an internet average.
- Slop is mostly an input problem: if the interviewee gives weak ideas, the model has bad clay to shape. An interview step with persona interviewers that keep asking follow-ups is what supplies real specifics.
- The hard part is knowing what to say, not writing: an idea "Oracle" over recent internal sources plus followed accounts surfaces about 15 ranked ideas a day.
- Map the existing workflow step by step before adding AI, then redesign it from scratch; many inefficiencies found that way have nothing to do with AI.
- A scoring council with a quality threshold (here 9 out of 10, including an "AI slop allergist" persona) enforces the bar without the author policing every post.
- Employee posting can be a large channel: one programme drove 40% of a quarter's inbound leads, and a $5,000 prize pool is cheap next to one recruiting fee.

## Links

- [Alex Lieberman's 6-Step Workflow to Beat AI Slop](https://www.chatprd.ai/how-i-ai/alex-liebermans-6-step-workflow-to-beat-ai-slop) — Write-up of the six steps: Oracle for ranked ideas, AI interview panel, drafting agent using style, voice and lessons files, a persona council that scores and triggers revisions, a lessons loop he approves from his own edits, and repurposing for other channels; he keeps the final publish decision.
- [Build an AI Content Machine to Beat Writer's Block](https://www.chatprd.ai/how-i-ai/workflows/build-an-ai-content-machine-to-beat-writers-block) — Step-by-step workflow page for the content machine itself. (not read: fetch limit)
- [Create a Personalized AI-Powered Job Board for a Smarter Job Hunt](https://www.chatprd.ai/how-i-ai/workflows/create-a-personalized-ai-powered-job-board-for-a-smarter-job-hunt) — A second workflow from the episode: using AI to build a job board tailored to your own criteria. (not read: fetch limit)
- [Launch an AI-Powered Employee Advocacy Program](https://www.chatprd.ai/how-i-ai/workflows/launch-an-ai-powered-employee-advocacy-program) — Workflow for rolling the content system out to employees, as with Tenex's Creator Cup. (not read: fetch limit)

## Packages and tools

- [Claude](https://claude.ai/) — The assistant the whole content machine runs in · area: ai-llm
- [Wispr Flow](https://wisprflow.ai/) — Voice-to-text dictation used to answer the AI interviewers · area: ai-llm

## Worth learning next

- Applying the same "lessons file" feedback loop to coding-agent instructions (CLAUDE.md or AGENTS.md) from your PR review edits.
- LLM-as-judge with several rubric personas and a pass threshold, and its failure modes.
- Pulling context from Slack, Notion and mail through connectors or MCP servers for an internal agent.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-how-the-founder-of-morning
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f8018cb3fe2e37)
