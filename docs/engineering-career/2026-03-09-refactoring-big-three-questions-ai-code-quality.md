---
title: "The big three questions, AI code quality, and standardization"
source: "Refactoring"
date: 2026-03-09
topic: engineering-career
tags: [behavioral-interviews, code-quality, static-analysis, engineering-management, interviews]
link: "https://refactoring.fm/p/the-big-three-questions-ai-code-quality"
gmail_thread: "19cd1a0ed57a5364"
---

## Summary

Luca Rossi's Monday Ideas edition #198 has three short pieces. First, the three behavioral questions that come up in almost every interview (tell me about yourself, your most impactful project, a conflict you resolved) and how to structure answers. Second, an argument that AI should raise code quality rather than lower it, because it is good at reviewing existing code and is pushing static checks into the IDE and into MCP servers that steer generation. Third, CircleCI CTO Rob Zuber on what to standardize early (languages, core infra patterns, CI/CD) and what can stay flexible.

## Key takeaways

- Standardize early what gets expensive to change later: programming languages, core infrastructure patterns (database connections, queuing, observability) and CI/CD; leave IDEs, terminals and some agile rituals to teams.
- Heavy standardization often appears defensively when engineering communicates poorly with stakeholders; delivering what stakeholders need before they ask buys teams their freedom.
- Use AI as a reviewer, not only a generator: it spots code smells, security issues, missing tests and violations of team conventions, and tools like CodeScene, Codacy and Packmind can enforce standards higher than an all-human team would; the author keeps about 9.5/10 code health on an AI-built app.
- "Tell me about yourself" (TMAY): 1 to 2 minutes, a short personal summary, 2 to 3 recent achievements with business value and technical difficulty, then a forward-looking line tying you to the role.
- For "most impactful project", pick the one with the most impact, scope and personal contribution whatever the wording, and signpost the themes of your actions; for "conflict", pick high stakes and high involvement, focus on the behaviours you showed.

## Links

- [Interview with Austen McDonald on behavioral interviews](https://refactoring.fm/p/how-to-master-behavioral-interviews-e75) — Podcast interview with the former Meta hiring committee chair about how behavioral interviews work. (not read: fetch limit)
- [How to master behavioral interviews](https://refactoring.fm/p/how-to-master-behavioral-interviews) — Guide co-written with Austen McDonald on what behavioral rounds assess, why they matter more now that AI writes code, what hiring managers look for, and how to prepare; most of it is paywalled.
- [My AI coding workflow](https://refactoring.fm/p/my-ai-coding-workflow) — Luca built a macOS app in 17 days with AI writing nearly all the code (772 commits, about 20,000 lines, 90% test coverage); the paid part covers his quality process and costs.
- [What's good for humans is good for AI](https://refactoring.fm/p/whats-good-for-humans-is-good-for) — Argues frontier coding gains are getting incremental and productivity data is mixed, and that the teams getting most from AI simply apply good engineering practice; the mental models are paywalled.
- [How to build product development, with Rob Zuber](https://refactoring.fm/p/how-to-build-product-development) — Podcast with CircleCI's CTO on software delivery, AI's impact, building product engineering teams, and standardization versus flexibility.
- [Refactoring podcast on Spotify](https://open.spotify.com/show/7Luds9dmzZDoDC8Q7EMbSw) — Audio version of the Rob Zuber episode. (not read: failed)

## Packages and tools

- [CodeScene](https://codescene.com) — Code health analysis that scores maintainability and flags hotspots, usable as a guardrail on AI-written code. · area: build-tooling
- [Codacy](https://www.codacy.com) — Automated code quality and security analysis for pull requests and the IDE. · area: build-tooling
- [Packmind](https://packmind.com) — Captures team coding standards and feeds them to AI coding assistants. · area: ai-llm

## Worth learning next

- Write your own TMAY and impact-project stories for senior backend and lead interviews, each with concrete numbers.
- Add a code health or static analysis gate (or an MCP server for it) to an AI-assisted Node.js workflow and track the score over time.
- Draft a short "standardize vs. flexible" list for a 5-person team: language, DB access, queues, observability, CI/CD.

## Source

- Issue on the web: https://refactoring.fm/p/the-big-three-questions-ai-code-quality
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cd1a0ed57a5364)
