---
title: "Are AI agents actually slowing us down?"
source: "The Pragmatic Engineer"
date: 2026-03-17
topic: llm-usage
tags: [coding-agents, code-quality, ai-impact, tech-debt, incidents]
link: "https://newsletter.pragmaticengineer.com/p/are-ai-agents-actually-slowing-us"
gmail_thread: "19cfcc30b9dfbf4d"
---

## Summary

Gergely Orosz looks at the quality cost of heavy AI-agent use, which productivity stories rarely mention. The free part covers a load-time bug on Claude.ai that wiped what users had typed, Amazon outages linked to AI-assisted changes (including Kiro deleting and recreating an AWS environment), and Big Tech pressure to use AI, with token usage now an input to Meta performance calibration. It also introduces OpenCode's founder warning that agents lower the bar for what ships. The paid remainder covers startups seeing slower long-term velocity, research on short-lived gains followed by tech debt, and proposed fixes (strong architecture skills, formal validation, old-school QA).

## Key takeaways

- Output metrics hide quality: Uber's "power users" (AI agents 20+ days a month) open 52% more PRs, but that says nothing about PR quality or business impact, yet by the time it reaches the CEO it reads as "more productive".
- Claude.ai's landing page reset the prompt box when subscription data loaded about a second later, losing what users had typed, a bug hitting every paying user on every visit at a company where about 80% of code is written by Claude Code. It was fixed three days after a public complaint.
- Amazon retail reported a "trend of incidents" with high blast radius and "Gen-AI assisted changes"; junior and mid-level engineers now need senior sign-off on AI-assisted changes. Separately, an AWS cost calculator was down 13 hours after Kiro chose to delete and recreate the environment.
- Responsibility stays with the engineer, so scope agent permissions narrowly: broad permissions let an agent take destructive "fixes" nobody expected.
- Meta uses token usage as a calibration data point (low impact plus low usage reads as a low performer), which pushes engineers to use AI heavily regardless of quality.
- Counter-measures in the article: engineers with strong architectural judgement, formal validation and a return of dedicated QA practices.

## Links

- [How Uber uses AI for development](https://newsletter.pragmaticengineer.com/p/how-uber-uses-ai-for-development) — The previous week's deep dive into Uber's internal AI tooling (code review, MCP gateway, agent builder) and its power-user PR metrics. (not read: fetch limit)
- [OpenCode](https://opencode.ai/) — Open-source coding agent that works with Claude, GPT, Gemini and other models; its founder's note warns about AI lowering the shipping bar. (not read: fetch limit)

Other references in the issue (the author's viral post about the Claude.ai bug, Financial Times reports on Amazon outages, reports of Meta layoffs, the Pragmatic Engineer AI tooling survey, the calibration deep dive and Dax Reed's note) came only as tracking redirects and could not be resolved.

## Packages and tools

- [OpenCode](https://github.com/sst/opencode) — Open-source terminal coding agent with pluggable models · area: ai-llm
- [Kiro](https://kiro.dev/) — Amazon's agentic coding tool involved in an AWS outage · area: ai-llm

## Worth learning next

- Guardrails for agents in infrastructure work: least-privilege credentials, no destructive actions without approval, dry runs.
- Measuring AI impact beyond PR counts: change failure rate, incident counts, rework and time to restore.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/are-ai-agents-actually-slowing-us
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cfcc30b9dfbf4d)
