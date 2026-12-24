---
title: "Sharing your culture, finding your allies, and reliable code quality"
source: "Refactoring"
date: 2026-03-02
topic: engineering-career
tags: [engineering-culture, tech-debt, code-quality, hiring, influence]
link: "https://refactoring.fm/p/sharing-your-culture-finding-your"
gmail_thread: "19cad92e5f8cfaca"
---

## Summary

Monday Ideas edition #197 from Luca Rossi with three short ideas. First, how to show engineering culture to candidates through every touch point (public presence, job materials, the interview itself) using real stories and behaviours of your best engineers rather than abstract values. Second, why lasting change in a team needs allies, illustrated with Christine Pinto's crusader, coach and system model for spreading quality practices. Third, from a podcast with Adam Tornhill (CodeScene, "Your Code as a Crime Scene"): static analysis alone misses what matters, because tech debt only hurts where code changes often.

## Key takeaways

- Prioritise tech debt by activity, not complexity: most development work lands in just 2-3% of a codebase, so fix complex code that changes often (hotspots from version-control history) and leave complex code that has been stable for years.
- Write culture docs from observed behaviour of top performers ("our best engineers seek feedback early and own work end to end") instead of aspirational values like "we value excellence".
- Show culture, don't list it: engineering blog posts, public post-mortems and a consistent interview experience say more than a values page; Shopify sends candidates a culture handbook they must accept to move forward.
- Change has two halves, deciding what to change and making it happen; the second needs bottom-up champions who keep going when roadmaps tighten.
- Quality practices tend to grow in three stages: a crusader drives change alone, then coaches others, and finally the habit becomes a team-wide system.

## Packages and tools

- [CodeScene](https://codescene.com) — Behavioural code analysis that finds hotspots and tech debt from version-control history · area: devops-infra

## Worth learning next

- Run a hotspot analysis on a Node.js repo (`git log` churn by file crossed with complexity) to pick the refactors that pay off.
- How to recruit allies and champions when introducing a new practice (tests, code review standards, on-call) on a small team.

## Source

- Issue on the web: https://refactoring.fm/p/sharing-your-culture-finding-your
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cad92e5f8cfaca)
