---
title: "How I edited a 1-hour documentary with Python, FFmpeg, and 14 build scripts | DEV Digest"
source: "DEV Community"
date: 2026-12-28
topic: ai-engineering
tags: [ai-testing, token-costs, multimodal, observability, digest]
link: ""
gmail_thread: "1a2bcf94fe6cdd80"
---

## Summary

A light DEV Community digest. The two items worth a backend engineer's time are about AI systems: an experiment that planted seven bugs to see whether a QA agent would catch them behind passing tests, and a tracing story where an AI tutor answered everything correctly while two thirds of its tokens went on oversized images. The rest are a documentary edited with Python and FFmpeg build scripts instead of a timeline editor, a count of loading screens in a 2009 PS2 game, a novelty-certificate web app built with Node.js and HTML Canvas, the weekly wins thread and an essay on slowing down.

## Key takeaways

- Correct answers can hide waste: tracing a multimodal tutor showed about 67% of its tokens went on photographed textbook pages, so shrinking and cropping image inputs cut cost and latency without losing accuracy. Trace token use per input, not just per request.
- An AI QA agent found several bugs hidden behind a green test suite but gave different verdicts on the same clean codebase across runs; run such checks more than once and treat a single verdict as a signal, not a gate.
- Video editing can be a build pipeline: one script per section handling shot lists, timing and loudness normalisation, then a concat step that keeps loudness and subtitle timing consistent, which makes edits reproducible like code.

## Links

- How I edited a 1-hour documentary with Python, FFmpeg, and 14 build scripts — A video essay produced from modular Python scripts and FFmpeg commands per section, joined by an automated concat step that keeps loudness and subtitles in sync. (not read: from issue text; redirect-only link)
- I planted 7 bugs for my QA agent. Did it say INVALID? — Tests an AI QA agent against deliberately hidden code and test defects; it catches many, but its verdicts on identical clean code are inconsistent. (not read: from issue text; redirect-only link)
- I counted every loading screen in a 2009 PS2 game: 124 loads in under 5 hours — Measures that loading screens take nearly 9% of a playthrough of Hanuman: Boy Warrior. (not read: from issue text; redirect-only link)
- I Built a Government Department for Doing Absolutely Nothing. Yes, Seriously. — A joke web app issuing novelty certificates for things like procrastinating, built with Node.js and HTML Canvas. (not read: from issue text; redirect-only link)
- Pixels Are Tokens: My AI Tutor Got Every Answer Right, and Sentry Showed It Wasting 67% of Its Tokens — Uses Sentry tracing to show how unoptimised photos inflate token use in a multi-turn tutoring app, and how trimming inputs lowers cost and response time. (not read: from issue text; redirect-only link)
- What was your win this week!? — DEV's weekly thread for sharing wins, big or small. (not read: from issue text; redirect-only link)
- The Underrated Luxury of Having Time to Think. — Essay arguing that constant pressure in engineering breeds burnout and mistakes, and that deliberate slow thinking leads to better decisions. (not read: from issue text; redirect-only link)

## Packages and tools

- [FFmpeg](https://ffmpeg.org/) — Command-line audio and video toolkit, scripted from Python to cut, normalise and join the documentary. · area: cli-terminal
- [Sentry](https://sentry.io/) — Error and performance monitoring; its tracing exposed the tutor's token waste. · area: observability

## Worth learning next

- Per-request token accounting and tracing for LLM features (input type, tokens, latency) in a Node.js service.
- Image preprocessing (resize, crop, compress) before sending images to a multimodal model.
- Running LLM-based checks several times and voting, to handle non-deterministic verdicts.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2bcf94fe6cdd80)
