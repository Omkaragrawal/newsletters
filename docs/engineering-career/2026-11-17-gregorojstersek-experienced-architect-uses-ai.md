---
title: "How an Experienced Architect Works and Uses AI"
source: "Engineering Leadership"
date: 2026-11-17
topic: engineering-career
tags: [spec-driven-development, architecture, leadership, claude-code, mentoring]
link: "https://newsletter.eng-leadership.com/p/how-an-experienced-architect-works"
---

## Summary

A case study from the book The Multiplier Mindset about a team lead and architect at a regulated trading platform migrating a decade-old AngularJS app to micro-frontends over gRPC-web. After a week of AI-generated code was thrown away because of a wrong contract and outdated conventions, the team adopted lightweight spec-driven development. The piece also covers how he multiplies the team (challenging specs, Socratic mentoring, "best idea wins") and treats AI as a configured system rather than a chatbot.

## Key takeaways

- Spec-driven development as a three-phase contract: Requirements, Design, Tasks, before any code is written.
- Keep specs versioned with the code, review them on change, and delete them once work ships; a stale spec gives false confidence.
- If writing the spec takes more than about 10% of expected implementation time, it is over-engineered; most fit on two pages.
- Shared AI configuration in the repo (CLAUDE.md with architecture constraints, a command library, skill files, hooks as safety gates, MCP integrations, scoped subagents for review, security and tests) lifts the whole team's baseline.
- Mentor with questions ("what options did you consider, what trade-offs?") so engineers do not need you next time.
- AI amplifies architectural thinking but does not replace it; skipping design yields plausible but incoherent output.

## Worth learning next

- Writing lightweight design docs/ADRs for backend features before using coding agents.
- Setting up team-wide Claude Code configuration (CLAUDE.md, hooks, subagents) for a Node.js monorepo.
- Contract-first API design with gRPC or OpenAPI.
