---
title: "Full Tutorial: Make Professional Launch Videos for Free with HyperFrames | Bin & Jake"
source: "Peter Yang (Behind the Craft)"
date: 2026-06-21
topic: llm-usage
tags: [claude-code, agent-skills, video-generation, llm-workflows]
link: "https://creatoreconomy.so/p/full-tutorial-make-professional-launch-videos-for-free-hyperframes-ai"
gmail_thread: "19eea7f8d49e942d"
---

## Summary

Peter Yang talks with Bin and Jake, who built HyperFrames, a free open-source tool that renders HTML into product launch videos. They install it as an agent skill, use its website-to-video skill to make a 30-second promo from any URL in one shot (it pulls the site's screenshots, copy, assets and brand look), and Jake walks through his five-step workflow for polished animated videos with Codex or Claude Code. The email cuts off before the detailed step write-ups; a dictation-tool sponsor slot is left out.

## Key takeaways

- Video as code: describing scenes in HTML and rendering them lets a coding agent produce and iterate on launch videos the way it edits a web page.
- Install with `npx skills add heygen-com/hyperframes`, then prompt "Use /website-to-video to turn <URL> into a 30s promo video" for a first draft.
- Jake's five steps: gather assets and write a frame.md (look and feel), write a storyboard.md with the scenes, reuse animations from earlier HyperFrames launches, generate and review static frames before animating, then build and polish in the Studio.
- Reviewing static frames before rendering motion catches layout and copy problems cheaply, the same plan-then-build idea as in code.

## Links

- [HyperFrames episode](https://creatoreconomy.so/p/full-tutorial-make-professional-launch-videos-for-free-hyperframes-ai) — The post with the video and the step-by-step write-up of the workflow. (not read: fetch limit)
- [HyperFrames repository](https://github.com/heygen-com/hyperframes) — The open-source tool and its agent skills for turning HTML into video. (not read: fetch limit)

## Packages and tools

- [HyperFrames](https://github.com/heygen-com/hyperframes) — Open-source HTML-to-video renderer with agent skills such as website-to-video. · area: frontend-ui
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent used to drive the video workflow. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, also used in the workflow. · area: ai-llm

## Worth learning next

- Writing spec files (frame.md, storyboard.md) that a coding agent can follow for non-code outputs.

## Source

- Issue on the web: https://creatoreconomy.so/p/full-tutorial-make-professional-launch-videos-for-free-hyperframes-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eea7f8d49e942d)
