---
title: "Overcoming the Architecture Drift in Vibe Coding Era"
source: "System Design From Scratch"
date: 2026-12-06
topic: architecture
tags: [architecture-drift, ai-assisted-development, guardrails, technical-debt]
link: "https://systemdesignfromscratch.org/p/overcoming-the-architecture-drift"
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

## Worth learning next

- Architecture fitness functions and dependency rules enforced in CI for a Node.js monorepo (for example dependency-cruiser).
- Writing ADRs and an AGENTS.md that encode the team's architectural constraints.
