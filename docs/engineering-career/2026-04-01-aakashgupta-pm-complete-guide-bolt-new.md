---
title: "The PM's Complete Guide to Bolt.new"
source: "Product Growth (Aakash Gupta)"
date: 2026-04-01
topic: engineering-career
tags: [ai-prototyping, ai-app-builders, ai-pm, prompting, vibe-coding]
link: "https://www.news.aakashg.com/p/pm-guide-bolt"
gmail_thread: "19d4abd7b8a6cda8"
---

## Summary

A sponsored but substantive guide to AI prototyping for product managers, centred on Bolt.new, the StackBlitz spin-off that runs a full Node.js environment in the browser through WebContainers and generates full-stack apps with Claude models. It covers when prototyping helps and when it hurts, how prototypes now show up at every stage (ideation, planning, discovery, PRD handoff, design, engineering start), a four-step build workflow, good versus bad prompts, a debugging playbook, advanced tips, a comparison with Lovable, Replit and v0, and the checklist for taking a prototype to production.

## Key takeaways

- Prototype to learn, not to ship: build three rough variants for a clear problem in a day, put them in front of users within 24 to 48 hours, then throw away the losers; only productionise after validation.
- Specific prompts win: name layout, states and styling ("sidebar of projects, task lists grouped by To Do / In Progress / Done, 16px gap, 12px corners") rather than "make a task app" or "make it look better".
- Debugging with an agent: state the intended behaviour, not the symptom ("Save should store the form in Supabase and redirect to the dashboard; nothing happens now"), and ask for a plan with no code before a complex fix.
- Checkpoint before risky changes and keep a PROGRESS.md the tool reads each session to carry decisions across sessions.
- Moving to production means real secrets management (no hardcoded keys), proper auth (Supabase Auth, Auth0, Clerk), hosting that scales, and a refactor pass with a coding agent such as Claude Code.
- Tool fit: Bolt for fast iteration with control, Lovable for non-technical users, Replit for apps needing persistent data and built-in auth, v0 for polished front ends.
- Attaching a working prototype to a PRD removes ambiguity that prose specs leave.

## Links

- [The PM's Complete Guide to Bolt.new](https://www.news.aakashg.com/p/pm-guide-bolt) — The full post, with a companion interactive guide built in Bolt (comparison tools, a tool-picker quiz, walkthroughs) and the landpmjob.com case study of a cohort business hosted on Bolt; summary from the mail. (not read: fetch limit)

## Packages and tools

- [Bolt.new](https://bolt.new) — Browser-based AI app builder that generates full-stack apps and deploys them in one click · area: ai-llm
- [WebContainers](https://webcontainers.io) — StackBlitz runtime that runs Node.js inside the browser tab, the reason Bolt starts instantly · area: runtime
- [Lovable](https://lovable.dev) — AI app builder aimed at non-technical users, with Supabase sync · area: ai-llm
- [Replit](https://replit.com) — Cloud IDE and agent with built-in database and auth · area: ai-llm
- [v0](https://v0.app) — Vercel's AI tool for polished front-end prototypes · area: frontend-ui
- [Supabase](https://supabase.com) — Postgres with auth, realtime and storage, the usual backend for these prototypes · area: databases-orms
- [Claude Code](https://code.claude.com/docs/en/overview) — Coding agent suggested for refactoring a prototype into production code · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor for local development after export · area: ai-llm
- [Windsurf](https://windsurf.com) — AI code editor alternative to Cursor · area: ai-llm
- [Figma](https://www.figma.com) — Design tool whose files can be imported into Bolt · area: frontend-ui
- [Magic Patterns](https://www.magicpatterns.com) — Design-first AI prototyping tool · area: frontend-ui
- [Base44](https://base44.com) — AI app builder for whole apps · area: ai-llm

## Worth learning next

- How WebContainers run Node.js in the browser (WASM, service workers, a virtual file system).
- Using a quick prototype as part of a backend design doc to pin down API shapes with product and frontend teams.

## Source

- Issue on the web: https://www.news.aakashg.com/p/pm-guide-bolt
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d4abd7b8a6cda8)
