---
title: "Devex floor, saving the day, and weekly reading"
source: "Refactoring"
date: 2026-04-20
topic: engineering-career
tags: [developer-experience, ai-productivity, engineering-management, feedback-loops, open-source]
link: "https://refactoring.fm/p/devex-floor-saving-the-day-and-weekly"
gmail_thread: "19da9b4519fb59e8"
---

## Summary

Luca Rossi's Monday Ideas #204 argues that good developer experience is the floor a team needs before AI tools pay off, using State of Software Delivery numbers that show the median team getting nothing from AI while top teams speed up sharply. It then recalls his interview with Rands on hero culture and prevention, and closes with three readings: James Stanier on who the senior engineers of 2035 will be, a rebuttal to Cal.com closing its source, and Will Larson on using agents as scaffolding for recurring tasks.

## Key takeaways

- Against a year earlier, the median team saw +15% feature-branch activity, -7% main-branch activity and a 15% lower main-branch success rate, so effectively zero gain from AI; the top 5% were about 2x faster at the same success rate, top 10% +50% and top 25% +25%, and these were mostly teams already strong three years ago.
- Devex rests on three factors, each with a diagnostic question: balanced cognitive load (what feels hard?), tight feedback loops (what feels slow?) and enough focus time (what feels wasteful or interrupting?).
- Rands' point: "Why did the day need saving?" Celebrating heroics rewards cleaning up avoidable messes; good management deals with yellow flags early, including giving small corrective feedback before problems grow, and goes unnoticed when it works.
- Closing source does not remove attack surface, because AI can probe a running system black-box; continuous AI-driven defence is the better answer to AI vulnerability scanning.
- Will Larson's pattern: prototype a recurring workflow with an agent, then refactor the predictable parts into deterministic code and keep the agent only where it handles ambiguity.

## Links

- State of Software Delivery report — The CI/CD delivery report (branch activity and main-branch success rates) Rossi commented on last month. (not read: fetch limit)
- DevEx, AI and Product Engineering as the new pyramid of software engineering — Rossi's longer piece on why devex is the base for AI gains. (not read: link not resolved)
- Interview with Rands on Refactoring — The conversation on AI, engineering management and hero culture (also on Spotify and Substack). (not read: fetch limit)

### Weekly readings

- [Who Will Be the Senior Engineers of 2035?](https://www.pulse.bot/human-resources/news/who-will-be-the-senior-engineers-of-2035-befe5208-d73c-49e9-97e5-350d88adcaf2/) — James Stanier draws on ideas from other industries to ask how future senior engineers get trained if junior work is automated (link found by search is a syndicated copy). (not read: fetch limit)
- Open Source Isn't Dead (Alex Schapiro) — Argues against going closed source as an AI security response, since attackers can work black-box at runtime. (not read: link not resolved)
- [Cal.com goes closed source: why](https://cal.com/blog/cal-com-goes-closed-source-why) — Cal.com's announcement, citing AI-powered vulnerability scanning of public code as the main reason. (not read: fetch limit)
- [Agents as scaffolding for recurring tasks](https://lethain.com/agents-as-scaffolding/) — Will Larson on starting automation with agents and gradually hardening it into deterministic code. (not read: fetch limit)

## Worth learning next

- Measure your own team's main-branch success rate and CI feedback time before and after adopting coding agents, rather than counting PRs.
- Take one recurring backend chore you have automated with an agent and move its deterministic steps into a script, leaving the agent only the judgement calls.

## Source

- Issue on the web: https://refactoring.fm/p/devex-floor-saving-the-day-and-weekly
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19da9b4519fb59e8)
