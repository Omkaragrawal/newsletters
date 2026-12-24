---
title: "How to use AI for your next job interview"
source: "Lenny's Newsletter"
date: 2026-02-24
topic: engineering-career
tags: [interviewing, claude-code, career-growth, ai-interview, agent-skills]
link: "https://www.lennysnewsletter.com/p/how-to-use-ai-in-your-next-job-interview"
gmail_thread: "19c8fe94f99e37af"
---

## Summary

Noam Segal interviewed 30+ job seekers and found the most successful ones had built their own AI systems to close the missing feedback loop in interviewing: transcript analysis, question prediction, story mining. Instead of a list of tips he packaged those techniques, plus coaching practice, into a free Claude Code project, the Interview Coach. The post walks through setup (download, rename SKILL.md to CLAUDE.md, run `kickoff`) and its commands: research, prep, analyze, stories, practice, mock, concerns, questions, hype, thankyou, negotiate, debrief and progress.

## Key takeaways

- The core problem is no feedback loop: companies don't say why they passed, so the fix is to record interviews (Granola, Zoom or Meet transcripts) and have the coach score what you actually said.
- `analyze` asks for your self-assessment first, then scores each answer 1-5 on substance, structure, relevance, credibility and differentiation, finds the main bottleneck and tracks the gap between your self-rating and its score across sessions.
- Build a story bank of at least 8 indexed stories, then drill rapid retrieval: 10 questions, 10 seconds each to name the story and opening line.
- `prep` produces a one-page brief with 7-10 predicted questions mapped to your stories, likely concerns about your background with one-line counters, and questions to ask; interviewer LinkedIn URLs (not just names) give per-interviewer intel cards.
- State lives in a `coaching_state.md` file the agent updates, so progress persists across sessions; a useful pattern for any long-running agent workflow.
- One engineer with eight years since his last interview prepared for a senior architect loop in two weeks using these AI workflows.

## Links

- [interview-coach-skill](https://github.com/noamseg/interview-coach-skill) — The Claude Code project: SKILL.md instructions that turn Claude into the interview coach described in the post. (not read: fetch limit)

## Packages and tools

- [interview-coach-skill](https://github.com/noamseg/interview-coach-skill) — Claude Code coaching project for interview prep, mocks, debriefs and negotiation. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Runs the coach from the Claude desktop app's Code tab. · area: ai-llm
- [Granola](https://www.granola.ai/) — Meeting recorder used to capture interview transcripts for analysis. · area: utilities

## Worth learning next

- Running the coach for senior backend and lead loops: system design stories, incident stories, leadership stories.
- Agent state files (like `coaching_state.md`) as a pattern for multi-session agent work.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-to-use-ai-in-your-next-job-interview
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c8fe94f99e37af)
