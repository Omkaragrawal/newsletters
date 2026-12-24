---
title: "How I AI: Build an AI code review bot in 30 minutes + Claude Code for normal people"
source: "Lenny's Newsletter (How I AI)"
date: 2026-08-10
topic: llm-usage
tags: [ai-code-review, agent-skills, claude-code, codex, evals]
link: "https://www.lennysnewsletter.com/p/how-i-ai-build-an-ai-code-review"
gmail_thread: "19fec396e72b42a9"
---

## Summary

Two podcast episodes. In the first, Claire builds "Merge Mommy", an internal agent that waits for CI, scores each pull request's risk, auto-clears the low-risk ones and sends the rest to Slack, built in one Codex session on Vercel Eve. In the second, AI educator Grace Clarke shows how she runs a service business on three Claude skills (a client pipeline, a proposal builder and a voice guide), moved her email into Claude, and passes context between Claude Code and Cowork with Markdown handoff files.

## Key takeaways

- Make "can this PR skip human review?" a repeatable score, not a gut call: rate size, blast radius, reversibility, data and security impact, operational impact, and whether tests and CI passed; below 24 points the agent clears it, above 64 a human must review.
- Intercom reports AI-approved PRs move about 5x faster than human-reviewed ones and get reverted less often, so AI review of routine AI-written changes is becoming a reasonable operating model.
- Keep humans accountable for the final action: the bot posts a neutral check and a Slack message with the score, and a person still clicks merge.
- Auto-approval can coexist with SOC 2 if the risk model is written into code-review and security policy and every decision is logged in a queryable audit trail.
- Treat internal agents like products: log every review and have an engineer grade whether the score and recommendation were right, as a regression eval.
- Eve-style platforms handle connectors, token refresh, sandboxing and channel routing, so the agent itself is about a page of Markdown instructions plus one skill file; browser-use agents can also click through Slack and GitHub app setup for you.
- For non-technical workflows, describe the problem and desired outcome and ask the model for a proposal ("intent engineering") rather than polishing prompts; capture how you think in a reusable voice/skill file and keep correcting it.

## Links

- [How I Built 'Merge Mommy': My AI Bot for Auto-Reviewing Pull Requests with Vercel Eve](https://www.chatprd.ai/how-i-ai/merge-mommy-vercel-eve-ai-bot-for-auto-reviewing-pull-requests) — Episode write-up: the six-dimension PR risk model, the Codex-built GitHub and Slack bot on Vercel Eve, and how it signals rather than merges. (not read: fetch limit)
- [Grace Clarke's Claude Workflows for Business Automation and Rebuilding Gmail](https://www.chatprd.ai/how-i-ai/claude-workflows-for-business-automation-and-managing-gmail) — Episode write-up covering her three skills, intent engineering, and moving between Claude Code and Cowork. (not read: fetch limit)
- [Automate Client Proposals and Onboarding with a Claude "Pipeline Operator"](https://www.chatprd.ai/how-i-ai/workflows/automate-client-proposals-and-onboarding-with-a-claude-pipeline-operator) — Workflow walkthrough of the hourly client pipeline skill and the proposal builder that produces a branded interactive welcome page. (not read: fetch limit)
- [How to Rebuild Your Gmail Inbox Inside Claude to Manage Email](https://www.chatprd.ai/how-i-ai/workflows/how-to-rebuild-your-gmail-inbox-inside-claude-to-manage-email) — Workflow for handling email inside Claude so client context compounds instead of staying buried in Gmail. (not read: fetch limit)
- [Create an Automated Workout Tracker with a Simple Claude Voice Note](https://www.chatprd.ai/how-i-ai/workflows/create-an-automated-workout-tracker-with-a-simple-claude-voice-note) — Small example of turning a voice note into a tracker with Claude. (not read: fetch limit)

## Packages and tools

- [Vercel Eve](https://vercel.com/) — Vercel's platform for deploying internal agents across Slack and GitHub, handling connectors, OAuth refresh, sandboxing and routing. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, used to build and configure the whole bot in one session, including browser-driven app setup. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent, used here by a non-developer with skills and Markdown handoff files. · area: ai-llm

## Worth learning next

- Design a PR risk-scoring check as a GitHub Action or app (CODEOWNERS, diff size, touched paths, test results) for your own repos.
- Writing agent skill files and evals for internal tools.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-build-an-ai-code-review
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fec396e72b42a9)
