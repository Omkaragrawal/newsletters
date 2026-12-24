---
title: "This week on How I AI: Claude Code for product managers"
source: "Lenny's Newsletter (How I AI)"
date: 2026-01-19
topic: llm-usage
tags: [claude-code, context-engineering, claude-md, ai-workflow, writing]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-claude-code"
gmail_thread: "19bd7039fe31da10"
---

## Summary

How I AI episode in which Teresa Torres (author of Continuous Discovery Habits) shows Claude Code as her everyday productivity system: a markdown task manager, automated academic-research digests built with Python scripts, a library of small context files for "lazy prompting", and Claude as a reviewer of her writing against a personal style guide. The common thread is lowering friction and giving the model only the context a task needs.

## Key takeaways

- Split context into many small, focused files plus index files, and have the global CLAUDE.md point to them ("for business questions, use my business profile"), so the agent loads only what is relevant; too much irrelevant context makes it worse.
- End sessions by asking the agent what it learned that should be documented, so the context library grows on its own.
- Automate the tasks you value but never make time for (for example a scheduled search of new academic papers), not just the ones you already do.
- Use AI mainly as a reviewer: critique against your own style guide gives specific feedback instead of generic rewrites.
- For each task ask "automation or augmentation?": should the agent just do it, or help me do it?
- The agent doubles as search over your own notes, even when you misremember where or how something was written.

## Links

- [Teresa Torres's Claude Code system for task management, automated research and "lazy" prompting](https://www.chatprd.ai/how-i-ai/teresa-torres-claude-code-obsdian-task-management) — ChatPRD's written walkthrough of the whole episode. (not read: fetch limit)
- [How to automate academic research with Claude Code and Python scripts](https://www.chatprd.ai/how-i-ai/workflows/how-to-automate-academic-research-with-claude-code-and-python-scripts) — Step-by-step for the research digest workflow. (not read: fetch limit)
- [How to create a granular context library for "lazy prompting"](https://www.chatprd.ai/how-i-ai/workflows/how-to-create-a-granular-context-library-for-lazy-prompting-with-ai) — How the small context files and index files are organised. (not read: fetch limit)
- [How to build a personalized task manager with Claude Code and Markdown](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-a-personalized-task-manager-with-claude-code-and-markdown) — The markdown to-do system driven from the terminal. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Agent used as a general productivity system over markdown files. · area: ai-llm
- [Obsidian](https://obsidian.md) — Markdown notes app holding the tasks and context library. · area: utilities

## Worth learning next

- Structuring a repo's CLAUDE.md as an index that points to small topic files (architecture, conventions, runbooks).
- A scheduled script plus agent that digests new posts or papers on Kafka or Node.js internals.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-claude-code
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bd7039fe31da10)
