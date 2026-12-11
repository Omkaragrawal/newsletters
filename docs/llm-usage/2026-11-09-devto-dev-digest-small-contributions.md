---
title: "Small Contributions Matter Too | DEV Digest"
source: "DEV Digest"
date: 2026-11-09
topic: llm-usage
tags: [coding-agents, open-source, secrets-management, llm-cost, digest]
link: ""
---

## Summary
This DEV Community digest collects short summaries of community posts. The most useful items for a backend engineer are an argument for giving coding agents deterministic scripts instead of markdown instruction files, a reminder that deleting a leaked API key from Git does not remove it from history, and a cost breakdown of running an LLM-powered text game from about 51,000 real calls. Other items cover beginner open-source contributions, a maintainer's view on AI-generated pull requests, and a railway dispatch agent built on Cloud Run.

## Key takeaways
- Coding agents follow executable checks (linters, tests, make targets) more reliably than open-ended style guides in markdown.
- A secret committed to Git stays in past commits; revoke the credential first, then scan and rewrite history.
- Real LLM app costs depend on pricing tiers, prompt caching, reasoning tokens and multimodal calls, not just per-token list prices.
- Maintainers report a flood of low-effort AI-generated pull requests that increases review burden.
- Small contributions such as docs fixes, bug reports and answering questions are valid ways into open source.

## Worth learning next
- Add secret scanning (for example gitleaks) to your CI and pre-commit hooks.
- Turn your repo's coding conventions into scripts and lint rules your coding agent can run.
