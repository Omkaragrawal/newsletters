---
title: "Reviewable ADRs, AI by default, and weekly readings!"
source: "Refactoring (Luca Rossi)"
date: 2026-05-25
topic: llm-usage
tags: [adr, coding-agents, ai-coding, harness-engineering]
link: "https://refactoring.fm/p/reviewable-adrs-ai-by-default-and"
gmail_thread: "19e5e2f5a8a6438c"
---

## Summary

Monday Ideas edition #209. Luca Rossi argues that architecture decision records (ADRs) are the right review surface for AI-written code: instead of reading every line an agent writes, he reviews a short record of the chosen approach, alternatives and consequences, and agents read past ADRs before making structural choices. He then recaps his interview with Stuart Caborn (Distinguished Engineer at loveholidays) on using AI by default so a team learns its failure modes, and closes with three readings: sensors as feedback loops for coding agents, the cost of local LLMs on Apple Silicon versus OpenRouter, and how LLMs weaken programming-language lock-in.

## Key takeaways

- ADRs turn design judgement into a reviewable artefact: a human reviews the decision record (approach, alternatives, consequences, what would trigger reconsideration) rather than every line of agent code.
- Keep ADRs immutable: when a decision changes, the agent writes a new record that supersedes the old one, so agents can read history and avoid re-litigating settled debates; Luca's Tolaria project has 120+ ADRs that are "good enough", not perfect.
- Use AI by default even when typing it yourself would be faster, because each failed attempt exposes missing instructions, unclear docs or invisible conventions; make those failures public through showcases.
- One loveholidays platform team refused to help with Terraform problems unless the engineer had first asked Claude, to force fast feedback on where the agent fails.
- Static analysis and lint rules act as "sensors" for coding agents, automated feedback that keeps quality up without human review of every change.

## Links

- [How I run the Tolaria project](https://refactoring.fm/p/how-i-run-the-tolaria-project) — Luca's earlier piece on his AI coding workflow, where he introduced ADRs as its most valuable recent addition. (not read: fetch limit)
- [Tolaria on GitHub](https://github.com/refactoringhq/tolaria) — The open-source project whose repo holds the 120+ agent-maintained ADRs. (not read: fetch limit)
- [AI Coding meets Code Health — with Stuart Caborn](https://refactoring.fm/p/ai-coding-meets-code-health-with) — Full interview on rolling out AI coding at scale at loveholidays and surfacing its failures. (not read: fetch limit)
- [Maintainability sensors for coding agents](https://martinfowler.com/articles/sensors-for-coding-agents.html) — Birgitta Böckeler's primer on using linters, static analysis and other automated checks as the feedback "senses" a coding agent needs on the way to production. (not read: fetch limit)
- [William Angel's blog](https://williamangel.net/) — Home of the post "Apple Silicon costs more than OpenRouter", which works through the numbers showing local LLM inference on a Mac costs more than paying for hosted models via OpenRouter. (not read: failed)
- [Simon Willison's weblog](https://simonwillison.net/) — Home of the short post "Not so locked in": LLMs make porting whole codebases between languages and frameworks feasible, so language choice is less of a lock-in than it was. (not read: failed)

## Packages and tools

- [Kestra](https://kestra.io/) — Open-source workflow orchestration platform, mentioned as a replacement for ad hoc agent cron jobs (sponsor). · area: devops-infra
- [ESLint](https://www.npmjs.com/package/eslint) — JavaScript linter, cited as an example of a sensor for coding agents. · area: build-tooling
- [OpenRouter](https://openrouter.ai/) — Hosted API that routes to many LLM providers, the cost baseline in the local-inference comparison. · area: ai-llm
- [OpenClaw](https://docs.openclaw.ai/install) — Personal AI agent whose cron jobs the author is replacing with orchestrated workflows. · area: ai-llm

## Worth learning next

- Add a `docs/adr/` folder to a Node.js service and instruct your coding agent (in CLAUDE.md or AGENTS.md) to read it before structural changes and to write a superseding ADR when it changes one.
- Wire lint, type-check and dependency rules into the agent's loop as fast sensors before human review.

## Source

- Issue on the web: https://refactoring.fm/p/reviewable-adrs-ai-by-default-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e5e2f5a8a6438c)
