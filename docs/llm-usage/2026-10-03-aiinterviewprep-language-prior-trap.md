---
title: "AI Agent Engineering Interview #14 - The Language Prior Trap"
source: "AI Interview Prep"
date: 2026-10-03
topic: llm-usage
tags: [coding-agents, agents-md, context-engineering, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-14"
gmail_thread: "1a1027e08b5cd62a"
---

## Summary

An interview question: a coding agent ports a pipeline from Python to Rust correctly, then keeps writing and running Python on every follow-up task. The post argues this is a distribution problem, not a prompting bug, explains where the Python bias comes from, and how to make a language constraint stick.

## Key takeaways

- The bias comes from pretraining popularity, Python being easy to get working (no compiler or borrow checker), and RL environments that mostly run Python interpreters and test suites (the original SWE-bench is all Python). The same mechanism makes "build a dashboard" come back as React.
- A one-turn instruction wears off; put the constraint in persistent project context (AGENTS.md or the system prompt): "this repo is Rust, build and run with cargo".
- Make the environment agree with the prompt: archive old `.py` files so the agent's greps do not find Python everywhere.
- Gate verification: route run and test steps through `cargo test` so a Python run fails the check instead of passing quietly.
- If you own the model, train across several languages and harnesses, not just Python.

## Worth learning next

- What to put in AGENTS.md / CLAUDE.md for a TypeScript monorepo so agents use the right package manager and test runner

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-14
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1027e08b5cd62a)
