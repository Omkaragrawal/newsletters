---
title: "Software factories and code reviews with Harjot Gill"
source: "The Pragmatic Engineer"
date: 2026-11-18
topic: llm-usage
tags: [coding-agents, code-review, ai-cost, formal-methods, feature-flags]
link: "https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews"
---

## Summary

Podcast write-up with CodeRabbit's CEO, who shipped over 5,000 agent-generated PRs in a month while spending roughly $250K/month on AI. It covers what that work was (largely "janitorial" infra work, plus larger builds like a Rust WAL on object storage and a home-grown CI), why he thinks per-PR human review is giving way to reviewing plans and releases, and the verification layers agents need. The host notes this is an outlier; typical AI spend is $200-2,000 per developer per month.

## Key takeaways

- Agents need ways to "hill climb" by verifying their own work: formal models (TLA+, Lean) that found races review missed, deterministic simulation harnesses fuzzing interleavings, emulated third-party APIs, real dev environments, and agent-watched staged rollouts behind feature flags.
- Review shifts from individual PRs to plans and releases (batches of PRs).
- Trust with accountability: a "review exempt" list of engineers who can ship unreviewed, with strikes when their change causes an outage and loss of exemption after enough strikes.
- Fine-tuning their own review models stopped being worth it because frontier models improve faster.
- Big AI spend can be justified as R&D where speed to market is the product; most companies with fixed customer bases can't justify it.
- Hiring signals they look for: agency, breadth, systems thinking; running many agents in parallel resembles managing units in a strategy game. Watch for burnout and disturbed sleep from nudging agents at night.

## Worth learning next

- Deterministic simulation testing and property-based testing for concurrent Node.js code.
- Progressive delivery with feature flags plus automated rollout health checks.
