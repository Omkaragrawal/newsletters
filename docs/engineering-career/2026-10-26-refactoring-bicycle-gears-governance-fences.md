---
title: "Bicycle gears, governance fences, and weekly readings!"
source: "Refactoring"
date: 2026-10-26
topic: engineering-career
tags: [governance, guardrails, ai-adoption, engineering-culture, abstraction]
link: "https://refactoring.fm/p/bicycle-gears-governance-fences-and"
---

## Summary

A Monday Ideas edition with two short ideas and three recommended readings. The first idea argues that good AI governance speeds teams up rather than slowing them down, as a fence on a playground lets children explore more. The second is a product design lesson: expose understandable primitives (numbered gears) instead of hiding them behind modes, so people can combine them in new situations. The readings cover Amazon's writing culture after AI, care in product design, and how to be more ambitious with AI models. The issue is sponsored by a vendor's AWS VPC traffic-inspection template.

## Key takeaways

- A 2006 playground study found children used more space when there was a fence: clear boundaries make people feel free to explore inside them.
- Strict guardrails for AI coding agents allow giving them bigger tasks and letting them ship more.
- A late-2025 Google Cloud / CSA study reported agentic AI adoption of 46% with full governance, 25% with partial governance and 12% where governance was still in development (correlation, not causation).
- Labelling bicycle gears as modes ("gravel", "uphill") fails on uphill gravel; hiding the underlying model stops users from building the mental model they need for new cases.
- Malleable software means a small set of well-taught primitives that recombine; Notion's blocks also let agent instructions be ordinary Notion pages.
- Reading notes: a long-time Amazon engineer argues a six-page memo no longer proves clear thinking once AI can write it; another reading suggests asking AI to keep apps crash-free rather than fix single crashes, which means giving it crash reports and machines to reproduce bugs.

## Worth learning next

- Define explicit guardrails (allowed commands, test gates, review rules) for coding agents working on your Node.js services.
- Designing internal APIs and platform tools around small composable primitives instead of preset modes.
