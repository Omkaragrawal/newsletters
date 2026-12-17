---
title: "Overcoming the Architecture Drift in Vibe Coding Era"
source: "System Design From Scratch"
date: 2026-12-06
topic: architecture
tags: [architecture-drift, ai-assisted-development, guardrails, technical-debt]
link: "https://systemdesignfromscratch.org/p/overcoming-the-architecture-drift"
gmail_thread: "1a24ae7e4a5aebe3"
---

## Summary

A write-up of a conference talk on why implemented systems drift from their designs (broken assumptions, tech debt, last-minute features, shifting priorities) and why AI-assisted coding widens that gap. It proposes concrete fixes: early proofs of concept, reversible decisions, AGENTS.md plus enforced guardrails, cleaning up existing code patterns that agents copy, and architects who enable trade-off decisions rather than gatekeep.

## Key takeaways

- Validate risky tool or technology choices with a quick PoC before committing; prefer two-way-door (easily reversible) decisions and pivot openly when assumptions break.
- AI-generated code risks: black-box logic nobody can explain, hidden complexity and over-engineering for scale that never comes, and missed edge cases when the AI writes both code and tests.
- Keep AGENTS.md short and limited to rules that apply to every request; it is guidance, not enforcement, so add guardrails that fail the build (verification scripts, architecture-as-code checks like CALM, drift analysers).
- Example architecture guardrail: images must always be served through CloudFront, never fetched straight from S3.
- Agents reproduce existing patterns, so fixing the patterns you dislike in the current codebase improves future generated code.
- Avoid resume-driven development and architects detached from implementation; use peer reviews of trade-offs.
- Build for today with headroom (lay foundations for 5 floors, build 2); levels.fyi started on Google Sheets before moving to PostgreSQL.

## Links

- [A Tale of Two Systems: Design and Reality (talk video)](https://www.youtube.com/watch?v=Q4kr9Im4-sg) — The WeAreDevelopers talk on how clean designs drift into messy implementations under deadline pressure and AI-assisted coding, arguing for early proofs of concept to test assumptions and for building to today's scale without over-engineering.
- [Talk slides: design vs reality](https://drive.google.com/file/d/1gxXP_mQ4KjxoLz4KaxYF9oWY8JhxHou0/view) — The Keynote deck for the 30-minute talk, shared on Google Drive; only the file name and a sign-in prompt were visible, not the slides. (not read: failed)
- [FINOS Architecture as Code (CALM)](https://github.com/finos/architecture-as-code) — Monorepo for the Common Architecture Language Model, a way to describe architecture as machine-readable models, with a CLI, CALM Hub, a VS Code extension and docs; the schema itself now lives in a separate repository.
- [How Levels.fyi scaled to millions of users with Google Sheets as a backend](https://www.levels.fyi/blog/scaling-to-millions-with-google-sheets.html) — Levels.fyi describes starting with Google Forms, Google Sheets and AWS Lambda behind API Gateway that generated JSON files, then moving to a real database and API servers once file sizes, Lambda timeouts and Sheets write limits started to bite.
- [Paracelsus](https://en.wikipedia.org/wiki/Paracelsus) — Wikipedia biography of the 16th-century Swiss physician often called the father of toxicology, known for the idea that the dose makes the poison; the post cites him in its closing section on balancing speed against future needs.
- [systemdesign-from-scratch repository](https://github.com/msdeep14/systemdesign-from-scratch) — Companion code for the author's book: chapter-by-chapter design decisions, trade-offs and code for an evolving photo-sharing app called PhotoZ, with an AGENTS.md and an agent skill used as the post's worked example.
- [AGENTS.md in systemdesign-from-scratch](https://github.com/msdeep14/systemdesign-from-scratch/blob/main/AGENTS.md) — The example instruction file: agents must follow project skills, log their analysis and changes, never commit for the user, keep code minimal with no secrets or inline imports, and push back on unclear requests.
- [obra/superpowers](https://github.com/obra/superpowers) — An agent skills framework and development method that gives coding agents composable skills for brainstorming, planning, test-driven development and subagent-driven work, and supports many agent tools.
- [verify-codebase SKILL.md](https://github.com/msdeep14/systemdesign-from-scratch/blob/main/.agents/skills/verify-codebase/SKILL.md) — An agent skill that makes the agent run the full pre-commit suite (ruff, pylint, import-linter and a drift analyser) on the Django codebase and keep fixing failures until every check passes, preferring explicit exceptions over scattered ignore comments.

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's agentic coding tool, shown in the post as an example of an AI assistant generating code that can drift from the design. · area: ai-llm
- [CALM (FINOS Architecture as Code)](https://github.com/finos/architecture-as-code) — Machine-readable architecture models with a CLI that can check an implementation against the intended design, suggested as an enforced guardrail. · area: devops-infra
- [superpowers](https://github.com/obra/superpowers) — Skills framework that structures a coding agent's development lifecycle (brainstorm, plan, TDD, subagents). · area: ai-llm
- [PostgreSQL](https://www.postgresql.org/) — Relational database Levels.fyi moved to after outgrowing Google Sheets. · area: databases-orms
- [Amazon S3](https://aws.amazon.com/s3/) — Object storage; the example guardrail forbids serving images straight from S3. · area: devops-infra
- [Amazon CloudFront](https://aws.amazon.com/cloudfront/) — AWS CDN that the guardrail requires for serving all images. · area: devops-infra
- [Google Sheets](https://www.google.com/sheets/about/) — Spreadsheet that Levels.fyi used as its early database. · area: utilities

## Worth learning next

- Architecture fitness functions and dependency rules enforced in CI for a Node.js monorepo (for example dependency-cruiser).
- Writing ADRs and an AGENTS.md that encode the team's architectural constraints.

## Source

- Issue on the web: https://systemdesignfromscratch.org/p/overcoming-the-architecture-drift
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24ae7e4a5aebe3)
