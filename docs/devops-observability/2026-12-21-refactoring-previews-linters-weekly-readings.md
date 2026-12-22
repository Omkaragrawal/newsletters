---
title: "Previews, linters, and weekly readings!"
source: "Refactoring"
date: 2026-12-21
topic: devops-observability
tags: [deployments, progressive-delivery, linting, coding-agents, engineering-leadership]
link: "https://refactoring.fm/p/previews-linters-and-weekly-readings"
gmail_thread: "1a298467e2c3df7f"
---

## Summary

Monday Ideas #239 makes two short arguments and shares three readings. First, replace a shared staging environment with a preview environment per branch or PR, because AI-assisted teams push more changes and a single staging env becomes a queue. Second, when you keep correcting a coding agent for the same mistake, turn the correction into a linter rule instead of another prompt or skill instruction. The readings cover political capital for driving change, flow as a human need broken by slow agent turns, and staying attached to goals rather than implementations.

## Key takeaways

- If you keep arguing with a coding agent about the same mistake, encode it as a linter rule: deterministic checks (tests, linters, screenshot diffs) are hard guardrails the agent can run itself, while prompts and skills are soft guidance.
- Give each PR its own short-lived preview environment, owned by the change, so a broken preview points at one PR; tear it down on merge or close.
- Previews must be close enough to prod to catch what CI misses (data integration, service interactions) and fully automatic to create and destroy, or people stop using them.
- Previews raise confidence before merge; feature flags and canaries manage risk after merge. Use both. Keep a shared env only as an optional path for narrow cases like regulated data or tough migrations.
- Kent Beck's experiment: tell the agent never to take a turn longer than a set time, and to stop and ask when it would, to protect the developer's flow.

## Links

- [Previews, linters, and weekly readings!](https://refactoring.fm/p/previews-linters-and-weekly-readings) — The issue itself, read from the email.
- [Feature management in the age of AI](https://refactoring.fm/p/how-to-separate-deploy-and-release) — Last week's Refactoring essay on separating deploy from release with flags and canaries. (not read: from issue text)

### Weekly readings

These three links were tracking redirects only in the email and the web version doesn't list them, so no clean URL is available.

- Invest your political capital (Gregor Hohpe) — Driving organisational change costs goodwill and credibility you must earn first; save it up and spend it on the one change that matters rather than many small ones. (not read: from issue text; link not available)
- Human need: flow (Kent Beck) — Flow is a human need and long, unpredictable AI agent turns break it; cap the agent's turn length. (not read: from issue text; link not available)
- Ideas over implementation (Andrew Bosworth) — Stay attached to the goal and keep the implementation flexible, since early decisions are made with the least information. (not read: from issue text; link not available)

## Worth learning next

- Per-PR preview environments on Kubernetes (namespace per PR, created and torn down by CI) for a Node.js service with its dependencies.
- Writing custom ESLint rules to enforce the conventions you keep repeating to coding agents.

## Source

- Issue on the web: https://refactoring.fm/p/previews-linters-and-weekly-readings
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a298467e2c3df7f)
