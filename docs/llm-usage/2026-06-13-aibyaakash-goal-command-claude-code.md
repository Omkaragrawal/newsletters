---
title: "/goal."
source: "AI by Aakash"
date: 2026-06-13
topic: llm-usage
tags: [claude-code, codex, agent-loop, verification, agent-workflows]
link: "https://www.aibyaakash.com/p/goal-command-claude-code"
gmail_thread: "19ebdedc1e49bfc0"
---

## Summary

A practical guide to the `/goal` command in Claude Code and Codex, which keeps an agent working turn after turn until a separate, cheaper checker model confirms a stated condition is met. The author argues its real value is not removing "keep going" prompts but catching self-reported "done" when work is stubbed or incomplete. The guide gives a goal template (finish line, proof, handoff, what to do if blocked), three worked examples (a self-verifying research report, notes to a finished FAQ, a constrained trip plan), the common failure modes and the cost. A news section covers Claude Fable 5 and the clearance-gated Mythos 5, Gemma 4 12B, Hermes Desktop, Meta Business Agent and Suno's funding.

## Key takeaways

- The checker only reads the conversation and grades literally, so the agent must print its evidence (test results, section headings, word counts, source links, a placeholder search) into the chat; proof left inside a file cannot be confirmed.
- Write a goal in four parts: Finish line (conditions a stranger could verify), Prove it (evidence to print or tests to run), Show me (the handoff), and If blocked (what to log, skip and when to stop) so the agent doesn't burn turns on a login wall or sold-out booking.
- Three failure modes: vague goals ("make it production-ready") that never pass or pass early, impossible goals with no escape hatch, and bundled goals with several finish lines; split bundled work into sequential goals with one checkable condition each.
- Goal loops cost more: the research example used 4.5x and the notes example 2.6x the tokens of a single prompt, so use them only for tasks that are long, bounded, verifiable and valuable; set a 20-40 turn cap.
- Put every constraint in the goal up front: the trip-planning run with a full brief finished in about 3.4 minutes with no questions, versus about 8 minutes plus three clarifying stops without one.
- Add lines like "Do not guess. Do not use placeholders. Do not quietly skip items" because the agent takes the shortest path to the condition; ask the model to critique or draft the goal before starting.
- Anthropic's Fable 5 / Mythos 5 split allocates capability by vetting rather than price: everyone gets the same capped model, and the uncapped one goes only to vetted partners with 30-day data retention.

## Links

- The news links (Anthropic's Claude Fable 5 launch and public availability, Google and SpaceX AI compute deals and ARR, Gemma 4 12B, Nous Research's Hermes Desktop and its skills feature, Meta Business Agent, Google Labs Dreambeans, Ideogram 4.0 open weights, Reve 2.0 and layout control, and Suno's $400M raise at $5.4B) came only as tracking redirects. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent; `/goal` runs a checker-gated loop until a condition is met · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent; goals are enabled with `goals = true` in configuration · area: ai-llm
- [Perplexity Computer](https://www.perplexity.ai/) — Sponsor's agent product used to build no-code tools such as a podcast guest research desk · area: ai-llm

## Worth learning next

- Writing machine-checkable acceptance criteria for agent tasks (tests, linters, grep checks) in a Node.js repo
- Maker-checker patterns: separating the model that works from the model that verifies

## Source

- Issue on the web: https://www.aibyaakash.com/p/goal-command-claude-code
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ebdedc1e49bfc0)
