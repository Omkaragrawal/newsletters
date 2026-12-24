---
title: "The Correct Way to Build and Manage AI Agents | Jared Zoneraich"
source: "Peter Yang (Behind the Craft)"
date: 2026-07-12
topic: llm-usage
tags: [coding-agents, cloud-agents, agent-orchestration, agent-evals, podcast]
link: "https://creatoreconomy.so/p/how-to-build-ai-agents-that-check-their-own-work-jared-cognition-devin"
gmail_thread: "19f56b17282809b1"
---

## Summary

Podcast episode with Jared Zoneraich, Builder in Residence at Cognition (the team behind Devin), on why teams overbuild their first agents and what works instead: a simple prompt that states intent and constraints, good tools for the model to gather context, and agents that test their own work. He also demos a manager agent that breaks a task down, directs 10 cloud agents and decides what a human needs to review. The email carries the chapter list and only the first two of Peter's ten takeaways; the rest are cut off.

## Key takeaways

- Start with a short prompt that states intent and constraints and "let the model cook" before adding rules; deterministic step-by-step instructions are often the overbuilt part of a first agent.
- "Tool engineering" beats prompt tuning: give the agent ways to search the code, read logs, run tests, open the app and inspect its own changes.
- Build evals after shipping, from the failures you actually see, rather than designing them up front.
- Cloud agents allow things local ones can't, such as one manager agent fanning a task out to about 10 parallel agents and then deciding which results need human review.
- Agents should prove their work (tests run, app checked) before a person reviews it, which keeps human review focused.

## Links

- The YouTube, Apple and Spotify episode links and the per-chapter timestamps are only reachable through tracking redirects in the email. (not read: failed)

## Packages and tools

- [Devin](https://devin.ai) — Cognition's autonomous coding agent, used in the episode's manager-agent demo. · area: ai-llm

## Worth learning next

- Giving a coding agent self-verification tools in a Node.js repo: test commands, log access and a running dev server it can hit.
- Patterns for orchestrating parallel cloud agents (task splitting, merging results, choosing what goes to human review).

## Source

- Issue on the web: https://creatoreconomy.so/p/how-to-build-ai-agents-that-check-their-own-work-jared-cognition-devin
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f56b17282809b1)
