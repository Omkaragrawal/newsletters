---
title: "The PM's Guide to AI Design that isn't Slop"
source: "Product Growth (Aakash Gupta)"
date: 2026-07-10
topic: llm-usage
tags: [codex, ai-design-tools, context-engineering, agent-skills, ai-slop, ai-pm]
link: "https://www.news.aakashg.com/p/pm-guide-ai-design"
gmail_thread: "19f48bbed3e5127b"
---

## Summary

A podcast episode and written guide with designer Meng To on producing UI designs with OpenAI's Codex that don't look generic. The setup has three parts: layered project context, skills (notably an open-source "taste" skill plus a Playwright skill for screenshots), and connectors (plugins for Figma and Slack, a browser for sites with no API). The workflow is plan first, build with the taste skill asking for several divergent options, then steer mid-run and iterate on the last 20% by hand.

## Key takeaways

- Context is a Goldilocks problem: too much undifferentiated context burns tokens before the real task, too little forces many iterations; keep one folder per project under a parent folder so shared context loads automatically.
- Use plan mode before building: Codex commits to a direction within seconds and rarely backtracks, so review its plan like a junior's spec.
- Screenshots are the highest-leverage context for UI work; capture every screen of a flow (for example from a simulator) so the agent can check the design end to end.
- A taste skill matters more than the model choice; ask for several divergent designs (soft, brutalist and so on) and compare.
- Default output to HTML for speed and control; use Figma only when a designer must keep iterating, and slides only when a slide file is the deliverable. Fewer tools means less context switching the agent can't do for you.
- Give the agent a way to see its own output (a Playwright screenshot skill) so it can iterate on the UI itself.

## Links

- [Episode on YouTube](https://youtu.be/tTTG1Nn-kkw) — The full 75-minute conversation, which also covers PM job security and moving from PM to founder. (not read: failed)
- [Episode transcript](https://www.aakashg.com/meng-to-podcast/) — Transcript of the episode. (not read: fetch limit)
- [The Ultimate Guide to ChatGPT Codex](https://www.news.aakashg.com/p/chatgpt-codex-guide) — Earlier guide to how the Codex harness works. (not read: fetch limit)
- [How to Use Codex Like an OpenAI PM](https://www.news.aakashg.com/p/codex-pm) — Earlier episode on PM use cases for Codex. (not read: fetch limit)
- [How to design like OpenAI and Figma](https://www.news.aakashg.com/p/ed-bayes-gui-seiz-podcast) — Earlier episode on design basics for PMs. (not read: fetch limit)
- [PM OS](https://www.news.aakashg.com/p/pm-os) — The author's folder-based context setup for PM work with AI agents. (not read: fetch limit)
- [Context engineering](https://www.news.aakashg.com/p/context-engineering) — Post on deciding what context to give an AI and what to leave out. (not read: fetch limit)
- [10 laws of Claude skills](https://www.news.aakashg.com/p/10-laws-claude-skills) — Post on writing skills as short instruction files. (not read: fetch limit)
- [Steal 6 of my Claude skills](https://www.news.aakashg.com/p/steal-6-of-my-claude-skills) — Example skills shared by the author. (not read: fetch limit)
- [Claude skills tutorial](https://www.news.aakashg.com/p/claude-skills-tutorial) — Step-by-step guide to building skills. (not read: fetch limit)
- [AI email drafts with MCP](https://www.news.aakashg.com/p/ai-draft-email-mcp) — Post used as the intro to MCP connectors. (not read: fetch limit)
- [ChatGPT Atlas episode](https://www.news.aakashg.com/p/naman-pandey-podcast) — Episode on OpenAI's browser, used here so Codex can operate websites without an API. (not read: fetch limit)
- [Codex Mobile](https://www.youtube.com/watch?v=4OiLljSo-hw) — Video on checking a desktop Codex run from the ChatGPT phone app. (not read: failed)
- [How to Design with AI](https://www.news.aakashg.com/p/xinran-ma-podcast) — Earlier full guide to AI design for PMs. (not read: fetch limit)
- [OpenAI's Codex is the Best Way to Use ChatGPT](https://www.news.aakashg.com/p/codex-pm-guide) — Newsletter arguing Codex is the more capable way to use ChatGPT. (not read: fetch limit)
- [How to build product strategy in the age of AI](https://www.news.aakashg.com/p/ai-product-strategy-2026) — Post on product strategy when AI changes build costs. (not read: fetch limit)
- [Prompt Library](https://www.news.aakashg.com/p/pm-prompt-library) — The author's collection of PM prompts. (not read: fetch limit)

## Packages and tools

- [taste-skill](https://github.com/Leonxlnx/taste-skill) — Open-source agent skill that pushes coding agents toward less generic frontend design. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, used here as a design harness with plan mode and mid-run steering. · area: ai-llm
- [Playwright](https://github.com/microsoft/playwright) — Browser automation, used as a skill so the agent screenshots and checks its own UI. · area: testing
- [ChatGPT Atlas](https://chatgpt.com/atlas) — OpenAI's browser that lets the agent use sites with no API. · area: ai-llm
- [Aura](https://aura.build) — Meng To's AI design tool. · area: frontend-ui
- [Design+Code](https://designcode.io) — Meng To's design and coding courses site. · area: frontend-ui

## Worth learning next

- Context engineering for coding agents: how to structure AGENTS.md or CLAUDE.md style files per project.
- Giving agents a feedback loop (screenshots, tests) so they can check their own work.

## Source

- Issue on the web: https://www.news.aakashg.com/p/pm-guide-ai-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f48bbed3e5127b)
