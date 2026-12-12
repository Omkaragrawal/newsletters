---
title: "Small Contributions Matter Too | DEV Digest"
source: "DEV Digest"
date: 2026-11-09
topic: llm-usage
tags: [coding-agents, open-source, secrets-management, llm-cost, digest]
link: ""
gmail_thread: "1a1c0be989484af8"
---

## Summary
This DEV Community digest collects short summaries of community posts. The most useful items for a backend engineer are an argument for giving coding agents deterministic scripts instead of markdown instruction files, a reminder that deleting a leaked API key from Git does not remove it from history, and a cost breakdown of running an LLM-powered text game from about 51,000 real calls. Other items cover beginner open-source contributions, a maintainer's view on AI-generated pull requests, and a railway dispatch agent built on Cloud Run.

## Key takeaways
- Coding agents follow executable checks (linters, tests, make targets) more reliably than open-ended style guides in markdown.
- A secret committed to Git stays in past commits; revoke the credential first, then scan and rewrite history.
- Real LLM app costs depend on pricing tiers, prompt caching, reasoning tokens and multimodal calls, not just per-token list prices.
- Maintainers report a flood of low-effort AI-generated pull requests that increases review burden.
- Small contributions such as docs fixes, bug reports and answering questions are valid ways into open source.

## Links

- [Small Contributions Matter Too](https://dev.to/necoz/small-contributions-matter-too-2j4) — Argues that you do not need to be an expert to contribute to open source: fixing typos, improving docs, reporting bugs and helping other users all count. It invites newcomers to the Necoz community on GitHub.
- [How much does it cost to run a text game with LLMs](https://dev.to/hiper2d/how-much-does-it-cost-to-run-a-text-game-with-llms-57o7) — Looks at about 51,000 API calls over 53 days of AI Werewolf, across 27 frontier models. The game averaged about $6.36 a day, split roughly 63% text, 28% images and 8% audio, and weak caching was a large cost driver.
- [Don't Write Markdown Files for Your Coding Agent. Write Scripts.](https://dev.to/dannwaneri/dont-write-markdown-files-for-your-coding-agent-write-scripts-j00) — Says agents read prose instructions loosely and give inconsistent results. Wrapping the steps you care about in scripts the agent must run boxes it into deterministic actions.
- [Building RailPulse AI: Deploying an Open-Source Railway Dispatch Agent with Gemma and Google Cloud Run](https://dev.to/gde/building-railpulse-ai-deploying-an-open-source-railway-dispatch-agent-with-gemma-and-google-cloud-2b9g) — Walks through a railway dispatch agent that uses Gemma with function calling to read live telemetry. Its suggestions are checked against hard-coded safety rules and Pydantic validation before it runs serverless on Cloud Run.
- [I Never Thought I'd Be a Programmer. Yet Here I Am.](https://dev.to/sizzlebop/i-never-thought-id-be-a-programmer-yet-here-i-am-21in) — A personal story of moving from veterinary and grooming work into programming. Tinkering on a new computer and using AI tools rekindled an interest in code, which led to college studies in IT.
- [A Maintainer's Advice on Contributing to Open Source in 2026](https://dev.to/wasp/a-maintainers-advice-on-contributing-to-open-source-in-2026-4ea1) — A Wasp maintainer says AI has brought more low-quality pull requests, so trust between contributors and maintainers is harder to earn. The advice: use the project, write your own words rather than AI text, start with small issues and agree on tasks with maintainers.
- [Deleting an API Key From Git Doesn't Mean It's Gone](https://dev.to/yusu_ata0/deleting-an-api-key-from-git-doesnt-mean-its-gone-3dj5) — A key removed in a later commit still sits in the repository history, so the first step is to revoke it. Rewriting history alone is not enough, and the author introduces JetScan, a scanner for secrets in files and Git history.

## Packages and tools

- [Gemma](https://ai.google.dev/gemma) — Google's open-weight models, used for RailPulse's reasoning and function calling · area: ai-llm
- [Cloud Run](https://cloud.google.com/run) — Google Cloud's serverless container platform that hosts the RailPulse agent · area: devops-infra
- [Pydantic](https://github.com/pydantic/pydantic) — Python data validation library used to check the agent's structured output · area: data-validation
- [Wasp](https://wasp.sh) — Open-source full-stack web framework whose maintainer wrote the contributing advice · area: web-frameworks
- [JetScan](https://dev.to/yusu_ata0/deleting-an-api-key-from-git-doesnt-mean-its-gone-3dj5) — The author's scanner for exposed secrets in project files and Git history · area: security
- [gitleaks](https://github.com/gitleaks/gitleaks) — Open-source secret scanner for repositories and commit history, suitable for CI and pre-commit · area: security

## Worth learning next
- Add secret scanning (for example gitleaks) to your CI and pre-commit hooks.
- Turn your repo's coding conventions into scripts and lint rules your coding agent can run.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c0be989484af8)
