---
title: "AI Agent Engineering Interview #56 - The Line-Range Edit Trap"
source: "AI Interview Prep"
date: 2026-11-29
topic: ai-engineering
tags: [coding-agents, agent-harness, tool-design, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-56"
---

## Summary

An interview-style question: a coding agent's syntax errors spike after replacing sed/echo edits with a cleaner `edit(file, start_line, end_line, new_text)` tool. The answer is that the tool narrowed what the model can see, so boundary mistakes and stale line numbers go unnoticed; the fix belongs in the agent-computer interface (ACI), not in a bigger model.

## Key takeaways

- Line-range edits give the model a keyhole view: it writes lines 40-45 without seeing the closing brace already on line 46, and duplicates it.
- Generation is append-only, so the model cannot glance ahead and un-type a bracket.
- Line numbers go stale after earlier inserts, so later edits land mid-function.
- Errors compound silently until tests fail many steps later, far from the cause.
- Minimal fix: a lint-gated edit (apply to a temp copy, run a syntax check, reject on failure and return the error plus surrounding lines with fresh numbers, otherwise commit and show the new window). SWE-agent ablations found edit plus automatic linting beat the edit tool alone.
- Anchor edits on unique content (str_replace style) instead of line numbers to remove line drift.

## Worth learning next

- Designing tool interfaces for your own agents: feedback at the step of the mistake, small focused views, content-anchored operations.
- How coding agents you use (Claude Code, Cursor, etc.) implement edits and linting, to write better project rules and hooks.
