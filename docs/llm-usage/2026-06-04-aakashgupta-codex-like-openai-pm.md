---
title: "How to Use Codex Like an OpenAI PM"
source: "Product Growth (Aakash Gupta)"
date: 2026-06-04
topic: llm-usage
tags: [codex, agent-skills, automation, ai-prototyping, ai-evals, ai-pm]
link: "https://www.news.aakashg.com/p/codex-pm"
gmail_thread: "19e8f7ca2b3bdadf"
---

## Summary

A podcast episode and write-up with Abhi Muchhal, an international growth PM at OpenAI, showing how he runs his workday inside Codex. It covers the "harness" (data connectors, a three-level permission model and reusable skills), three daily and weekly automations, replacing PRDs with prototypes plus a companion FAQ, and how ChatGPT grows in markets where few people are desk-based knowledge workers. It closes with three ingredients for getting a PM job at a frontier lab: strong fundamentals, having built something real on the APIs, and fluency in evals.

## Key takeaways

- Permission tiers for an agent: reading gets full autonomy, synthesis and drafts get full autonomy, anything that goes to another human needs approval.
- Skills are reusable, named workflows that whoever cares most should write; one OpenAI team built a skill that takes a StatSig experiment and writes the hypothesis, monitors it and drafts the postmortem.
- Daily Slack triage prompt pattern: name the channels and priority senders, flag unanswered messages and blocker/decision/deadline mentions, exclude FYIs, and cap each item at one line.
- Spec a prototype before prompting with three lines (input, output, audience) to cut correction loops; preview and test it (for example with Playwright) before showing engineers, because a prototype that crashes on first click wastes the conversation.
- A working prototype plus a ten-question companion doc (why, V1 must-haves, edge cases, success) beats a PRD and shifts engineers from "what do you want" to "how do we make it better".
- For growth outside the US: build for many languages and scripts, and for workflows that live on WhatsApp.
- Evals in one line: a rubric for a capability, a baseline measurement and a target to beat.

## Links

- [The Ultimate Guide to ChatGPT Codex](https://www.news.aakashg.com/p/chatgpt-codex-guide) — The author's earlier guide arguing Codex is the best way to use ChatGPT for PM work and covering harness setup. (not read: fetch limit)
- [Evals are the new PRD (Ankur Goyal episode)](https://www.news.aakashg.com/p/ankur-goyal-podcast) — Episode where an eval is built live, cited as the place to learn the eval mindset. (not read: fetch limit)
- [LLM judges for AI PMs](https://www.news.aakashg.com/p/ai-pm-llm-judge) — The author's guide to LLM-as-judge evals. (not read: fetch limit)
- [My PM OS](https://www.news.aakashg.com/p/pm-os) — His personal operating setup of prompts and workflows for PM work. (not read: fetch limit)
- [AI Agents Guide for PMs](https://www.news.aakashg.com/p/ai-agents-pms) — His guide to what agents are and how PMs can use and build them. (not read: fetch limit)
- [Job Search OS](https://www.news.aakashg.com/p/job-search-os) — His AI-assisted job-search workflow. (not read: fetch limit)
- Other links in the issue (Claude Code guides, the AI PM job guide, "How PMs ship 100K lines of code at OpenAI", prototype and companion-doc examples) came only as tracking redirects. (not read: failed)

## Packages and tools

- [Codex](https://openai.com/codex/) — OpenAI's coding agent, used here as a general work harness with connectors, skills, automations and in-app previews. · area: ai-llm
- [Statsig](https://www.statsig.com) — Experimentation platform that the experiment-review skill reads from. · area: observability
- [Playwright](https://playwright.dev) — Browser automation used to check a prototype works before hand-off. · area: testing
- [Databricks](https://www.databricks.com) — Data platform whose dashboards feed the self-updating growth view. · area: devops-infra
- [Tableau](https://www.tableau.com) — BI dashboards, another data source wired into Codex. · area: utilities

## Worth learning next

- Writing agent skills for repeated engineering chores (release notes, incident summaries, experiment reviews).
- Designing permission tiers and approval gates for agents that can post or send on your behalf.
- Basics of evals: rubric, baseline, target, and LLM-as-judge pitfalls.

## Source

- Issue on the web: https://www.news.aakashg.com/p/codex-pm
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e8f7ca2b3bdadf)
