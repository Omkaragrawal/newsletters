---
title: "How an AI-Native Startup From SF Works and Builds Its Product"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-04-20
topic: engineering-career
tags: [ai-native-teams, ai-code-review, engineering-culture, internal-tools, debugging, startups]
link: "https://newsletter.eng-leadership.com/p/how-an-ai-native-startup-from-sf"
gmail_thread: "19da87cec4f2ec27"
---

## Summary

Gregor Ojstersek visits Weave, a 10-person seed-stage San Francisco startup building an engineering intelligence platform, and describes how its team works with AI. Engineers split between Cursor and Claude Code, build two internal tools instead of their own agents, plan no more than a month ahead, skip mandatory human code review in favour of several AI reviewers, and report about 75% AI-generated code. The piece also covers where AI helps them most (production debugging, research, recruiting, GTM tooling) and where it falls short (UI, architecture, estimates).

## Key takeaways

- AI debugging works when you give the agent structured access: production logs, a read-only database replica, monitoring (they use SigNoz) and the codebase; Claude Code then usually finds the root cause in one pass, and when it is wrong its reasoning still speeds up the human.
- Every PR goes through several AI reviewers in parallel (Cursor Bugbot, Greptile, Cubic, Wispbit, Continue); recurring issues get encoded into the reviewers, and human review is optional except for a new hire's first few PRs, which are reviewed line by line.
- They prefer AI-assisted PRs (you drive Cursor or Claude Code and open the PR) over agentic PRs from tools like Devin, because reviewing an agent's PR without having built up the context is more draining.
- Two internal tools gave the most leverage: a CLI for the whole local dev environment (migrations, connecting to staging) and an in-app admin dashboard (replacing Retool) that lets non-engineers toggle features and troubleshoot data.
- Alignment happens weekly instead of quarterly because execution got cheap; detailed plans stop at one month, with 3 to 6 month strategic pillars.
- AI is weak at UI that matches their own style, at architecture decisions needing context beyond one window, and at estimates (it predicts human-scale weeks for work it finishes in minutes).

## Links

- [Weave](https://www.workweave.ai/) — The startup profiled: an engineering intelligence platform measuring output, quality and AI usage. (not read: fetch limit)
- Deeply understanding the tech and domain you work in — Ojstersek's earlier article on why system and domain understanding still decides who succeeds with AI tools. (not read: fetch limit)

## Packages and tools

- [Cursor](https://cursor.com/) — AI code editor; one of the team's two main coding tools. · area: ai-llm
- [Claude Code](https://code.claude.com) — Anthropic's coding agent, also used for production debugging. · area: ai-llm
- [Cursor Bugbot](https://cursor.com/bugbot) — AI PR reviewer from Cursor. · area: ai-llm
- [Greptile](https://www.greptile.com/) — AI code review with codebase context. · area: ai-llm
- [Cubic](https://www.cubic.dev/) — AI code review tool. · area: ai-llm
- [Wispbit](https://wispbit.com/) — AI code review that enforces team rules. · area: ai-llm
- [Continue](https://github.com/continuedev/continue) — Open-source AI coding assistant and code checks; Weave plans its own similar internal reviewer. · area: ai-llm
- [SigNoz](https://github.com/SigNoz/signoz) — Open-source observability platform (logs, traces, metrics), an alternative to Datadog. · area: observability
- [Linear](https://linear.app/) — Issue tracker, kept lightweight; Slack threads become tickets via its integration. · area: devops-infra
- [Retool](https://retool.com/) — Internal tool builder they moved off in favour of an in-app admin dashboard. · area: frontend-ui
- [Devin](https://devin.ai/) — Autonomous coding agent that opens PRs itself. · area: ai-llm

## Worth learning next

- Give a coding agent a read-only replica, log access and your observability tool through MCP, then try it on your next production incident.
- Build a small developer CLI for your Node.js services (migrations, seeding, tunnelling to staging) so humans and agents use the same entry points.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-an-ai-native-startup-from-sf
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19da87cec4f2ec27)
