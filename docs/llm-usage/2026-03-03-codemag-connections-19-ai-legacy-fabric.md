---
title: "CODE Connections 19: Using AI with Legacy Software, State of Fabric (Chicago), What's Your Favorite Paid AI?"
source: "CODE Magazine"
date: 2026-03-03
topic: llm-usage
tags: [ai-assisted-development, agent-instructions, llm-evaluation, data-engineering, regulated-industries]
link: ""
gmail_thread: "19cb469b34f89398"
---

## Summary

CODE Magazine's monthly mail is mostly its own training and events (an AI-assisted legacy development class, a free Microsoft Fabric day in Chicago, two webinars), but it also points to two blog posts and two outside reads. John Miller's greenfield series reaches technology guardrails (instruction files that steer Copilot or Claude Code), Ginger Grant explains the medallion architecture in Fabric, Anthropic and CodePath put Claude Code into a large US computer science programme, and a paper shows frontier LLMs failing tiny exact tasks and proposes the Zero-Error Horizon to measure it.

## Key takeaways

- Give AI coding tools written technology guardrails (instruction files naming the stack, versions, patterns and what to avoid) so a team's agents produce consistent code instead of each developer's ad hoc prompting.
- Even top models (GPT-5.2 in the paper) can miscount bits, misjudge balanced parentheses or botch small multiplications while acing hard reasoning; the Zero-Error Horizon is the largest input size a model handles with no errors at all, a useful bound before trusting it with exact work.
- Medallion architecture (bronze raw, silver cleaned, gold business-ready layers) replaces brittle one-shot ETL with staged, re-runnable transformations inside the lakehouse.
- For AI-generated code in regulated industries, writing the code is half the job: you also need audit trails and controls showing how it was produced and reviewed (topic of an April webinar).
- Many teams, CODE included, still have no company standard for paid AI tools; the choice is still being debated.

## Links

- [AI-Assisted Greenfield Software Development, Part 5: Technology Guardrails](https://codemag.com/Blog/AIPractitioner/AIAGSD5) — John Miller shows how to write technology instruction files for GitHub Copilot or Claude Code that act as team-wide guardrails; summary from the issue. (not read: fetch limit)
- [Cloud Data Transformation in Fabric with Medallion Architecture](https://codemag.com/Blog/fabric-intelligence/cloud-trans-fabric-ma) — Ginger Grant on why older ETL designs struggled and how Fabric's medallion layers address that; summary from the issue. (not read: fetch limit)
- [Anthropic partners with CodePath](https://www.anthropic.com/news/anthropic-codepath-partnership) — Anthropic and CodePath rebuild the largest US collegiate CS programme around Claude and Claude Code for about 20,000 students at community colleges, state schools and HBCUs; summary from the issue. (not read: fetch limit)
- [Even GPT-5.2 Can't Count to Five: The Case for Zero-Error Horizons in Trustworthy LLMs](https://arxiv.org/abs/2601.15714) — Paper showing frontier models failing small in-distribution tasks and defining the Zero-Error Horizon to find where they stop being error-free; summary from the issue. (not read: fetch limit)

## Packages and tools

- [GitHub Copilot](https://github.com/features/copilot) — AI coding assistant; the target of the guardrail instruction files · area: ai-llm
- [Claude Code](https://code.claude.com/docs/en/overview) — Anthropic's coding agent, also steered by instruction files · area: ai-llm
- [Microsoft Fabric](https://www.microsoft.com/microsoft-fabric) — Microsoft's analytics platform with OneLake and lakehouses · area: databases-orms

## Worth learning next

- Write a technology guardrails file for your Node.js services (runtime version, framework, logging, error handling, testing rules) and check whether agent output improves.
- Look into the bronze, silver and gold layering for event data landing from Kafka.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cb469b34f89398)
