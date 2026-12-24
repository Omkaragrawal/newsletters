---
title: "How Spotify Ships to 675 Million Users Every Week Without Breaking Things"
source: "ByteByteGo"
date: 2026-04-08
topic: devops-observability
tags: [release-engineering, trunk-based-development, feature-flags, progressive-delivery, deployment]
link: "https://blog.bytebytego.com/p/how-spotify-ships-to-675-million"
gmail_thread: "19d6dbbbe5cf1b41"
---

## Summary

Follows one weekly Spotify app release from merge to 100% rollout: trunk-based development, a release branch cut after a week of nightly builds, regression testing, store submission on Monday, 1% on Tuesday and everyone on Wednesday. It explains the five rings of exposure, how feature flags separate deploying code from turning features on (using the Audiobooks launch as the example), the Release Manager Dashboard built on Backstage, and "the Robot", a state machine that advances releases automatically when rule-based conditions pass.

## Key takeaways

- Two-week cycle, weekly cadence: the version is bumped on main every Friday, the release branch is cut the next Friday and takes only critical fixes, while main keeps moving for next week. Over 95% of releases reach every user without problems.
- Five rings, each catching a different failure class: employees on nightly builds, external alpha testers, beta testers on the release branch, 1% of production users (large enough to be statistically meaningful; pause on severe issues), then 100%.
- Ship code dark behind backend flags for several releases, turn it on for employees first, then ramp by market and percentage; a bad feature can be switched off without a new release. Avoid stacking two big launches in one release so failures stay easy to diagnose.
- Normalise crash rates by actual usage so a rate means the same at 1,000 or 1,000,000 users; release criteria are a visible checklist (all commits built and green, no blocking bugs, all sign-offs, crash rates under threshold, enough real usage).
- The first dashboard queried about 10 source systems on every reload; caching and pre-aggregating every five minutes cut load to about eight seconds at negligible cost.
- Automate predictable transitions, keep judgment for humans: the Robot (seven states, including paused and cancelled) submits builds and starts the 1% rollout even at 3 AM, saving about eight hours per cycle; severity and scheduling calls stay with the Release Manager.
- Small, frequent releases make killing a bad one cheap (a week, not a quarter), so teams are more willing to cancel than push through.

## Links

- [A behind-the-scenes look at how we release the Spotify app (Part 1)](https://engineering.atspotify.com/2025/4/how-we-release-the-spotify-app-part-1) — Spotify's own walk-through of the weekly release cycle and the Release Manager's role, used as the main source. (not read: fetch limit)
- [How we release the Spotify app: a look under the hood (Part 2)](https://engineering.atspotify.com/2026/2/how-we-release-the-spotify-app-part-2) — Follow-up on the dashboard and release automation behind the process. (not read: fetch limit)
- [Branching (version control)](https://en.wikipedia.org/wiki/Branching_(version_control)) — Background on branches, release branches and trunk-based work. (not read: fetch limit)
- [Feature Toggles (aka Feature Flags)](https://martinfowler.com/articles/feature-toggles.html) — Long-form guide to toggle types, how long they live and how to manage them. (not read: fetch limit)

## Packages and tools

- [Backstage](https://github.com/backstage/backstage) — Spotify's open-source developer portal; the Release Manager Dashboard is a plugin on it · area: devops-infra

## Worth learning next

- Progressive delivery for backend services: canaries, percentage rollouts and automatic pause on error budgets.
- Modelling a deploy pipeline as an explicit state machine with guard conditions.
- Feature-flag hygiene: ownership, expiry and cleanup of stale flags.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-spotify-ships-to-675-million
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d6dbbbe5cf1b41)
