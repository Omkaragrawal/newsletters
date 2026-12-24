---
title: "Build an /Exec-Review AI Skill to Stop Guessing What Your Leader Wants"
source: "Peter Yang (Behind the Craft)"
date: 2026-03-25
topic: llm-usage
tags: [agent-skills, claude-code, stakeholder-communication, feedback, prd]
link: "https://creatoreconomy.so/p/build-an-exec-review-ai-skill-to-stop-guessing-what-your-leader-wants"
gmail_thread: "19d2532b4df1c152"
---

## Summary

Peter Yang shows how to build an `/exec-review` skill for Claude Code that reviews a document in a specific leader's voice before the real meeting. The idea comes from a Meta VP of Product who encoded how he reviews docs so his PMs could get his feedback on demand. The skill works from a "leader profile", a text file with six sections, and you can keep one profile per reviewer (VP, CPO, CEO) and run a doc past all of them. The email has the method and the profile structure; the full `skill.md` and the example profile are cut off.

## Key takeaways

- A leader profile has six parts: 3-5 core principles, recurring feedback questions, a decision framework (what earns a yes versus pushback), communication style with real examples, a review checklist (structure, clarity, goals and metrics, risks), and verbatim past review comments to ground the voice.
- Typical exec feedback the skill reproduced: lead with current status and learnings, make the 2-3 decisions you need from the reviewer obvious up front, and state unknowns and risks explicitly. These make a good checklist for any design doc even without the skill.
- Build the profile from real source material such as meeting transcripts and past review comments, not from memory.
- Several profiles let you pre-review one doc against every stakeholder who will read it.

## Links

- [Build an /exec-review AI skill (full post)](https://creatoreconomy.so/p/build-an-exec-review-ai-skill-to-stop-guessing-what-your-leader-wants) — The web version with the complete `skill.md` and the example leader-review profile that the email cuts off. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Agentic coding tool whose skills mechanism hosts the `/exec-review` skill · area: ai-llm

## Worth learning next

- Write a reviewer profile for your own design docs (for example, how a CTO reviews a system design) and run drafts through it before sharing.
- Learn how Claude Code skills are structured (`SKILL.md`, supporting files, when they load) to package repeatable review workflows.

## Source

- Issue on the web: https://creatoreconomy.so/p/build-an-exec-review-ai-skill-to-stop-guessing-what-your-leader-wants
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d2532b4df1c152)
