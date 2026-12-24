---
title: "Full Tutorial: Build a Beautiful Mobile App with Claude Code and Pencil in 16 Minutes"
source: "Peter Yang (Behind the Craft)"
date: 2026-04-01
topic: llm-usage
tags: [claude-code, ai-prototyping, prompting, spec-driven-development, mobile]
link: "https://creatoreconomy.so/p/full-tutorial-build-a-beautiful-mobile-fitness-app-with-claude-code"
gmail_thread: "19d4962595f845e7"
---

## Summary

A video plus written walkthrough of building a workout-tracking iOS app in three steps: work out the requirements with Claude, design the screens in Pencil (an agent-driven design canvas), then build the app with Claude Code, ending with how to get it onto the App Store. The app has three screens: create workouts (exercise, sets, reps), track a live session by tapping off sets, and a calendar with per-exercise progress charts. The free part covers the requirements step in detail; the design and build prompts continue behind the paywall and in the video.

## Key takeaways

- When drafting a spec with an LLM, end the prompt with "if you have any questions, ask them in a numbered list": the model then interviews you (rest timer? automatic deload?) and the spec gets sharper before any code exists.
- Once the spec settles, ask the model to split it into design requirements and technical requirements, and keep the design part loose so a dedicated design tool has room to make choices.
- Use each tool for what it is best at: the chat model for requirements, a design tool for screens, the coding agent for implementation.
- Keep scope small on purpose: say no to features the model proposes (like automatic deload) to keep the first version simple.

## Links

- [Tutorial video and written guide](https://creatoreconomy.so/p/full-tutorial-build-a-beautiful-mobile-fitness-app-with-claude-code) — 16-minute walkthrough with timestamps: requirements with Claude (2:01), designs with Pencil (6:11), building with Claude Code (8:56), App Store submission (14:21) and a recap; the written prompts past step 2 are paid. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://code.claude.com/docs/en/overview) — Anthropic's coding agent, used to build the app from the technical spec and designs · area: ai-llm
- [Pencil](https://www.pencil.dev) — Agent-driven design canvas that works with coding agents over MCP; used to design the mobile screens · area: frontend-ui
- [Claude](https://claude.ai) — Chat model used to draft and refine the requirements · area: ai-llm

## Worth learning next

- Use the "ask me questions in a numbered list" pattern when drafting design docs or API specs for backend features with an LLM.
- Split specs into a behavioural/technical part and a looser presentation part before handing them to agents.

## Source

- Issue on the web: https://creatoreconomy.so/p/full-tutorial-build-a-beautiful-mobile-fitness-app-with-claude-code
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d4962595f845e7)
