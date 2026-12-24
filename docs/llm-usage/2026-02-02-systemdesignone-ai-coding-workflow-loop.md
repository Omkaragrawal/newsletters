---
title: "I struggled to code with AI until I learned this workflow"
source: "The System Design Newsletter (Neo Kim)"
date: 2026-02-02
topic: llm-usage
tags: [ai-assisted-coding, prompting, context-engineering, code-review, testing, coding-agents]
link: "https://newsletter.systemdesign.one/p/ai-coding-workflow"
gmail_thread: "19c1e1f42dddea75"
---

## Summary

Guest post by Louis-François Bouchard (issue #119) laying out a repeatable loop for coding with AI: Context, Plan, Code, Review, Test, Iterate. The core claim is that most AI coding failures (invented functions, wrong library versions, ignored constraints) come from the model guessing about things you never told it, so the fix is a workflow rather than a cleverer one-shot prompt. It includes reusable prompt templates for briefing, planning, testing and debugging, a lightweight "roles" approach, and a checklist of common failure modes.

## Key takeaways

- Treat the model as a smart teammate who joined five minutes ago: brief it with a README, a rules file (AGENTS.md or CLAUDE.md with versions and hard rules like "all dates are UTC") and the relevant files, logs and stack traces.
- Force plan-before-code: ask for steps, trade-offs and edge cases, say "do not write code until I say approved", then implement one small, reviewable step at a time.
- Split one model into roles (Planner, Implementer, Tester, Explainer) and summarise between steps; one giant prompt that plans, codes, tests and explains produces tangled output.
- Ask for tests straight after each change: happy path plus at least two edge cases, and for bug fixes a regression test that fails before the fix. A test the AI can't write sensibly signals unclear code or an incomplete prompt.
- If two retries in the same thread get repetitive or worse, stop, open a fresh chat with a summary and a narrower question ("when could this variable be null here?").
- Guardrails: keep chats short to avoid context drift, ask "which version are you assuming?", verify unfamiliar APIs against docs, sort review comments into must-fix vs worth-considering, and keep key decisions human-owned to avoid skill atrophy.

## Packages and tools

- [Cursor](https://cursor.com) — AI code editor that pulls project files into context and lets you switch models mid-task. · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — AI assistant inside VS Code, an alternative editor setup. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent, usable from the terminal or VS Code. · area: ai-llm
- [CodeRabbit](https://www.coderabbit.ai) — AI pull request reviewer (sponsor) that posts PR summaries and line comments, reviews new commits incrementally, and has a CLI for agent workflows. · area: ai-llm
- [Perplexity](https://www.perplexity.ai) — Search assistant used to verify that a suggested API or library feature really exists. · area: ai-llm

## Worth learning next

- Writing an AGENTS.md or CLAUDE.md for a Node.js service: versions, conventions, forbidden calls and test commands.
- Regression-test-first bug fixing with AI help, and how to judge AI-generated tests for weak assertions.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/ai-coding-workflow
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c1e1f42dddea75)
