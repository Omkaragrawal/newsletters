---
title: "gpt vs qwen / winner"
source: "Staying Ahead"
date: 2026-06-09
topic: llm-usage
tags: [coding-agents, gpt-5, qwen, model-comparison, benchmarks, token-costs]
link: "https://newsletter.stayingahead.com/p/gpt-vs-qwen-winner"
gmail_thread: "19eac40c34fb7cf7"
---

## Summary

A hands-on comparison of two models pitched for long autonomous agent runs: GPT-5.5 (in Codex, medium reasoning) and Qwen 3.7 Max (in OpenCode). GPT-5.5 leads Terminal-Bench 2.0 by 13 points (82.7 vs 69.7) but costs 4x more on output and 2x on input. Both got the same prompt in an empty directory: build a small four-endpoint service, test it, add a cancel feature and keep tests green. Qwen recovered from a pip "externally managed environment" error at once and finished in eight tool calls for about $0.08; GPT-5.5 tried three test-runner commands before making a venv, paused for sandbox permission and left a test warning unresolved.

## Key takeaways

- Leaderboards hide the costs that hurt in daily agent work: wrong turns, retries, permission stops and tokens spent per finished task; test candidate models on your own build-test-extend loop.
- A cheaper model can win the ordinary "add a feature, keep everything green" loop while the pricier one still leads on long, hard tasks, so route by task type rather than picking one "best" model.
- Watch how an agent recovers from an environment snag (here, system Python refusing pip installs): the fast fix is a venv; flailing through `pytest`, `python -m pytest`, `python3 -m pytest` first is a red flag.
- Comparisons across harnesses are confounded: part of GPT-5.5's pause was Codex's approval settings, not the model.
- Qwen 3.7 Max is closed-weights and API-only on DashScope, so "Chinese model" does not mean self-hostable, and its low hallucination score partly comes from abstaining more often.
- Deep-context runs favour cheap cached input: Qwen's cached input costs 90% less, which widens the price gap over long sessions.

## Links

### DevTools that caught my attention

- [Boxes.dev](https://boxes.dev) — Gives each Claude Code or Codex thread its own cloud VM with a full dev environment, steerable from desktop or mobile, on your existing subscription. (not read: fetch limit)
- [Paseo](https://paseo.sh/) — Open-source, self-hosted app that drives Claude Code, Codex, Copilot and OpenCode from one interface across desktop, mobile, CLI and web, with voice control and no telemetry. (not read: fetch limit)
- [Lowfat](https://github.com/zdk/lowfat) — Pluggable CLI filter between you and an LLM that strips noise from context before sending; the author reports 91.8% fewer tokens in testing. (not read: fetch limit)

## Packages and tools

- [Codex](https://github.com/openai/codex) — OpenAI's coding agent CLI; ran GPT-5.5 in this test and paused at its sandbox approval for installs. · area: ai-llm
- [OpenCode](https://github.com/sst/opencode) — Open-source terminal coding agent that ran Qwen 3.7 Max and shows per-run cost on screen. · area: ai-llm
- [Boxes.dev](https://boxes.dev) — Cloud VM per agent thread for Claude Code and Codex. · area: devops-infra
- [Paseo](https://paseo.sh/) — One self-hosted interface for several coding agents, with voice control. · area: ai-llm
- [lowfat](https://github.com/zdk/lowfat) — CLI that trims noisy context before it reaches an LLM to cut token costs. · area: cli-terminal

## Worth learning next

- Build a tiny benchmark from your own repo (one feature + keep tests green) and record tool calls, cost and recoveries per model.
- Learn Python packaging basics (PEP 668 externally managed environments, venv, uv) so you can spot agent environment fumbles quickly.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/gpt-vs-qwen-winner
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eac40c34fb7cf7)
