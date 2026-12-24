---
title: "I don't manually QA my own site"
source: "newline (fullstack.io)"
date: 2026-06-04
topic: llm-usage
tags: [playwright, mcp, browser-automation, claude-code, testing]
link: ""
gmail_thread: "19e93a392e03fbe3"
---

## Summary

A newline email on using the Playwright MCP server so a coding agent drives a real browser for QA. The author asked Claude to check a broken staging login; it opened a browser, walked the flow, captured the screenshot and console error, and proposed a one-line fix in about 90 seconds. It gives a reusable bug-check prompt, explains how the MCP's small verb set works, lists other uses, and notes what this cannot cover. The email ends by promoting a paid in-person workshop.

## Key takeaways

- With the Playwright MCP the agent drives a browser instead of describing what to click: it gets verbs such as navigate, click, type and screenshot, and each real result becomes its next input.
- Setup is one entry in the Claude Code MCP settings and a restart.
- A reusable QA prompt: go to the staging URL, log in with a test account (password from an env var), walk a named flow to a stopping point, screenshot every step, and on any error report a screenshot, the exact console error and what was expected.
- Other uses: a daily screenshot pass over key flows to catch visual regressions, and running a failing end-to-end test with a visible browser to tell a moved selector from a timing issue from a real bug.
- Blind spots: differences between staging and production, logged-in and logged-out or mobile and desktop, and business logic that decides whether behaviour is a bug.

## Packages and tools

- [Playwright MCP](https://github.com/microsoft/playwright-mcp) — MCP server that gives an LLM agent a live browser through Playwright (navigate, click, type, screenshot). · area: testing
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent, used here as the MCP client. · area: ai-llm

## Worth learning next

- Keeping test credentials out of prompts (env vars, dedicated staging accounts) when agents drive browsers.
- Turning agent-found flows into committed Playwright tests so checks are repeatable in CI.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e93a392e03fbe3)
