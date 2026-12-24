---
title: "Code Review is the New Bottleneck For Engineering Teams"
source: "Engineering Leadership"
date: 2026-04-13
topic: engineering-career
tags: [code-review, ai-code-review, pull-requests, developer-productivity, ai-coding-agents]
link: "https://newsletter.eng-leadership.com/p/code-review-is-the-new-bottleneck"
gmail_thread: "19d8508d3fb694e7"
---

## Summary

Gregor Ojstersek argues that AI-assisted and agent-written code has moved the bottleneck from writing code to reviewing it: teams open far more PRs, and reviewers put off the AI-generated ones. He explains why reviewing is less rewarding than building (it needs full context, carries responsibility and invites disagreement), why long-open PRs cause forgotten context and production bugs, and why gains are biggest in greenfield and opinionated codebases. He then lists ways for authors to make reviews easier and describes how some teams now lean on AI reviewers, with the limits that compliance and complex systems impose.

## Key takeaways

- LinearB's 2026 benchmarks (8.1M PRs, ~4,800 teams) found agent-opened PRs wait 5.3x longer to be picked up for review than unassisted PRs, and AI-assisted PRs 2.47x longer: reviewers procrastinate on AI-generated code.
- Track PR cycle time (open to merge); every PR an engineer leaves waiting adds context they must hold in their head, and the "why" behind changes is what gets lost first.
- Make reviewers' work easier: ship tests with the change, run an AI review before opening the PR, comment your own PR where the change is hard to follow, and add an AI review step in CI so humans never start from zero.
- One CTO uses four AI review tools: new hires get thorough human reviews until they know the codebase, after which most of their PRs are reviewed by AI.
- Limits: SOC 2 needs at least one human approver besides the author, and AI help shrinks as codebases grow complex; startups may favour speed, established firms quality.
- AI gains are largest in greenfield projects and opinionated frameworks (Rails, Angular) where conventions are clear.

## Links

- [2026 Software Engineering Benchmarks Report (LinearB)](https://linearb.io/resources/engineering-benchmarks-report) — Benchmarks 20 delivery metrics from over 8.1M PRs; reports that AI-generated PRs wait about 4.6x longer for pickup but are then reviewed about twice as fast, that their acceptance rate is far lower (32.7% vs 84.4% for manual PRs), and that agentic PRs have 5.3x longer pickup time than unassisted ones.
- [Agent Skills (Addy Osmani)](https://github.com/addyosmani/agent-skills) — Collection of reusable coding-agent skills the author recommends, including ones that generate tests for a change and review code before a PR is opened (not read: fetch limit).

## Packages and tools

- [agent-skills](https://github.com/addyosmani/agent-skills) — Addy Osmani's collection of coding-agent skills for testing, code review and other workflows · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Personal agent that can be given its own GitHub account and open PRs itself · area: ai-llm
- [Devin](https://devin.ai/) — Autonomous coding agent that opens PRs on its own · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor used for AI-assisted development · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Terminal coding agent used for AI-assisted development · area: ai-llm
- [LinearB](https://linearb.io/) — Engineering metrics platform behind the PR benchmark data · area: devops-infra

## Worth learning next

- Set up an AI review step in a GitHub Actions pipeline for a Node.js repo and measure PR pickup time before and after.
- Learn DORA and PR-flow metrics (cycle time, pickup time, review depth) to argue for review process changes as a lead.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/code-review-is-the-new-bottleneck
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d8508d3fb694e7)
