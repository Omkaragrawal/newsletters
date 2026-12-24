---
title: "How OpenAI Codex Tech Lead Does AI-Assisted Engineering"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-06-04
topic: llm-usage
tags: [codex, ai-assisted-engineering, code-review, spec-driven-development, agent-skills, ci-cd]
link: "https://newsletter.eng-leadership.com/p/how-openai-codex-tech-lead-does-ai"
gmail_thread: "19e92a9fd3324571"
---

## Summary

Gregor Ojstersek talks with Michael Bolin, tech lead of OpenAI's open-source Codex CLI (and former Meta Distinguished Engineer, creator of the Buck build tool), about how the team built Codex CLI's enterprise permissions and sandboxing system with AI help. The workflow is deliberately plain: write a spec the team reviews, give the agent a simple prompt pointing at that spec, and review the code in right-sized PRs. The free part covers requirements, implementation, merge conflicts, PR sizing and why he lets the agent open PRs itself; later sections on integration tests, human versus AI review and fundamentals are for paid subscribers.

## Key takeaways

- Workflow: spec in a shared doc, refined through team comments, then "build this" with the doc linked through a connector so the agent reads requirements and discussion directly instead of pasted context.
- Ask the agent first for a plan split into reviewable PRs (this feature became about six); avoid 2,000-line PRs because a human still reviews them.
- AI makes "this PR is too large" cheap to enforce: just ask the agent "where does it make sense to split this?".
- Link related past PRs as context; their code, comments and decisions are among the most useful inputs.
- A dedicated merge-conflict skill makes the agent resolve conflicts more consistently than a person working by hand.
- Let the agent open the PR immediately so a slow CI (15-20 minutes across Mac, Linux, Windows) starts early, skip most local test runs, and use a "babysit CI" skill that reacts to failures; this also frees local compute for running several changes in parallel.
- Enterprise agent features need permission controls and sandboxing so the agent only touches what it is allowed to.

## Links

- [Codex CLI (GitHub)](https://github.com/openai/codex) — OpenAI's open-source terminal coding agent, the repo Bolin leads. (not read: fetch limit)

## Packages and tools

- [Codex CLI](https://github.com/openai/codex) — OpenAI's open-source coding agent for the terminal, now with an enterprise permissions and sandboxing system. · area: ai-llm
- [Buck](https://github.com/facebook/buck) — Meta's open-source build tool that Bolin created (since succeeded by Buck2). · area: build-tooling
- [Notion](https://www.notion.so) — Docs tool holding the spec, read by Codex through a connector. · area: utilities

## Worth learning next

- Writing a short tech spec template that both reviewers and coding agents can work from.
- Stacked PRs and how to split a feature into reviewable slices.
- Agent skills for CI follow-up (watching failures, retrying, summarising) in GitHub Actions.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-openai-codex-tech-lead-does-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e92a9fd3324571)
