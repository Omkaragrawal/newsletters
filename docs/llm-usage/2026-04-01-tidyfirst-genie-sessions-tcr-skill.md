---
title: "Genie Sessions: TCR Skill"
source: "Software Design: Tidy First? (Kent Beck)"
date: 2026-04-01
topic: llm-usage
tags: [tdd, agent-skills, coding-agents, ai-assisted-coding]
link: "https://tidyfirst.substack.com/p/genie-sessions-tcr-skill"
gmail_thread: "19d4942892a17f4b"
---

## Summary

A 51-minute recording of one of Kent Beck's live "genie" (AI coding agent) sessions. The experiment: package TCR, the "test && commit || revert" variant of TDD, as an agent Skill so the coding agent works in TCR style. In TCR every test run either commits the change (tests pass) or throws it away and resets to the last green state (tests fail). The mail itself carries only the premise; the session is in the video.

## Key takeaways

- TCR forces tiny steps: if a failing test wipes your change, you learn to make changes small enough that losing one costs nothing, which suits an agent that would otherwise pile up large speculative diffs.
- Encoding a workflow discipline (here TCR) as a reusable Skill is a way to make an agent follow a process every time, instead of re-prompting it each session.
- Beck's framing: the most interesting ideas blend two existing ones (here TDD discipline and agent Skills).

## Links

- [Genie Sessions: TCR Skill (video)](https://tidyfirst.substack.com/p/genie-sessions-tcr-skill) — Recording of the live session where Beck builds and tries a TCR Skill for his coding agent; summary from the mail. (not read: fetch limit)

## Packages and tools

- [Agent Skills](https://agentskills.io/home) — Folder-based instruction format agents load when a task matches; used here to package the TCR workflow · area: ai-llm

## Worth learning next

- Try a TCR loop on a small Node.js module (for example with a watch script that runs `npm test && git commit -am wip || git reset --hard`) and see how it changes step size, with and without an agent.
- Compare TCR with red/green TDD prompting for agents (write the failing test first, then let the agent make it pass).

## Source

- Issue on the web: https://tidyfirst.substack.com/p/genie-sessions-tcr-skill
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d4942892a17f4b)
