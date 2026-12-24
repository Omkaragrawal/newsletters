---
title: "Loop Engineering: Design the System That Prompts Agents"
source: "Daily Dose of Data Science"
date: 2026-06-10
topic: llm-usage
tags: [coding-agents, claude-code, agent-harness, evals, agent-memory]
link: "https://blog.dailydoseofds.com/p/loop-engineering-design-the-system"
gmail_thread: "19eae9f253f75290"
---

## Summary

In a hand-run agent session the engineer decides what runs next and checks each output; loop engineering moves both jobs into a system: a schedule decides what runs, a separate checker agent grades the output, and a file on disk holds the state both read. The post lists the six building blocks that Claude Code and Codex now both ship (automations, worktrees, skills, MCP connectors, sub-agents and external memory) and three rules that make a loop safe to leave alone: split maker and checker, set the exit condition up front, and keep state on disk rather than in context.

## Key takeaways

- Make the checker a separate agent, ideally a different model, scored on independent signals: a model grading its own work is too lenient to catch its own bugs; its findings become the maker's next instruction until clean.
- Decide the stop condition before the loop runs, for example "fix major issues only, one final pass, stop after two loops; exit when all tests pass and lint is clean", or token costs climb fast with sub-agents and long runs.
- Keep loop state in a markdown file or knowledge graph that each run reads first and writes last, so work continues across days instead of resetting.
- Give each parallel agent its own git worktree so they don't overwrite each other's files, and clean up orphaned worktrees.
- Put project knowledge (conventions, build commands, review standards) in skills that automations call by name, rather than long instruction blocks nobody maintains.
- Use loops for boring, high-frequency checks (stale version strings, missing tests), not judgment work; and keep reading what the loop merges, because green checks do not mean you still understand your codebase.

## Links

- [Graphiti (Zep)](https://github.com/getzep/graphiti) — Temporal knowledge-graph library suggested as the loop's external memory of what is done and what is next. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Ships automations, worktrees, skills, MCP connectors and sub-agents for building loops. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent with the same loop building blocks. · area: ai-llm
- [Graphiti](https://github.com/getzep/graphiti) — Knowledge-graph memory for agents that lives outside the conversation. · area: ai-llm
- [Strands Agents](https://github.com/strands-agents/sdk-python) — AWS's open-source, model-driven agent SDK (the issue's sponsor). · area: ai-llm

## Worth learning next

- Build a small nightly loop for a Node.js repo: an automation that finds outdated dependencies or missing tests, a maker agent in its own worktree, a checker using a different model, and a STATE.md file.
- Read about evaluator-optimizer patterns and why self-evaluation is biased.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/loop-engineering-design-the-system
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eae9f253f75290)
