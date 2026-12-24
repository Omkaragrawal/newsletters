---
title: "loop > prompt"
source: "Staying Ahead"
date: 2026-06-15
topic: llm-usage
tags: [loop-engineering, claude-code, agent-skills, coding-agents, agent-loop]
link: "https://newsletter.stayingahead.com/p/loop-prompt"
gmail_thread: "19ecb5125862aac4"
---

## Summary

Starting from Boris Cherny's line "I don't prompt Claude anymore... my job is to write loops", Vaibhav Sisinty explains loop engineering: the leverage has moved from writing prompts to designing the system that decides what an agent works on, with which gate and what state survives between runs. Rather than hype it, he gives a four-condition test for when a loop pays off and a step-by-step Claude Code build of a safe first loop: weekly non-major dependency bumps gated by the test suite. He ends with failure modes and a warning about comprehension debt.

## Key takeaways

- Build a loop only if all four hold: the task repeats at least weekly, verification is automated (tests, type check, build), your token budget can absorb retries, and the agent can run its own code; otherwise keep prompting by hand.
- Build order: one reliable manual run, then a skill (`.claude/skills/<name>/SKILL.md`), then a state file (`STATE.md`) so runs resume instead of restarting, then a hard gate, then the loop, then a schedule.
- The gate must be objective (a test that passes or fails), not a second agent's opinion; fix flaky tests first or the loop will revert good changes; let the loop open PRs but not merge.
- Keep the grader separate from the author: Claude Code's `/goal` runs until a condition holds and uses a separate small model to check completion.
- Watch for the "Ralph Wiggum" failure, where the agent declares done early and the loop exits on half-finished work.
- Measure cost per accepted change; if under half the PRs the loop opens get merged, you're doing the review work it was meant to remove.
- Pin dependency loops to non-major bumps; major versions carry breaking changes a passing suite may not catch.
- Comprehension debt is the bigger risk than tokens: the faster a loop ships code you didn't write, the wider the gap between what the repo does and what the team understands.

## Links

- [Peter Steinberger on loops](https://x.com/steipete/status/2063697162748260627) — Social post pushing the same "write loops, not prompts" idea. (not read: failed)
- [Loop Engineering](https://addyosmani.com/blog/loop-engineering/) — Addy Osmani's post that named the practice of designing agent loops. (not read: fetch limit)
- [Claude Code scheduled tasks](https://code.claude.com/docs/en/scheduled-tasks) — Docs for running Claude Code tasks on a schedule, linked as the place to build the loop. (not read: fetch limit)

## Packages and tools

- [Hive](https://hivecli.sh) — Open-source multi-agent pipeline that takes a one-line idea through brainstorm, plan, execute and review to a merge-ready PR, running on claude or codex CLIs · area: ai-llm
- [Baroque](https://getbaroque.com) — AI UI design generator that starts from curated templates instead of a blank prompt · area: frontend-ui
- [Conan](https://conan.sh) — Native macOS HUD for Claude Code that streams prompts, tool calls, skills, tokens, context fill and cost in real time · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; skills, `/goal` and scheduled tasks are used to build the loop · area: ai-llm

## Worth learning next

- Build the dependency-bump loop on one Node.js repo: `npm test` as the gate, `STATE.md` for memory, PR-only output.
- Read Addy Osmani's loop engineering post and list which of your recurring tasks pass the four-condition test.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/loop-prompt
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ecb5125862aac4)
