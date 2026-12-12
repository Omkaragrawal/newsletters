---
title: "AI Agent Engineering Interview #55 - The AGENTS.md Trap"
source: "AI Interview Prep"
date: 2026-11-27
topic: llm-usage
tags: [agents-md, coding-agents, context-engineering, prompting]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-55"
gmail_thread: "1a21c0397300cb27"
---

## Summary

An interview scenario about a team that adds a new rule to AGENTS.md after every coding-agent mistake until the file reaches 25K tokens and task success drops, while a teammate proposes having the LLM regenerate it from scratch. The issue explains why both are wrong: the file is a natural-language harness with no enforcement power that competes with the task for context, and model-written context files mostly restate generic advice while losing repo-specific gotchas. The recommended alternative is behind the paywall.

## Key takeaways

- Every line of AGENTS.md is loaded into every session, relevant or not, and consumes context the agent could spend reading code.
- Incident-driven rules pile up, overlap and contradict each other; the more rules, the less weight each gets (instruction dilution).
- Rules in a prompt file are not enforcement; anything that must never happen belongs in tooling (CI checks, linters, permissions).
- LLM-generated context files tend to contain generic advice ("write clean code", "add tests") and drop the hard-won, repo-specific lines that actually help.
- A cited 2026 study found LLM-generated AGENTS.md files often did worse than no file, and human-written ones didn't reliably help strong models.

## Links

- [AI Agent Engineering Interview #55 - The AGENTS.md Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-55) — The post itself; only the free preview was readable in the email. The preview explains why growing AGENTS.md with a rule per incident dilutes instructions and eats context, and why having an LLM regenerate the file loses the repo-specific lines that mattered, citing an unnamed 2026 study. The recommended approach is paid-only (not read: paywall)

## Packages and tools

- [AGENTS.md](https://agents.md) — Open convention for a Markdown file that gives coding agents repo-specific instructions; the issue covers how it bloats when a rule is added after every incident. · area: ai-llm

## Worth learning next

- Keeping a short, repo-specific AGENTS.md for a Node.js service and moving hard rules into lint rules, pre-commit hooks and CI.
- Path-scoped or on-demand context (nested AGENTS.md, skills) instead of one global file.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-55
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a21c0397300cb27)
