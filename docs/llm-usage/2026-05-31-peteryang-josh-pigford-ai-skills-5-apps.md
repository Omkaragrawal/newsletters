---
title: "The Exact AI Skills This Solo Founder Uses to Build 5 Apps at Once | Josh Pigford"
source: "Peter Yang (Behind the Craft)"
date: 2026-05-31
topic: llm-usage
tags: [agent-skills, claude-code, ai-code-review, solo-founder, podcast]
link: "https://creatoreconomy.so/p/the-exact-ai-skills-this-solo-founder-uses-josh-pigford"
gmail_thread: "19e7e5ae5159bb7f"
---

## Summary

Peter Yang interviews Josh Pigford, a solo builder for 25 years who sold his last startup for $4M and now runs five products alone with coding agents. Josh walks through his custom skill stack: a four-step `/build` skill (research, plan, track, implement), an `/adversarial-code-review` skill that has GPT review code Opus wrote, a `/learnings` skill that makes the agent update its own CLAUDE.md, and a `/but-for-real` skill that pushes the agent to re-check its work before pushing. The episode also covers designing websites that don't look AI-generated and advice for non-technical builders. The email cuts off after the second of ten takeaways (the rest is in the paid section).

## Key takeaways

- A "check again, seriously" pass pays off: Josh's `/but-for-real` skill surfaces at least 3 to 5 more bugs the agent missed each time he runs it before a push.
- Cross-model review: have a different model (GPT) review code written by Opus, so the reviewer does not share the author's blind spots.
- Make the agent learn: a `/learnings` skill writes lessons from each session into CLAUDE.md so the same mistakes are not repeated.
- Structure big work as research, plan, track, implement inside one `/build` skill rather than ad-hoc prompts.
- Ship early anyway: launching still feels terrifying after 25 years, but months of building before anyone uses it is the bigger risk.

## Links

- [Behind the Craft skills library](https://behindthecraft.com) — Peter Yang's library of copyable agent skills, where the full `/but-for-real` skill is posted. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent Josh builds with; skills and CLAUDE.md carry his workflow. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, used as the second-opinion reviewer in the adversarial review skill. · area: ai-llm

## Worth learning next

- Write a review skill that calls a second model on your diff before merge and compare the bugs it finds.
- Add a lessons file that the agent appends to after each session and check whether repeat mistakes drop.

## Source

- Issue on the web: https://creatoreconomy.so/p/the-exact-ai-skills-this-solo-founder-uses-josh-pigford
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e7e5ae5159bb7f)
