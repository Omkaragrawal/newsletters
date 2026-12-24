---
title: "10 Must-use Slash Commands in Claude Code"
source: "Daily Dose of Data Science"
date: 2026-04-15
topic: llm-usage
tags: [claude-code, slash-commands, prompt-engineering, agent-evals, agent-observability]
link: "https://blog.dailydoseofds.com/p/10-must-use-slash-commands-in-claude"
gmail_thread: "19d8df3de5ae0539"
---

## Summary

Two pieces in one issue. The first is an interview-style question: with 80,000 production agent trajectories and no LLM judge, how do you pick the 100 most worth reviewing? It walks through random sampling, length-based filtering and DigitalOcean's rule-based "signals" approach, which wins clearly on τ-bench. The second explains Claude Code custom slash commands, Markdown files in `.claude/commands/` that turn repeated prompts into versioned, shared commands; the ten example commands themselves are in the full guide on the web.

## Key takeaways

- To triage agent logs without an LLM, compute deterministic signals: interaction (user rephrases or corrects = misalignment, agent repeats itself = stagnation, user leaves = disengagement, user confirms = satisfaction), execution (tool calls that don't advance the task, loops of identical or drifting inputs) and environment (rate limits, context overflow, API errors; useful for diagnosis but not for training).
- On τ-bench, signal-based sampling found informative trajectories 82% of the time versus 74% for picking long conversations and 54% for random; even among successful runs it surfaced useful issues 66.7% of the time versus 41.3%, catching policy slips and wasted tool calls. Length-based picks skew to obvious failures.
- Retyping long prompts causes prompt drift: small wording changes give different outputs. A custom command fixes the wording: `.claude/commands/preflight.md` becomes `/preflight`, `~/.claude/commands/` holds personal commands, and subfolders namespace them (`db/migrate.md` becomes `/db:migrate`).
- Commands take `$ARGUMENTS`, can inject fresh context with `!` shell lines (current branch, staged diff, last commits) that run before the prompt, and accept YAML frontmatter for `description`, pre-approved `allowed-tools` such as `Bash(git *)`, and a model override.
- Check commands into Git so the whole team runs the same prompt and gets improvements on their next pull.

## Links

- [Signals: Trajectory Sampling and Triage for Agentic Interactions](https://arxiv.org/abs/2604.00356) — DigitalOcean's paper on scoring agent trajectories with cheap rule-based behavioural signals and sampling the highest-signal ones for human review, with the τ-bench comparison quoted above. (not read: fetch limit)
- [Plano](https://github.com/katanemo/plano) — Open-source AI-native proxy for routing, orchestration, guardrails and observability, which already includes the signals approach. (not read: fetch limit)
- [10 must-use slash commands in Claude Code (full guide)](https://blog.dailydoseofds.com/p/10-must-use-slash-commands-in-claude) — The web version with all ten commands, their prompt templates and demo videos on a FastAPI, scikit-learn and Alembic inference service. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; custom commands live in `.claude/commands/`. · area: ai-llm
- [Plano](https://github.com/katanemo/plano) — AI-native proxy with routing, guardrails and signal-based observability. · area: ai-llm
- [τ-bench](https://github.com/sierra-research/tau-bench) — Benchmark of tool-using agents in customer-service domains, used to compare the sampling methods. · area: ai-llm

## Worth learning next

- Add a deterministic "signals" pass to your own agent logs (rephrase detection, repeated tool calls, error codes) and review the top-scoring sessions weekly.
- Write project slash commands for your Node.js repo: a pre-commit scan, a test-generation command with your constraints, and a PR description command that reads `git diff --cached`.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/10-must-use-slash-commands-in-claude
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d8df3de5ae0539)
