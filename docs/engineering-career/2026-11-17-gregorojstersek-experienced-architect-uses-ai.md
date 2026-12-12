---
title: "How an Experienced Architect Works and Uses AI"
source: "Engineering Leadership"
date: 2026-11-17
topic: engineering-career
tags: [spec-driven-development, architecture, leadership, claude-code, mentoring]
link: "https://newsletter.eng-leadership.com/p/how-an-experienced-architect-works"
gmail_thread: "1a1e64c15f2047de"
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

## Links

- [Socratic method](https://en.wikipedia.org/wiki/Socratic_method) — Wikipedia's entry on the questioning dialogue that tests a person's beliefs for consistency until they reach a conclusion themselves or admit they do not know, which the architect uses for mentoring.

## Packages and tools

- [AngularJS](https://angularjs.org/) — The original Angular 1.x framework, end of life; the platform's decade-old host app that is being migrated away from · area: frontend-ui
- [Angular](https://www.npmjs.com/package/@angular/core) — Google's TypeScript web framework; the new stack runs Angular 21+ with signals preferred over the async pipe · area: frontend-ui
- [Nx](https://www.npmjs.com/package/nx) — Monorepo build system and tooling that hosts the new micro-frontends, specs and shared AI configuration · area: build-tooling
- [Module Federation](https://module-federation.io/) — Runtime sharing of code between separately built apps, used here to compose micro-frontends · area: build-tooling
- [gRPC-Web](https://github.com/grpc/grpc-web) — JavaScript client for calling gRPC services from the browser; a wrong assumed gRPC contract caused the week of discarded work · area: http-networking
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's agentic coding CLI; the team shares a CLAUDE.md, a command library, skill files, hooks and scoped subagents in the monorepo · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol for connecting AI assistants and agents to external tools and data sources; MCP servers connect the team's AI to GitLab, Angular, Nx and an internal techdocs server · area: ai-llm
- [GitLab](https://about.gitlab.com/) — Git hosting and CI/CD platform, one of the systems wired to the AI through MCP · area: devops-infra

## Worth learning next

- Writing lightweight design docs/ADRs for backend features before using coding agents.
- Setting up team-wide Claude Code configuration (CLAUDE.md, hooks, subagents) for a Node.js monorepo.
- Contract-first API design with gRPC or OpenAPI.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-an-experienced-architect-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e64c15f2047de)
