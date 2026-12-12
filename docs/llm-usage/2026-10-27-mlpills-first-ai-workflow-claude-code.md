---
title: "Issue #146 - Build Your First AI Workflow with Claude Code"
source: "Machine Learning Pills"
date: 2026-10-27
topic: llm-usage
tags: [claude-code, workflows, context-engineering, prompting]
link: "https://mlpills.substack.com/p/issue-146-build-your-first-ai-workflow"
gmail_thread: "1a17d1ae0a92f10e"
---

## Summary

A practical guide to turning a recurring AI-assisted task into a repeatable Claude Code workflow instead of re-explaining the same preferences every week. It builds a small project folder with a project-wide `CLAUDE.md`, input files, a written workflow procedure with explicit "done when" criteria, and an outputs folder, using a research-brief example. The point is to make the process inspectable and improvable after each run, while still keeping human review. The email cuts off as it starts running the workflow.

## Key takeaways

- Layout: `CLAUDE.md` (project-wide rules), `inputs/` (audience, source notes), `workflows/<task>.md` (the procedure), `outputs/` (drafts and source lists). Folder names are conventions only; nothing runs automatically, you ask Claude to read the workflow file.
- Test for `CLAUDE.md` content: "would this apply to most tasks in this project?" Task-specific details belong in the workflow file, or the project file bloats.
- A workflow file should state goal, inputs, numbered steps, output shape, a checkable "Done when" list, and an "If blocked" section (say what is missing; never pretend to have checked sources it couldn't access).
- Build in a plan-approval gate: propose an outline and wait before drafting.
- Prefer verifiable criteria ("label invented examples", "every key claim has a source") over vague ones ("write a good explanation").
- Evidence rules worth reusing: separate sourced facts from interpretation, never invent citations or numbers, keep drafts separate from approved files and ask before overwriting.

## Links

- [Claude Code workflow video](https://www.youtube.com/watch?v=ymjt2hXvBwg) — The visual walkthrough embedded at the top of the issue that builds the research-brief workflow step by step. (not read: failed)
- [How Claude remembers your project](https://code.claude.com/docs/en/memory) — Claude Code's documentation on persistent instructions: CLAUDE.md (or AGENTS.md) files you write at project, user or organisation scope, path-scoped rules in .claude/rules/, and auto memory that Claude writes itself from your corrections, plus troubleshooting when instructions are ignored.

## Packages and tools

- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's agentic coding CLI, started with `claude` in the project folder; it reads CLAUDE.md and the workflow files the issue sets up. · area: ai-llm

## Worth learning next

- Applying the same workflow-file pattern to engineering chores (release notes, incident write-ups, dependency upgrade PRs) in a Node.js repo.
- Claude Code skills and slash commands as the next step beyond a plain workflow markdown file.

## Source

- Issue on the web: https://mlpills.substack.com/p/issue-146-build-your-first-ai-workflow
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17d1ae0a92f10e)
