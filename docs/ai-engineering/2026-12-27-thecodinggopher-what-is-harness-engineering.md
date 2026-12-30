---
title: "What Is Harness Engineering?"
source: "The Coding Gopher"
date: 2026-12-27
topic: ai-engineering
tags: [harness-engineering, agent-harness, coding-agents, agent-loop]
link: "https://thecodinggopher.substack.com/p/what-is-harness-engineering"
gmail_thread: "1a2b83d3dd49db77"
---

## Summary

The harness is everything in an agent that is not the model: the loop, tools, context, checks and limits. The post runs a small experiment (Qwen2.5-Coder 1.5B, 4-bit, 20 one-bug functions) through three harnesses and then walks through twelve harness parts, from the loop and tools to permissions, sandboxing, readable errors, stop rules, memory files and traces. It cites a 2026 paper where one model scored 68% in one harness and 34% in another.

## Key takeaways

- The plain "run tests, paste the error, retry" loop is mostly waste: 77 of its 106 answers repeated an earlier answer, and it used 25,808 tokens instead of 3,329 to fix one more bug (3 of 20 vs 2 of 20).
- Detect repeats in a few lines (normalise whitespace, check a seen-set, tell the model its answer was not new and raise temperature): that cut repeats from 77 to 47 and fixed 4 of 20; a harness gets more out of a model but does not make a tiny model big.
- Write errors for a reader: "you gave it [4, 1, 3, 2], it returned 3, it should be 2.5" is nearly the answer, where "AssertionError" says nothing; OpenAI's team made its linter messages say how to fix the problem.
- Keep the best attempt, not the latest: if try two passed 5 tests and try three passed 2, go back to try two and say so.
- Put safety in code, not prompts: free actions (read, run tests) vs irreversible ones (push, delete, pay, send) that need a person, a sandbox container with a short allowlist of sites, and stop rules on steps, money and time, with a stopped run handed to a human with a note.
- Context hygiene: stable content first so provider prompt caching works (a clock in the first line breaks it), compaction that keeps "what did not work", a short AGENTS.md or CLAUDE.md (about 100 lines as a table of contents) and a trace of every step so you can find the step that went wrong.

## Links

- OpenAI: harness engineering — OpenAI team write-up on a roughly million-line product written without hand-typed code, where engineers worked on the harness, linter messages and a short agent instructions file. (not read: from issue text; redirect-only link)
- Stop Comparing LLM Agents Without Disclosing the Harness (2026) — Paper from May 2026 showing the same model scoring 68% vs 34% on a coding benchmark depending on the harness. (not read: from issue text; redirect-only link)
- Anthropic: building effective agents — Anthropic's guide to agent and workflow patterns. (not read: from issue text; redirect-only link)
- [Harness Engineering in Practice](../ai-engineering/2026-09-28-aiengineeringinsider-harness-engineering-in-practice.md) — An earlier filed issue on building agent and evaluation harnesses.

## Packages and tools

- [Qwen2.5-Coder](https://github.com/QwenLM/Qwen2.5-Coder) — Small open code model (1.5B, 4-bit) used for the three-harness experiment. · area: ai-llm

## Worth learning next

- Add repeat detection, best-attempt tracking and step, cost and time limits to a coding-agent loop you use, and measure on a fixed bug set.
- Rewrite test and lint failure messages in a Node.js repo so they state input, actual and expected values.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/what-is-harness-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b83d3dd49db77)
