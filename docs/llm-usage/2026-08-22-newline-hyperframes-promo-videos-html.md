---
title: "Members-only HyperFrames session, open for 24 hours"
source: "newline (fullstack.io)"
date: 2026-08-22
topic: llm-usage
tags: [video-generation, coding-agents, determinism, agent-skills]
link: ""
gmail_thread: "1a0266c546da7edc"
---

## Summary

A newline mail that promotes a recorded AI Lab session, but first explains HeyGen's open-source HyperFrames tool for making promo videos as code. A video becomes one HTML file where every element declares when it appears and for how long; it lives in the repo, changes show in diffs, and rendering is a single local command. The renderer screenshots the page frame by frame (30 fps) and ffmpeg assembles the MP4, which is why the page must be fully deterministic, and why coding agents can write these files from a description.

## Key takeaways

- Treat launch videos like code: one HTML file per video, versioned and diffable, rendered by a free local command, instead of hours in an editor or paying someone each time the headline changes.
- Frame-by-frame rendering means every frame is captured independently, so anything non-deterministic (clocks, random numbers) is banned and the linter refuses to render if it finds one; that same predictability is what lets an agent author the file reliably.
- HyperFrames ships about 20 instruction files that Claude Code and other agents read, plus 373 ready scenes, so you mostly describe what you want and the agent writes it.
- Uses: subtitle, overlay or trim an existing recording (cut by deleting sentences from its transcript), turn a website into a short ad with real pages and colours, animate a logo or chart from an idea, or build a click-through deck that stays a web page.
- Making the headline a template field lets one file render a personalised video per name in a list.
- Compared with Remotion (React to video since 2021), the difference is the strict determinism rule; HyperFrames was open-sourced under Apache-2.0 in March 2026 and passed about 42K GitHub stars in five months.

## Packages and tools

- [HyperFrames](https://github.com/heygen-com/hyperframes) — HeyGen's Apache-2.0 HTML-to-video renderer; deterministic pages, lint for non-determinism, agent instruction files and 373 bundled scenes. · area: frontend-ui
- [Remotion](https://www.remotion.dev/) — Framework for making videos programmatically with React, the older alternative. · area: frontend-ui
- [FFmpeg](https://ffmpeg.org/) — Assembles HyperFrames' rendered frames into an MP4. · area: utilities

## Worth learning next

- Designing deterministic, agent-friendly file formats (lintable rules, no hidden state) for anything you want agents to generate reliably.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0266c546da7edc)
