---
title: "stop paying for opus"
source: "Staying Ahead"
date: 2026-02-23
topic: llm-usage
tags: [model-selection, claude, benchmarks, ai-coding, cost]
link: "https://www.stayingahead.com/p/stop-paying-for-opus"
gmail_thread: "19c8a80a5420c0e0"
---

## Summary

Vaibhav Sisinty runs the same three coding tasks through Claude Opus 4.6, Claude Sonnet 4.6 and MiniMax M2.5 (an open-weight model from Shanghai) after benchmarks put all three within about 1.2% of each other on SWE-bench. The tasks are a one-shot single-file expense tracker app, a bug hunt over Python code with seven planted production bugs, and writing internal API docs from a bare function signature. Opus wins two of three, Sonnet wins the app build, and MiniMax is close but hallucinates. His conclusion is to keep the expensive model for precision work and default to the cheaper one.

## Key takeaways

- Benchmark parity hides behaviour on ambiguous or careful work: a 1.2% SWE-bench gap said nothing about MiniMax inventing a non-existent syntax error (`0.0.95`) and documenting a strategy the function never had.
- In the bug hunt Opus found all 7 planted bugs plus 3 extras with zero false positives; Sonnet found 5 (missed float math in a discount function and a swallowed traceback); MiniMax found 6 but missed the `lru_cache` memory leak, the hardest one.
- For one-shot app building Sonnet made better product calls (sticky nav, sidebar layout, mobile breakpoint, dark mode) than Opus, which shipped no mobile breakpoint.
- For docs-from-signature Opus caught subtle gotchas (`ttl=0` not busting existing cache, a callback ignored in overwrite mode); MiniMax hallucinated exceptions and a "subtract" strategy.
- Rough cost picture: MiniMax about 10x cheaper than Sonnet on input and about 12.5x on output; Opus about 65% pricier than Sonnet. Rule of thumb: "the expensive model should be a scalpel, not a default".

## Links

- [Claude Sonnet](https://www.anthropic.com/claude/sonnet) — Anthropic's product page for the mid-tier model used in the comparison, which the post's benchmark and pricing images link to. (not read: fetch limit)

## Packages and tools

- [MyClaw Host](https://myclaw.host/) — Hosting for OpenClaw-style autonomous agents on your own infrastructure. · area: ai-llm
- [Terminal Use](https://www.terminaluse.com/) — Platform for running background AI agents and long-running tasks next to your apps. · area: ai-llm
- [Emdash](https://www.emdash.sh/) — Open-source agentic development environment for building, debugging and testing agents. · area: ai-llm
- [MiniMax M2.5](https://www.minimax.io/) — Open-weight coding model compared against Claude; cheap but prone to hallucinated details. · area: ai-llm

## Worth learning next

- Build a small private eval set from your own repos (planted bugs, doc tasks) to pick models per task instead of trusting public benchmarks.
- Model routing: send review and precision tasks to the top model and routine generation to a cheaper one, and measure the cost split.

## Source

- Issue on the web: https://www.stayingahead.com/p/stop-paying-for-opus
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c8a80a5420c0e0)
