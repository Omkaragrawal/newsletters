---
title: "Full Tutorial: Build Self-Improving Claude Skills in 20 Min (with Eval + Memory)"
source: "Peter Yang (Behind the Craft)"
date: 2026-06-03
topic: llm-usage
tags: [agent-skills, claude-code, evals, agent-memory, prompting]
link: "https://creatoreconomy.so/p/full-tutorial-build-self-improving-claude-skills-in-20-min"
gmail_thread: "19e8de93d4a43982"
---

## Summary

A step-by-step tutorial (with a companion video) for building a Claude skill that grades and improves its own output. Using an /edit-post skill as the example, Peter Yang builds a skill folder with a short skill.md, separate example files, an evals.md of pass/fail checks and a memory.md of lessons from past use. The key move is an eval loop where a second agent with a clean context grades the first agent's output and sends it back until every check passes. He closes with a "skill editor" skill that keeps all other skills short and free of AI-style filler.

## Key takeaways

- Keep skill.md to about a page and put examples and personal context in separate files; the agent loads only the example that fits, and the skill stays shareable without your private material.
- The agent decides whether to load a skill from its name and description alone, so write an explicit "Use when..." line in the description.
- Use pass/fail evals rather than 1-5 scores; models can't reliably tell a 3 from a 4.
- Run evals with a separate grader agent in a clean context window so it isn't biased by the writer's reasoning; loop until all checks pass (his example took five rounds).
- memory.md is a reverse-chronological log of lessons for feedback that doesn't fit a pass/fail check, and skill.md must reference both evals.md and memory.md.
- Skills written by AI drift toward bloat; a meta skill that edits skills (concision, no duplicate instructions, no filler phrasing) keeps the set healthy.

## Links

- [Claude Skills, Clearly Explained in 15 Minutes](https://creatoreconomy.so/p/how-to-use-claude-skills-to-write-better-and-avoid-ai-slop) — The author's earlier explainer that defines a skill as a folder of instructions the agent triggers per task; this tutorial builds on it. See the note [here](../llm-usage/2026-01-14-peteryang-claude-skills-clearly-explained.md). (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, used to generate and run the skill and its eval loop · area: ai-llm

## Worth learning next

- Writing pass/fail eval checklists for your own coding-agent skills (for example a code-review skill for a Node.js service) and running them with a separate grader agent.
- How skill descriptions are matched for automatic triggering, and testing that a skill fires when it should.

## Source

- Issue on the web: https://creatoreconomy.so/p/full-tutorial-build-self-improving-claude-skills-in-20-min
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e8de93d4a43982)
