---
title: "Build Beautiful Slides with Claude Code in 12 Minutes (12 Formats + 3 Templates)"
source: "Peter Yang (Behind the Craft)"
date: 2026-05-27
topic: llm-usage
tags: [claude-code, agent-skills, ai-workflow, html-slides]
link: "https://creatoreconomy.so/p/build-beautiful-slides-with-claude-code-in-12-min"
gmail_thread: "19e69c8418c26ac9"
---

## Summary

Peter Yang shows a Claude Code `/slides` skill that turns a rough outline into an animated, single-file HTML deck. He explains why HTML beats PowerPoint for AI-made decks, what the 12 slide formats and 3 visual templates are, and the six steps the skill follows, including a screenshot-based visual QA loop. The closing lesson: build the system once, then reuse it every time.

## Key takeaways

- HTML is a better target than PowerPoint for AI-generated decks: drafts in minutes, live charts via Chart.js, automatic image sizing, subtle motion, and a single file with no dependencies.
- The skill's six steps: read `skill.md` and `styles.md`, ask the user clarifying questions, research online, generate one HTML file, run a visual QA loop (screenshot each slide and fix layout), deliver a browser-presentable deck.
- Keep style rules and layouts in a separate `styles.md` with named formats (cover, agenda, two-column, stat grid, bento, comparison, timeline, chart...) and a few themes, so output is consistent.
- A screenshot-and-fix loop is what turns "AI made a slide" into "the slide looks right".
- Building the skill took longer than one deck by hand; the payoff comes on every deck after. Apply the same to any workflow you repeat.

## Links

- [Build Beautiful Slides with Claude Code in 12 Minutes](https://creatoreconomy.so/p/build-beautiful-slides-with-claude-code-in-12-min) — The post with the embedded video tutorial and timestamps; the email's video links were tracking redirects (not read: fetch limit).

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Runs the `/slides` skill · area: ai-llm
- [chart.js](https://www.npmjs.com/package/chart.js) — Used for live, interactive charts inside the HTML slides · area: frontend-ui

## Worth learning next

- Writing Claude Code skills with a separate style or rules file and a self-check loop (screenshots, tests) before delivering.
- Use the same pattern for design docs or architecture diagrams you produce often.

## Source

- Issue on the web: https://creatoreconomy.so/p/build-beautiful-slides-with-claude-code-in-12-min
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e69c8418c26ac9)
