---
title: "Professional Grade AI-Assisted Coding: Context Is Everything with BMAD and Spec Kit"
source: "CODE Magazine"
date: 2026-08-12
topic: llm-usage
tags: [context-engineering, spec-driven-development, claude-code, claude-md, sub-agents]
link: "https://www.codemag.com/Article/268061/Professional-Grade-AI-Assisted-Coding-Context-Is-Everything-with-BMAD-and-Spec-Kit"
gmail_thread: "19ff368a7347a7d0"
---

## Summary

A CODE Magazine article by Bill Catlan on moving from vibe coding to context engineering. Its core point is that a chat session loses provenance (the decisions, constraints and framework choices behind the code) when it is cleared, so the code cannot later be revised, reviewed or regenerated consistently. It walks through context primitives (selection, compaction, ordering, isolation), scoping with layered CLAUDE.md files, and then compares two methodologies that keep provenance in files: BMAD, a multi-agent role-play method, and GitHub's Spec Kit, a lean single-agent, command-driven method. Both are used to build the same small Pong game. The mail also carried a promo for free API World passes, which is left out.

## Key takeaways

- Treat the decisions behind generated code as an artifact: keep a cascade of files (global rules, then requirements, then plan, then tasks) where higher files constrain lower ones, so anyone can restore the context and the model is constrained when it regenerates code.
- Four context primitives: select only relevant files, compact long histories into decisions, order rules first and task material last to use the model's positional bias, and isolate work in sub-agents (planner, tester).
- In Claude Code, put directory-specific rules in nested CLAUDE.md files, and record any scope you set with a CLI flag in CLAUDE.md too, because the flag is not kept. Run from the git root so the session keeps full git context.
- BMAD: persona agents (analyst, PM, UX, architect, developer, test architect), a "party mode" that asks several agents to weigh a decision, and artifacts architecture.md, brief.md/prd.md, epics.md and per-story files. Thorough but slow to set up (the author's game design workflow took about 8 hours).
- Spec Kit: five slash-command phases, constitution, specify, plan, tasks, implement, saving constitution.md, spec.md, plan.md and tasks.md; each feature gets its own git branch. Most work loops through specify, plan, tasks; it suits brownfield code well.
- Hand-edit only the top-level files (architecture or constitution, PRD or spec) and let the AI regenerate plans and tasks.
- Check your AI tool's data-sharing settings deliberately; for enterprise privacy the author points to Amazon Bedrock, where prompts and completions are not shared with model providers.

## Links

- [Professional Grade AI-Assisted Coding: Context Is Everything with BMAD and Spec Kit](https://www.codemag.com/Article/268061/Professional-Grade-AI-Assisted-Coding-Context-Is-Everything-with-BMAD-and-Spec-Kit) — The full article: vibe coding's provenance problem, context primitives, CLAUDE.md scoping, BMAD agents and party mode, Spec Kit's five phases, a side-by-side comparison table and recommendations on when to use each.
- [BMAD Method documentation](https://docs.bmad-method.org/) — BMad adds a set of skills to coding assistants such as Claude Code, Codex and Cursor, coordinated by a chief-of-staff agent, to plan an idea and then build it; it installs from the bmad-method npm package.
- [GitHub Spec Kit](https://github.github.com/spec-kit/) — Toolkit that gives a coding agent structured processes (spec-driven development, bug fixing, idea assessment); installed with `uv tool install specify-cli` and set up with `specify init`.
- [bmad-pong](https://github.com/billcat-codemag/bmad-pong) — The author's Pong game built with BMAD, with its planning and implementation artifacts. (not read: fetch limit)
- [speckit-pong](https://github.com/billcat-codemag/speckit-pong) — The same game extended with Spec Kit, adding a match-end leaderboard to brownfield code. (not read: fetch limit)
- [Remote Debugging Using Mounted Code](https://www.codemag.com/Article/264061/Remote-Debugging-Using-Mounted-Code) — Earlier CODE article on mounting remote file systems (web hosts, EC2, Docker containers) as local Windows drives with rclone and WinFsp so local IDEs and AI tools can edit and debug remote code.
- [Amazon Bedrock data protection](https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html) — AWS's page on Bedrock data protection: shared responsibility, TLS 1.2+ in transit, and model providers have no access to customer prompts, completions or logs.

## Packages and tools

- [bmad-method](https://www.npmjs.com/package/bmad-method) — BMAD Method: agent personas and workflow skills for spec-driven, multi-agent AI development · area: ai-llm
- [Spec Kit](https://github.com/github/spec-kit) — GitHub's spec-driven development toolkit and `specify` CLI (constitution, spec, plan, tasks, implement) · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's CLI coding agent; reads layered CLAUDE.md files for scoped rules · area: ai-llm
- [Amazon Bedrock](https://aws.amazon.com/bedrock/) — AWS managed access to foundation models with IAM and PrivateLink controls · area: ai-llm

## Worth learning next

- Try Spec Kit on one feature of an existing Node.js service: write a constitution, then specify, plan and tasks, and compare the result with a plain prompt.
- Set up nested CLAUDE.md files per package in a monorepo (API, workers, infra) and see how scoped rules change output.
- Read more on context engineering: compaction, ordering for positional bias, and sub-agent isolation.

## Source

- Issue on the web: https://www.codemag.com/Article/268061/Professional-Grade-AI-Assisted-Coding-Context-Is-Everything-with-BMAD-and-Spec-Kit
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ff368a7347a7d0)
