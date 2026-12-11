---
title: "One-way and two-way doors"
source: "The Engineering Manager (James Stanier)"
date: 2026-11-13
topic: engineering-career
tags: [decision-making, engineering-management, velocity, technical-leadership]
link: "https://theengineeringmanager.substack.com/p/one-way-and-two-way-doors"
---

## Summary

Expands on Bezos's Type 1 / Type 2 decision framework for engineering teams. Irreversible "one-way door" decisions deserve slow, careful treatment and escalation, while reversible "two-way door" decisions should be made fast by the people closest to the work. The article covers the common failure of treating everything as a one-way door, the subtler danger of one-way doors disguised as two-way doors, and how to roll the framework out to a team.

## Key takeaways

- One-way doors in engineering: choosing the primary database, publishing a public API, multi-year vendor contracts, deleting customer data. Two-way doors: release cadence, feature flags, UI tweaks.
- Treating everything as a one-way door creates permission culture and makes decision speed the organisation's bottleneck; commit to answering escalations within something like 24 hours.
- Watch for disguised one-way doors: data models that can't evolve without breaking changes, customer commitments, code other teams start building on. Reversibility depends on who would have to do the reversing.
- Judge reversibility by the practical cost of walking back, not technical revertability: code reverts with a commit, but a public API has users.
- Decide most two-way doors with ~70% of the information and invest in noticing and reversing bad calls quickly.
- Publish guidelines with examples and owners, keep decision logs (beyond ADRs), and when asking leadership, frame it: "This is a two-way door, here's how we reverse it; we proceed Friday unless you object."

## Worth learning next

- Writing lightweight ADRs and decision logs for a backend team.
- Pre-mortems and inversion for high-risk architecture decisions such as API versioning or database migrations.
