---
title: "How OpenAI's Codex Team Works and Leverages AI"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-02-23
topic: engineering-career
tags: [ai-teams, codex, ai-code-review, onboarding, engineering-management, team-structure]
link: "https://newsletter.eng-leadership.com/p/how-openais-codex-team-works-and"
gmail_thread: "19c8755c18d1fb8a"
---

## Summary

Second part of a two-part series on AI-native engineering teams, based on a conversation with Thibault Sottiaux, engineering lead of OpenAI's Codex team. The roughly 40-person team (one PM, two designers, the rest engineers across Rust systems work, the Codex harness and CLI, GPU-facing backend, the Responses API, frontend and research) runs with minimal hierarchy, few meetings and end-to-end ownership by tiny sub-teams. The post describes how Codex itself handles onboarding, PR review, QA, feedback triage and large refactors, gives Thibault's advice on prompting, and closes with OpenAI's preference for hiring great generalists or deep out-of-the-box specialists.

## Key takeaways

- Small units ship the best work: most successful projects come from two or three people, and sometimes one engineer owns planning, build, launch, positioning and iteration end to end.
- Automate review standards: Codex reviews every PR with custom instructions on structure, module boundaries, semantics and coverage, and engineers also run several review sub-agents locally before sharing a PR.
- AI as onboarding buddy: Codex sets up new hires' machines and explains the codebase, and the target is shipping to production on day one rather than in week one.
- One PM with AI triaged over 100 bug-bash issues in an hour, with most fixed within 24 hours; Codex connected to Linear, Notion and Slack summarises daily feedback themes.
- Prompting advice: start with a back-and-forth design discussion (Plan Mode) because requests like "make the backend faster" are underspecified, keep asking why and what the alternatives are, and run deliberate bug-hunting sessions.
- Encode team practices as reusable skills; OpenAI shares hundreds internally, so new teammates start with an "upgraded" agent instead of a blank one.

## Links

- [How to Build AI-Native Engineering Teams](https://newsletter.eng-leadership.com/p/how-to-build-ai-native-engineering) — Part one: AI-native teams keep rethinking how they work and use AI to remove bottlenecks across the lifecycle, with teams of three or four, end-to-end ownership, few meetings and leaders who don't become bottlenecks.
- [Codex (open-source coding agent)](https://github.com/openai/codex) — The open-source Codex CLI agent that runs locally in the terminal, one of the team's projects. (not read: fetch limit)
- [Introducing the Codex app](https://openai.com/index/introducing-the-codex-app/) — OpenAI's announcement of the Codex desktop app used for most of the team's daily work. (not read: fetch limit)
- [Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/) — Explains the harness loop (query model, run requested tools, return results until a final answer) and how prompts are built from instructions, tools and environment, with caching and compaction to control cost and context.
- [Bell Labs](https://en.wikipedia.org/wiki/Bell_Labs) — The research lab the post compares the team's autonomy-driven culture to. (not read: fetch limit)

## Packages and tools

- [@openai/codex](https://www.npmjs.com/package/@openai/codex) — Codex CLI coding agent; the team uses sub-agents for parallel testing and big refactors. · area: ai-llm
- [Linear](https://linear.app) — Issue tracker Codex is connected to for triage and prioritisation. · area: devops-infra
- [Rust](https://github.com/rust-lang/rust) — Language for most of the Codex harness and CLI, including Python-to-Rust rewrites. · area: runtime

## Worth learning next

- Writing a PR-review instruction file (module boundaries, error handling, test coverage) for a Node.js codebase and running it in CI.
- Turning team runbooks and conventions into agent skills so new engineers and agents start from the same playbook.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-openais-codex-team-works-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c8755c18d1fb8a)
