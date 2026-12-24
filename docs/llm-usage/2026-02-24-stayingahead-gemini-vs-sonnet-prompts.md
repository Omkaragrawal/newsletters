---
title: "[PROMPT] gemini vs sonnet"
source: "Staying Ahead"
date: 2026-02-24
topic: llm-usage
tags: [model-selection, gemini, claude, prompting, ai-tools]
link: "https://www.stayingahead.com/p/prompt-gemini-vs-sonnet"
gmail_thread: "19c8f928659ca59d"
---

## Summary

A head-to-head of Gemini 3.1 Pro and Claude Sonnet 4.6 on five prompts: a one-minute stand-up set, a luxury landing page, a multi-step animated SVG rocket, a brutal UX critique of the IRCTC homepage from a screenshot, and a "UPI Wrapped" year-in-review design. Final score: Sonnet 2, Gemini 1, two ties. The author's reading is that Gemini behaves like an engineer and Sonnet like a creative, and he adds Gemini for animations and complex components that must keep working.

## Key takeaways

- Ambition can break output: on the SVG task Sonnet wrote more sophisticated code (layered flames, glow filters, particles) but the rocket flew off screen and never came back, while Gemini's simpler version kept working and improved each round.
- The same critique prompt gave different kinds of answers: Gemini gave structural redesign advice for the whole page, Sonnet gave field-level issues that read like bug tickets. Ask for the kind of review you want.
- For data storytelling (the Wrapped task) Sonnet used percentages and ranked context, Gemini listed raw amounts; narrative framing made the data feel like a story.
- Practical routing: pick a model per task type (creative and copy-heavy vs. things that must render and keep running) instead of a single default.

## Links

- [All prompts used in the tests](https://docs.google.com/document/d/1IXwX6nFF771h9ruLkvfHoHEbAZEq_0itpbOI2AUOvD0/edit) — Google Doc with the five full prompts so you can rerun the comparison. (not read: fetch limit)

## Packages and tools

- [Wideframe](https://wideframe.com/) — Agent for video work outside the editor: organising footage, searching clips, rough cuts for Premiere Pro and DaVinci Resolve. · area: ai-llm
- [Cozmo AI](https://hellocozmo.ai/) — Multimodal "AI employees" for banks, insurers and lenders that handle calls and documents and update core systems. · area: ai-llm
- [Fern](https://ishikilabs.ai/) — Real-time meeting assistant with an invisible copilot mode and a speaking participant mode. · area: ai-llm

## Worth learning next

- Writing your own comparison harness: same prompt, several models, a short rubric, saved outputs.
- Iterative prompting for front-end output: ask for working code first, then layer effects, and check rendering each round.

## Source

- Issue on the web: https://www.stayingahead.com/p/prompt-gemini-vs-sonnet
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c8f928659ca59d)
