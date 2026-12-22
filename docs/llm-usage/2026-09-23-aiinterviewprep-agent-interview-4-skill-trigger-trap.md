---
title: "AI Agent Engineering Interview #4 - The Skill Trigger Trap"
source: "AI Interview Prep"
date: 2026-09-23
topic: llm-usage
tags: [agent-skills, agent-evals, progressive-disclosure, ai-interview]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-4"
gmail_thread: "1a0cd7a27ef9d1cb"
---

## Summary

An interview scenario: an agent ignores a skill that would obviously help and loads unrelated skills on other tasks. The post explains that with progressive disclosure the model sees only each skill's name and description when deciding whether to load it, so the description acts as a routing classifier, and it lays out how to debug triggering like a router.

## Key takeaways

- The SKILL.md body plays no part in the trigger decision; rewriting the instructions will not fix a skill that never loads. Fix the YAML description.
- Build a trigger eval per skill: prompts that should load it and near-miss prompts that should not, logging every skill-load tool call; ignored skills are false negatives (recall), misfires are false positives (precision).
- Hunt description collisions: overlapping descriptions ("code quality" vs "Python review") compete; add explicit "use when / don't use when" boundaries.
- Shrink the index: every skill's metadata is in context on every call and irrelevant skills can lower performance, so load skills conditionally by domain or repo.
- Triggering depends on the model, so evaluate the model x description pair; and keep "never triggered" separate from "triggered but misapplied" metrics.

## Links

- [AI Agent Engineering Interview #4 - The Skill Trigger Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-4) — The post itself (not read: from issue text).

## Worth learning next

- Write a small trigger-precision/recall test for the skills or rules your own coding agent uses.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-4
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0cd7a27ef9d1cb)
