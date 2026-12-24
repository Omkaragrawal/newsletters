---
title: "claude skills 101"
source: "Staying Ahead"
date: 2026-01-20
topic: llm-usage
tags: [agent-skills, claude-code, prompting, ai-workflows]
link: "https://www.stayingahead.com/p/claude-skills-101"
gmail_thread: "19bdb8a431418947"
---

## Summary

A hands-on intro to Claude Skills: reusable instruction bundles that Claude loads and applies on its own, so you stop re-explaining the same rules in every chat. The author builds one skill with the built-in skill-creator (a cold-email scorer with an explicit points rubric) and one by hand (a "no slop" writing-style skill with a short skill.md and a resources/style-guide.md), then reports how often each triggers and how accurate the results are. It closes by contrasting Skills with Projects: Projects hold reference material, Skills control how it is used.

## Key takeaways

- Write the decision logic as explicit, numeric rules (for example subject line 30-50 characters = full points, value proposition in the first sentence = 25 points); the generated skill is only as good as the rubric you answer the skill-creator's questions with.
- Keep the skill file short (about 150 words in the author's tests) and put long material in a resources/ folder; longer skill files performed worse, and deviating from the expected folder structure made skills fail silently.
- Skills activate on trigger keywords; the author saw them fire about 40% of the time until adding a custom instruction telling Claude to always check for and apply a named or triggered skill, which raised it to about 95%.
- Measure a skill against known outcomes: the email scorer matched real response rates 80% of the time on 10 emails.
- Use Projects for context and Skills for behaviour together; either alone gave inconsistent results.

## Links

### CES 2026 roundup

- [At CES 2026, AI leaves the screen and enters the real world](https://www.scientificamerican.com/article/at-ces-2026-ai-leaves-the-screen-and-enters-the-real-world/) — CES 2026 overview: AI moving into physical devices and robots. (not read: fetch limit)
- [Samsung presents "Your Companion to AI Living" at The First Look, CES 2026](https://news.samsung.com/global/samsung-presents-your-companion-to-ai-living-at-the-first-look-during-ces-2026) — Samsung's AI home and device vision for 2026. (not read: fetch limit)
- [AMD and partners share their vision for "AI everywhere, for everyone" at CES 2026](https://ir.amd.com/news-events/press-releases/detail/1272/amd-and-its-partners-share-their-vision-for-ai-everywhere-for-everyone-at-ces-2026) — AMD's CES keynote announcements on AI hardware. (not read: fetch limit)

### Tools

- [northr.ai](https://northr.ai) — Adaptive planning tool that re-prioritises daily work as plans change. (not read: fetch limit)
- [Aident AI](https://www.producthunt.com/products/aident-ai) — Describe a workflow in plain English and it compiles a "Playbook" of scripts and prompts across 250+ connected tools. (not read: fetch limit)
- [Noodle Seed](https://noodleseed.com/) — No-code builder that turns a website into an app inside ChatGPT for browsing, booking and lead capture. (not read: fetch limit)

## Packages and tools

- [Claude Skills](https://github.com/anthropics/skills) — Folders of instructions and resources that Claude loads on demand; includes the skill-creator meta-skill. · area: ai-llm
- [northr.ai](https://northr.ai) — AI planning assistant for knowledge workers. · area: utilities
- [Aident AI](https://www.producthunt.com/products/aident-ai) — Natural-language workflow automation across many tools. · area: ai-llm
- [Noodle Seed](https://noodleseed.com/) — No-code ChatGPT app builder for websites. · area: ai-llm

## Worth learning next

- Write a skill for a repeated engineering task (code review checklist, API design rules, incident summary format) and test its trigger rate.
- How skills, CLAUDE.md and project context differ in Claude Code, and when to use each.

## Source

- Issue on the web: https://www.stayingahead.com/p/claude-skills-101
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bdb8a431418947)
