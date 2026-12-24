---
title: "Taming the Genie: \"Like Kent Beck\""
source: "Software Design: Tidy First?"
date: 2026-01-20
topic: llm-usage
tags: [ai-coding, prompting, design-patterns, tdd, bitter-lesson]
link: "https://tidyfirst.substack.com/p/taming-the-genie-like-kent-beck"
gmail_thread: "19bdbd7976839ae1"
---

## Summary

Kent Beck tests a popular prompting tip, appending "code like Kent Beck" to a coding prompt, with a small controlled experiment: having a coding agent build a Rope string data structure. A 2x2 design (control, persona only, architectural constraint only, both) shows the persona changes small habits such as naming and test style, while only an explicit design constraint ("use the Composite pattern, small specialised classes") changes the architecture. He ends by applying Sutton's Bitter Lesson to his own effort to encode his style, proposing instead to let many agents attempt features with different amounts of tidying and select the cheapest successful ones.

## Key takeaways

- Persona prompts drive micro-behaviour (better names, modular isolated unit tests in TDD style) but not structure; the persona-only run still built a plain binary tree.
- State the design you want explicitly: the Composite constraint reliably produced separate Substring and Concatenation classes, and the combined prompt gave both the right architecture and the right testing habits.
- Run prompt tips as experiments with a control group; cheap agent runs make A/B testing your own prompts almost free.
- A Rope turns a middle-of-string delete from O(n) shifting into constant-time allocation of a few substring and concatenation nodes, at the cost of navigation proportional to the number of edits (compress periodically).
- Watch for truncation: the verbose control run hit the output token limit and produced syntax errors until the limit was raised.
- Instead of hand-encoding style (the Bitter Lesson mistake), select development strategies by outcome: many agents try a feature with different tidying choices, keep the ones that succeed at the lowest cost (a "design contest").

## Links

- [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) — Rich Sutton's essay arguing that 70 years of AI research show general methods that scale with computation beat approaches built on encoded human knowledge. (not read: fetch limit)

## Worth learning next

- Composite and Null Object patterns, and how to phrase design constraints for a coding agent.
- Ropes, piece tables and gap buffers as editor data structures.
- Setting up small prompt A/B experiments for your team's agent instructions (CLAUDE.md or AGENTS.md).

## Source

- Issue on the web: https://tidyfirst.substack.com/p/taming-the-genie-like-kent-beck
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bdbd7976839ae1)
