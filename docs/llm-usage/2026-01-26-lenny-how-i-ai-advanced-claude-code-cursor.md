---
title: "This week on How I AI: Advanced Claude Code and Cursor techniques for power users"
source: "Lenny's Newsletter (How I AI)"
date: 2026-01-26
topic: llm-usage
tags: [claude-code, context-engineering, hooks, prototyping, coding-agents]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-advanced-claude"
gmail_thread: "19bfb0f916f44b0c"
---

## Summary

The weekly How I AI episode with John Lindquist, co-founder of egghead.io, on a senior-level way to work with Claude Code and Cursor. His core claim is that rich context beats clever prompting: he keeps Mermaid diagrams of the app's flows in Markdown and preloads them into the agent's system prompt so it doesn't have to explore the codebase. He also uses stop hooks to typecheck, lint and commit automatically, shell aliases for common agent commands, planning mode to curb drift, and disposable prototypes as a way of thinking. Sponsor slots are left out.

## Key takeaways

- Preload architecture instead of letting the agent explore: keep Mermaid diagrams in `memory/ai/diagrams/` and start sessions with `claude --append-system-prompt "$(cat memory/ai/diagrams/authentication*.md)"`; it costs tokens up front but answers come faster and more accurately with fewer file reads.
- A Stop hook turns the agent's "done" into a quality gate: register a project hook (his runs `bun run claude-hooks/index.ts`) that runs typecheck, lint or tests for the files that changed, returns failures as structured output for the agent to fix, caps retries, and commits only the task's files once checks pass.
- Wrap repeated agent invocations in short shell aliases (he uses ones like `cdi` to load diagrams), keep dangerous permission-bypass flags out of everyday aliases, and promote stable multi-step tasks into small CLIs with a dry-run mode and credentials from the environment.
- "This is the era of the file type": formats that are awkward for humans, like Mermaid, can be the best way to compress a system for a model.
- Use planning mode for anything beyond a small edit; making the agent plan first sharply reduces it drifting off in unintended directions.
- Build every idea: dictate a brain dump into the terminal, let the agent make a first version, then refine; iterating on something beats starting from nothing.

## Links

- [Beyond Vibe Coding: Advanced AI Engineering with John Lindquist](https://www.chatprd.ai/how-i-ai/advanced-ai-engineering-claude-code-john-lindquist) — Written walkthrough of the episode: preloading Mermaid diagrams with append-system-prompt, Zsh aliases such as `h`, `x` and `cdi`, small CLIs for repeatable tasks, and a stop hook in `settings.local.json` that typechecks, feeds errors back and commits when clean.
- [Automate Code Quality and Fixes with AI Stop Hooks](https://www.chatprd.ai/how-i-ai/workflows/automate-code-quality-and-fixes-with-ai-stop-hooks) — Step-by-step Stop hook: the script reads session input, picks checks (typecheck, lint, tests, format) from the changed files, returns one JSON result of failures, limits retries and commits only task-owned files after passing.
- [Automate Repetitive AI Commands with Custom Shell Aliases and CLIs](https://www.chatprd.ai/how-i-ai/workflows/automate-repetitive-ai-commands-with-custom-shell-aliases-and-clis) — How to turn frequent agent commands into low-risk aliases and graduate a stable multi-step job into a small CLI that asks only for key inputs, shows model and output path first and saves reproducible output.
- [Improve AI Code Awareness with Mermaid Diagram Context](https://www.chatprd.ai/how-i-ai/workflows/improve-ai-code-awareness-with-mermaid-diagram-context) — Shows loading only the relevant diagram files for a task through `--append-system-prompt` so the agent starts with the architecture in context.

## Packages and tools

- [Claude Code](https://code.claude.com) — Anthropic's terminal coding agent; the episode uses its append-system-prompt option, Stop hooks and planning mode. · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor with a planning mode, used alongside Claude Code. · area: ai-llm
- [Mermaid](https://github.com/mermaid-js/mermaid) — Text-based diagram syntax for flowcharts and sequence diagrams, used here as compact architecture context for agents. · area: utilities
- [Bun](https://bun.sh/) — JavaScript runtime used to run the stop-hook script. · area: runtime

## Worth learning next

- Add a Stop hook to a Node.js repo that runs `tsc --noEmit` and the linter on changed files and returns errors to the agent before it can finish.
- Write Mermaid sequence diagrams for one backend flow (for example a webhook pipeline) and compare agent answers with and without them preloaded.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-advanced-claude
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bfb0f916f44b0c)
