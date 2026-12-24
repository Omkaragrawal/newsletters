---
title: "How to Grow From Senior to Staff Engineer in the AI Era"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-06-08
topic: engineering-career
tags: [staff-engineer, career-growth, developer-experience, influence, engineering-metrics]
link: "https://newsletter.eng-leadership.com/p/how-to-grow-from-senior-to-staff"
gmail_thread: "19ea372523d8bfc3"
---

## Summary

A guest case study by Jordan Cutler, a Staff Engineer on Pinterest's Web Platform team (developer experience for 200+ web engineers), taken from Gregor Ojstersek's upcoming book on becoming a multiplier. He argues engineers stall at Senior because they keep getting better at depth and speed, while Staff work runs on three other dimensions: expanding your surface area, influencing across teams and building systems that scale without you. Each comes with a concrete Pinterest story: a #how-i-ai Slack channel that grew to 1,200+ members, performance audits that drove 30%+ speed-ups on pages he didn't own, and a declarative developer-experience metrics framework with red, yellow and green thresholds that other teams adopted.

## Key takeaways

- Staff impact is building things that make others do more: a channel, an audit or a measurement system that keeps working without you, not more of your own code.
- When you find a problem in another team's area, bring the cost and the fix: "the search response is 500KB, trimming fetched fields and normalising it could show results 100ms sooner" gets action where "the payload is large" gets ignored.
- Give every metric a red/yellow/green threshold (for example CI under 12 minutes green, 12-18 yellow, over 18 red) so vague complaints become prioritised OKR work; base thresholds on industry percentiles and developer feedback.
- Connect three layers of metrics: what teams directly control (build time, test pass rate), what developers feel (CI duration, tooling friction) and what leadership watches (a DX index).
- Make reporting declarative and self-serve (one config object per metric, weekly pipeline, Monday Slack report with regressions first, trends to a sheet) so other teams can onboard in a day.
- Expanding surface area can start small: create a shared space, seed it with value and let opportunities (exec demos, company-wide standards groups) follow.

## Links

- [The Multiplier Mindset (O'Reilly early release)](https://www.oreilly.com/library/view/the-multiplier-mindset/0642572310509/) — Ojstersek's book on moving from senior engineer to tech leader in the AI era, with eight multiplier case studies. (not read: fetch limit)
- [High Growth Engineer](https://read.highgrowthengineer.com) — Jordan Cutler's newsletter on engineering career growth. (not read: fetch limit)

## Packages and tools

- [Buildkite](https://buildkite.com) — CI system whose pipeline durations fed the DX metrics · area: devops-infra
- [Honeycomb](https://www.honeycomb.io) — Observability platform used as one of the metric sources · area: observability
- [DX](https://getdx.com) — Developer-experience surveys and DX index used for the leadership-level metric · area: observability

## Worth learning next

- Defining developer-experience metrics with thresholds for a small backend team (CI time, deploy frequency, flaky tests)
- Writing a cross-team performance audit: user flow, trace, bottleneck, estimated gain, suggested fix

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-to-grow-from-senior-to-staff
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ea372523d8bfc3)
