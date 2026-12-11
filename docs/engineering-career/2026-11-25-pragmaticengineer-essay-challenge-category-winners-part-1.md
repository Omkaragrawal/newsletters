---
title: "The Pragmatic Engineer Essay Challenge: Category Winners (Part 1)"
source: "The Pragmatic Engineer"
date: 2026-11-25
topic: engineering-career
tags: [ai-coding, code-review, engineering-management, coding-agents]
link: "https://newsletter.pragmaticengineer.com/p/the-pragmatic-engineer-essay-challenge"
---

## Summary

Excerpts from winning and runner-up essays in an essay competition on how building software changed once AI models could write most of the code. Part one covers three categories: what happened inside startups and mid-sized companies, what solo builders and tiny teams can now ship, and reflections on what engineering skill still means. The essays are practitioner accounts with before/after data on PR rates, review practices and team structure.

## Key takeaways

- An EM's account: once code review became optional, reviewers dropped from two to zero within months and the codebase filled with bugs and duplication; review also carries peer pressure that forces authors to understand their own code.
- Several leaders argue EMs must get hands-on again to judge AI-era workflows and quality, while protecting no-meeting days; one went from about 1 PR a week to 20+ running 6-8 parallel agent sessions.
- Engineers are shifting from "rowing" (one task, crafting code) to "steering" (many workstreams, constant judgement), which is mentally taxing; CI, review and verification become the bottlenecks rather than writing code.
- "Software machinist" framing: build tooling (deep review agents, CI changes) and inspect samples rather than hand-reviewing every line, except for safety-critical or performance-critical systems.
- Small teams describe a split between a few people maintaining the "agentic factory" (CI, data-fetching patterns, design system, dev environments, scheduled agents) and everyone else turning loose specs into features in planning mode.
- A solo builder's extreme workflow (no specs, no reviews, product-level understanding only) shows what is possible without coordination overhead, and why it does not transfer directly to multi-person orgs.

## Worth learning next

- Designing a review and verification process for agent-written code on a backend team (who reviews, what is automated).
- Running parallel coding-agent sessions safely: separate checkouts, verification steps, CI gates.
