---
title: "The Compounding Software Factory"
source: "Refactoring"
date: 2026-04-29
topic: llm-usage
tags: [compound-engineering, ai-coding-agents, code-quality, knowledge-management, engineering-management]
link: "https://refactoring.fm/p/the-compounding-software-factory"
gmail_thread: "19dd83d94dda9160"
---

## Summary

Final part of Luca Rossi's Software Factory series with CircleCI CTO Rob Zuber. The default path for long-lived teams and codebases is degradation, so the goal with AI should be more than "good enough to ship": every change should make the next one easier, safer or cheaper (compound engineering). He names three causes of decay (poor coding hygiene, failure to capture knowledge, building the wrong things) and shows how agents plus gates, recurring maintenance automations and cheap knowledge capture can reverse each. He closes by arguing that agent workflows are ideal manager work because they compress slow process feedback loops into a timelapse.

## Key takeaways

- Ask of every change "does this make the next change easier/safer/cheaper?", not just "is it good enough to ship?".
- Agents ignore rules, so pair rules and skills (what and how) with hard gates: code-health and coverage thresholds in CI and as local pre-commit hooks (e.g. Husky) so problems surface before shared infrastructure.
- Turn keep-the-lights-on work into scheduled automations that open draft PRs: dependency updates, vulnerability scans, and bug triage from Sentry and GitHub issues. The author runs an hourly job that reproduces reported bugs and queues fixes for review, accepting some duplicates and false positives.
- Capture everything because processing is now cheap: raw inputs (meetings, brainstorms), decisions (ADRs, product whys) and "recap docs" such as an ARCHITECTURE.md assembled by AI from ADRs.
- Coding hygiene is domain-agnostic and machine-checkable; knowledge capture and building the right thing are the harder, compounding parts.
- Prior data in the series: teams with good DX before AI are the ones winning with it, with 90th-percentile teams shipping more than 2x faster.

## Links

- [The Era of the Software Factory](https://refactoring.fm/p/the-era-of-the-software-factory) — Part one of the series, showing with survey data that good developer experience predicts AI gains.
- [Compound engineering: how Every codes with agents](https://every.to/chain-of-thought/compound-engineering-how-every-codes-with-agents) — Every's description of the compound-engineering practice where each unit of work improves future work. (not read: fetch limit)
- [Test Desiderata](https://testdesiderata.com/) — Kent Beck's list of properties that make tests valuable (isolated, fast, deterministic, behavioural, and so on). (not read: fetch limit)
- [Tolaria](https://github.com/refactoringhq/tolaria) — The author's open-source project, built with 100K+ lines of agent-written code, used as the testbed for these practices. (not read: fetch limit)

## Packages and tools

- [husky](https://www.npmjs.com/package/husky) — Git hooks manager, used to run quality gates locally before agents push · area: build-tooling
- [CircleCI](https://circleci.com/) — CI/CD platform; its CTO co-wrote the series · area: devops-infra
- [Sentry](https://sentry.io/) — Error monitoring, used as the input for automated bug triage · area: observability

## Worth learning next

- Add code-health and coverage gates to your Node.js CI and as pre-commit hooks so coding agents get fast feedback.
- Set up one scheduled agent job that drafts dependency-update or bug-fix PRs from error-monitoring data.
- Start an ADR folder and generate an ARCHITECTURE.md recap from it.

## Source

- Issue on the web: https://refactoring.fm/p/the-compounding-software-factory
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dd83d94dda9160)
