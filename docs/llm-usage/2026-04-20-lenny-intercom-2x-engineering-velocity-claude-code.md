---
title: "This week on How I AI: How Intercom 2x'd their engineering velocity with Claude Code"
source: "How I AI (Lenny's Podcast Network)"
date: 2026-04-20
topic: llm-usage
tags: [claude-code, agent-skills, developer-productivity, ai-adoption, engineering-leadership]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-how-intercom"
gmail_thread: "19dab8aa84fd3b0c"
---

## Summary

Episode notes for How I AI with Brian Scanlan, Senior Principal Engineer at Intercom, on how the company doubled merged PRs per R&D employee in nine months after going all-in on Claude Code. The recipe was organisational as much as technical: custom skills and hooks that enforce the team's standards, telemetry on how agents are used, an existing base of mature CI/CD and tests, and leaders who give engineers explicit permission to experiment. The episode also argues that SaaS products need agent-friendly interfaces (such as a CLI) or customers' agents will route around them.

## Key takeaways

- Instrument AI adoption like a product: Intercom logs skill invocations in Honeycomb and keeps anonymised Claude Code sessions in S3, then shows engineers dashboards of how their usage compares with peers.
- The 2x gain (merged PRs per R&D employee over nine months) sat on top of mature CI/CD, broad test coverage and a high-trust culture; agents amplify a weak pipeline too, so fix fundamentals first.
- Put guardrails at the point of creation: a hook blocks direct `gh pr create` and routes the agent to a "Create PR" skill that writes an intent-focused description, which an LLM judge then scores against internal standards.
- Shipping faster freed capacity for tech debt; Intercom's work with Stanford researchers shows code-quality metrics rising, not falling, as flaky tests and DX fixes became cheap enough to actually do.
- Leadership's main job is permission plus accountability ("you can do it, and blame me if it breaks"); the barrier to experimenting is cultural, not technical.
- Make your product agent-operable (structured CLI verbs, retry-safe commands, help text that names the next step) or customers' agents will brute-force your UI, burn tokens and leave.

## Links

- [How Intercom doubled engineering output: Brian Scanlan's 4 AI workflows for Claude Code](https://www.chatprd.ai/how-i-ai/how-intercom-doubled-engineering-output-brian-scanlan-ai-workflows-for-claude-code) — Write-up of the episode's workflows: the Create PR skill and hook with an LLM judge, Honeycomb tracking of skill use, anonymised sessions in S3 giving percentile-style feedback, a flaky-test agent that edits its own skill file, and an experimental Intercom CLI that let Claude Code complete signup by reading the verification code through a Google Workspace CLI.
- [Design an agent-friendly CLI to automate SaaS product onboarding](https://www.chatprd.ai/how-i-ai/workflows/design-an-agent-friendly-cli-to-automate-saas-product-onboarding) — Step-by-step: pick one end-to-end task, give the CLI verbs structured output and retry-safe behaviour, write help text that tells a stalled agent the next command (email verification included), and grant scoped tools like an email client only with user authorisation.
- [Build a self-improving AI agent to automatically fix flaky tests](https://www.chatprd.ai/how-i-ai/workflows/build-a-self-improving-ai-agent-to-automatically-fix-flaky-tests) — Mine past flaky-test issues and CI logs for root-cause patterns, encode them as a skill with a diagnostic checklist, let the agent update the skill only with validated reusable fixes, then sweep for tests with the same failure signature in small verified batches.
- [Automate high-quality pull request descriptions with a custom AI skill](https://www.chatprd.ai/how-i-ai/workflows/automate-high-quality-pull-request-descriptions-with-a-custom-ai-skill) — Build a Create PR skill from the team template plus session context, add a narrow hook that intercepts `gh pr create` and redirects to the skill, and test it on a small real change.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent; skills and hooks are the extension points Intercom built on. · area: ai-llm
- [GitHub CLI](https://github.com/cli/cli) — `gh`; the hook blocks its direct PR creation so the skill writes the description. · area: cli-terminal
- [Honeycomb](https://www.honeycomb.io/) — Observability platform used to track skill invocations. · area: observability

## Worth learning next

- Write a Claude Code hook plus skill for your own repo's PR template and measure description quality with a small LLM-judge rubric.
- Design a Node.js CLI with `--json` output, semantic exit codes and idempotent commands so agents can drive your service safely.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-how-intercom
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dab8aa84fd3b0c)
