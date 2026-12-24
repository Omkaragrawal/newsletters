---
title: "How to Build an AI Advisor to Help You Achieve Your Life and Career Goals (Full Tutorial)"
source: "Behind the Craft (Peter Yang)"
date: 2026-06-17
topic: llm-usage
tags: [agent-skills, personal-os, claude-code, context-engineering, decision-making]
link: "https://creatoreconomy.so/p/how-to-build-an-ai-advisor-to-achieve-your-life-career-goals"
gmail_thread: "19ed5eae84d95a4b"
---

## Summary

Peter Yang shows how he turned Claude Code or Codex into a personal advisor for big life and career decisions, which he leaned on for months before leaving his job. The whole setup is a folder of four markdown files: `SKILL.md` (how the advisor behaves), `plan.md` (goals, principles, energy, business and family context), `learnings.md` (dated memory from past conversations) and `eval.md` (a checklist the model runs before giving advice). The free part of the post gives the full `SKILL.md`; the plan, learnings and eval details are for paid subscribers. There is also a 13-minute video tutorial.

## Key takeaways

- Split the skill from the context: `SKILL.md` holds only the role, which files to read and how to advise; personal facts live in a separate `plan.md`, so the behaviour can be reused and the context updated on its own.
- His advising rules are a good generic prompt: reflect back what you see, separate facts from assumptions, give 2-3 concrete suggestions, look for links across work, money, energy and family, push back on real holes, stay concise.
- Memory is explicit: after a meaningful conversation (a decision, a new constraint, a changed view) the advisor drafts a short dated entry for `learnings.md`, newest at the top, so it improves over time without opaque memory features.
- An `eval.md` checklist the model checks before answering is a cheap way to raise answer quality for one recurring task.
- The same four-file pattern (behaviour, context, memory, self-check) works for any repeated advisory task, such as interview prep or architecture reviews.

## Links

- [How to Build an AI Advisor (full post)](https://creatoreconomy.so/p/how-to-build-an-ai-advisor-to-achieve-your-life-career-goals) — The tutorial with the full `SKILL.md`; the `plan.md` structure, `learnings.md` examples and `eval.md` checklist sit behind the paywall (not read: fetch limit).
- Video tutorial (YouTube) — A 13-minute walkthrough of the /advisor skill: why he built it, each of the four files, and a demo using Anthropic's Fable model for deeper advice (not read: failed; only a tracking link in the email).
- Video on leaving his job to bet on himself — The decision the advisor helped him think through over three months (not read: failed; only a tracking link in the email).

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, used here to run the /advisor skill. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, the other runtime he suggests for the skill. · area: ai-llm

## Worth learning next

- How Claude Code skills load (frontmatter `description` as the trigger) and how to keep context files small enough to read on every call.
- Designing explicit, file-based memory for agents versus built-in memory features.

## Source

- Issue on the web: https://creatoreconomy.so/p/how-to-build-an-ai-advisor-to-achieve-your-life-career-goals
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ed5eae84d95a4b)
