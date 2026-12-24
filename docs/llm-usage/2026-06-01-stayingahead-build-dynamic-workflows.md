---
title: "[BUILD] dynamic workflows"
source: "Staying Ahead"
date: 2026-06-01
topic: llm-usage
tags: [claude-code, subagents, agent-orchestration, specs, agent-costs, testing]
link: "https://newsletter.stayingahead.com/p/build-dynamic-workflows"
gmail_thread: "19e833a551342db5"
---

## Summary

A practical guide to Claude Code's new Dynamic Workflows, opened with Jarred Sumner's port of Bun from Zig to Rust: about 960,000 lines in six days with 99.8% of tests still passing, done by hundreds of parallel agents with two extra agents arguing against each file before commit. Instead of one agent dragging a growing context through a 200-file job, Claude writes a JavaScript orchestration script; each subagent gets a fresh context and intermediate state lives in script variables. The post covers how to trigger it, when it is worth the cost, token numbers, and its limits as a research preview.

## Key takeaways

- The spec is the input that matters: the Bun port started with a 600-line document mapping every Zig type and idiom to its Rust equivalent; a vague task in workflow mode just produces a mess faster.
- The test suite carried the port: tests caught every slip across 960k lines, so teams with good coverage get the leverage and teams without it have nothing safe to aim agents at.
- Why it helps: in one context window, file 40 of 200 carries 39 files of baggage into each decision; moving the plan into code with fresh-context subagents keeps each step small.
- Triggers: say "workflow" or "create a workflow to..." to get a plan and script to approve first (manual), or use `ultracode` (effort xhigh) to let Claude decide when to spawn one (automatic, easy to overspend).
- Cost: a heavy normal session is 100K to 300K tokens; a workflow with 100 subagents over a few hours can be 10 to 50 times that, at $5 in and $25 out per million tokens on Opus 4.8.
- Use it for codebase-wide audits, security sweeps and well-defined migrations or ports; skip it for tasks one agent can finish, or when you want to approve each step.
- Risks: it is a research preview; Opus 4.8's prompt-injection resistance slipped slightly versus 4.7, so put guardrails in the spec when reading untrusted input; failures are quiet and can be 50 files deep before you notice, so read the plan preview.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Gains Dynamic Workflows: Claude writes a JS orchestration script and runs many fresh-context subagents in parallel (research preview). · area: ai-llm
- [Bun](https://github.com/oven-sh/bun) — JavaScript runtime whose codebase was ported from Zig to Rust with an agent workflow. · area: runtime
- [Vibedock](https://vibedock.dev) — macOS menu-bar app to toggle Claude Code MCP servers per project, trimming context spent on unused tools. · area: ai-llm
- [Integuru](https://www.integuru.com) — Reverse-engineers a website's HTTP calls into an API, handling auth, cookies and 2FA without browser automation. · area: http-networking
- [Archi-Flow](https://archi-flow.onrender.com) — Cloud architecture diagramming tool that simulates traffic through the diagram to show latency, errors and overloaded nodes. · area: devops-infra

## Worth learning next

- Before trying a large agent migration on a Node.js codebase, raise test coverage on the parts you will touch and write a mapping spec.
- Turn off unused MCP servers per project and measure the context saved per message.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/build-dynamic-workflows
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e833a551342db5)
