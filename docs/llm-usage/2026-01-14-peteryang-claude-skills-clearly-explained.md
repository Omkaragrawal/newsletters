---
title: "Claude Skills, Clearly Explained in 15 Minutes"
source: "Peter Yang (Behind the Craft)"
date: 2026-01-14
topic: llm-usage
tags: [agent-skills, claude-code, prompting, technical-writing]
link: "https://creatoreconomy.so/p/how-to-use-claude-skills-to-write-better-and-avoid-ai-slop"
gmail_thread: "19bbd43d35526bcf"
---

## Summary

A tutorial (video plus written guide) on building a Claude Skill that improves your writing and avoids "AI slop". A skill is a folder of instructions the model can trigger from any conversation: a required SKILL.md whose description tells the model when to use it, optional reference files such as templates, and optional scripts it can run. The post contrasts Skills (instructions that follow you everywhere) with Projects (materials for one work stream), notes that automatic triggering is still unreliable, and builds a writing-style skill plus a strategy-doc template. The step-by-step prompt and the triggering hack sit behind the paywall in the written version; the video covers them.

## Key takeaways

- The skill's description is what the model uses to decide when to load it, so write it as a precise "use this when..." trigger.
- Structure: SKILL.md (required instructions), reference files pulled in only when needed (templates), and scripts the model can execute to apply the skill.
- Use Projects for a work stream's documents and Skills for reusable behaviour across all conversations.
- A writing skill can ban AI tells explicitly: filler phrases ("it's worth noting", "importantly"), words (delve, foster, underscore) and patterns ("not only X but also Y", too many em dashes).
- Automatic skill triggering was unreliable at the time, so plan to invoke a skill explicitly when it matters.

## Links

- [Claude Skills tutorial video](https://www.youtube.com/watch?v=loz60mALXxA) — The 15-minute walkthrough: what skills are, skills vs projects, building the writing-style skill, the triggering hack and a strategy-doc template (not read: failed).
- [The secret to effective written communication](https://creatoreconomy.so/p/the-secret-to-effective-written-communication) — Writing should be simple, short and specific: lead with the main point, at most three supporting arguments, concrete numbers and no hedging words.

## Packages and tools

- [Agent Skills](https://agentskills.io/home) — Open format behind Claude Skills: folders of instructions, references and scripts that Claude loads when a task matches the skill's description · area: ai-llm

## Worth learning next

- Writing a skill for your own repo conventions (API error format, logging, test layout) so coding agents apply them without re-prompting.
- Progressive disclosure in skills: keeping SKILL.md short and moving detail into reference files.

## Source

- Issue on the web: https://creatoreconomy.so/p/how-to-use-claude-skills-to-write-better-and-avoid-ai-slop
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bbd43d35526bcf)
