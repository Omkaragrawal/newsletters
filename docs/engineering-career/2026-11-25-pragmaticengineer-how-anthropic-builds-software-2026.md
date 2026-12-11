---
title: "How Anthropic builds software in 2026 with Katelyn Lesse"
source: "The Pragmatic Engineer"
date: 2026-11-25
topic: engineering-career
tags: [ai-coding, code-review, oncall, migration, rust]
link: "https://newsletter.pragmaticengineer.com/p/how-anthropic-builds-software-in"
---

## Summary

Podcast notes with Anthropic's head of platform engineering covering the five-month rewrite of the Claude Messages API from a Python monolith to Rust and how agentic workflows have changed engineering there. The 12 takeaways span verification by shadow traffic, an always-on review classifier, AI-first oncall triage, team structure, interviews and promotions.

## Key takeaways

- The API (auth, tokenisation, billing, safety checks before calling the GPU stack) was rewritten from Python to Rust in about five months by engineers who were not Rust experts, driven by CPU footprint and CPU scarcity.
- Verification replaced line-by-line review: the Rust service shadowed the Python API until responses matched, and engineers closely read only about 20% of generated code. The lesson is to make work verifiable rather than review everything.
- A review classifier runs on every PR: decides whether human review is needed (mechanical changes like SDK bumps can skip it), how many reviewers based on risk, and which teams to route to.
- A Claude agent shadowed the oncall rotation for months and now triages alerts first (real versus noise) before paging humans; it does not yet handle incidents alone.
- Unchanged: planning and cross-team alignment take as long as before (engineers spend more time coordinating than implementing), and two-pizza teams of 5-8 still own systems and oncall.
- Coding interviews were phased out after strong candidates failed them; promotions now judge impact (CPU saved, latency cut, incidents avoided) rather than time to complete projects.

## Worth learning next

- Shadow traffic as a verification harness for rewrites of a Node.js service.
- Risk-based PR routing and AI-assisted alert triage for a small backend team.
