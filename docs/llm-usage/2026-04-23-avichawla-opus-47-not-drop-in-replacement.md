---
title: "Claude Opus 4.7 Isn't a Drop-in Replacement for 4.6"
source: "Daily Dose of Data Science"
date: 2026-04-23
topic: llm-usage
tags: [claude-code, claude-api, model-migration, prompting, context-management, open-weights]
link: "https://blog.dailydoseofds.com/p/claude-opus-47-isnt-a-drop-in-replacement"
gmail_thread: "19db741caeb329b3"
---

## Summary

A migration guide for moving prompts, harnesses and Claude Code habits from Opus 4.6 to 4.7, which reasons after every user turn, follows instructions more literally, calls tools and spawns subagents less, and replaces fixed thinking budgets with adaptive thinking plus five effort levels (with xhigh as the new Claude Code default). It also covers code-review prompts, session management with a 1M-token context, prompting techniques that still hold, and a checklist. The issue opens with Moonshot's open-weight Kimi K2.6, which matches or beats Opus 4.6 on several agentic benchmarks at about a fifth of the price.

## Key takeaways

- Delegate, don't pair: because 4.7 reasons after every message, put intent, constraints, acceptance criteria and file paths in the first turn and batch questions; spreading a task over many turns costs tokens without better results.
- API migration: replace `thinking: {type: "enabled", budget_tokens: N}` with `thinking: {type: "adaptive"}` plus `output_config: {effort: "xhigh"}`, and give at least 64k max output tokens at xhigh or max. Effort tiers are low, medium, high, xhigh and max, can be changed mid-task, and 4.7 respects them strictly, so raise effort instead of prompting around an underthought answer.
- Literal instruction following breaks prompts that relied on the model generalising: state scope explicitly ("apply this to every section"), say when to fan out to subagents and when to use tools.
- In code review, "only report high-severity issues" now suppresses real findings. Separate finding from filtering: ask for every issue with a confidence and severity, then filter downstream, or define the bar concretely.
- Context rot grows with context size, and auto-compaction fires at the model's least sharp moment; compact early with a hint (`/compact focus on X, drop Y`), rewind (double Esc) to drop failed attempts, `/clear` with your own notes, or push noisy work to a subagent when only its conclusion is needed.
- Prompting basics still pay: XML-tagged sections, a one-line role, 3 to 5 varied examples, long documents above the query (up to 30% better on multi-document tasks), and quote-grounding. Prefilled assistant responses are deprecated.
- Kimi K2.6 costs $0.95/$4 per million input/output tokens versus Opus 4.6's $5/$25, beats it on SWE-bench Pro (58.6 vs 53.4) and ran a 12-hour, 4,000+ tool-call autonomous task.

## Links

- The Kimi K2.6 announcement and the earlier post on agent harnesses were tracking redirects only and could not be resolved. (not read: failed)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent; Opus 4.7 adds the xhigh effort default, auto mode (Shift+Tab), rewind and hinted `/compact`. · area: ai-llm
- [Kimi K2.6](https://huggingface.co/moonshotai) — Moonshot's open-weight agentic model under a modified MIT licence. · area: ai-llm
- [LM Studio](https://lmstudio.ai/) — Local LLM runner used as the baseline in Kimi's Zig inference port. · area: ai-llm

## Worth learning next

- Rewrite one of your own agent or review prompts to separate finding from filtering and compare recall.
- Effort levels and adaptive thinking in the Claude API, and how they change cost per task.
- Context management in long coding sessions: when to compact, clear or use subagents.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/claude-opus-47-isnt-a-drop-in-replacement
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19db741caeb329b3)
