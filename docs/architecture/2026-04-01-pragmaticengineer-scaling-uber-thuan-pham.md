---
title: "Scaling Uber with Thuan Pham (Uber's first CTO)"
source: "The Pragmatic Engineer"
date: 2026-04-01
topic: architecture
tags: [microservices, monolith-decomposition, team-topologies, cto, hypergrowth, case-study]
link: "https://newsletter.pragmaticengineer.com/p/scaling-uber-with-thuan-pham-ubers"
gmail_thread: "19d49faec3bbd4ba"
---

## Summary

Podcast with Thuan Pham, Uber's first and longest-serving CTO (now CTO of Faire). He joined when Uber had about 40 engineers, 30,000 rides a day and outages several times a week, and over seven years stabilised the system, moved it from a monolith to microservices and scaled the organisation. The episode covers the program/platform team split, the Helix app rewrite, launching in China in five months instead of 18, Uber's in-house tooling, levelling, and how Faire uses AI. Gergely lists 14 takeaways in the mail.

## Key takeaways

- The program/platform split came before microservices: at around 100 engineers, an org split by backend, frontend and mobile slowed every feature into cross-team negotiation, so Uber regrouped into self-sufficient cross-functional program teams plus platform teams.
- Monolith decomposition at Uber was a survival move with one simple rule: anything new is built outside the monolith. It took about two years, and the monolith kept growing for a while before it shrank.
- Uber ran about 5,000 microservices in 2016 and about 4,500 in 2026: service count is not a measure of progress.
- Rewrites during hypergrowth are normal; each one buys another window of survival because the company is outrunning its architecture.
- Name services descriptively; whimsical names make a large system harder to navigate and slow onboarding.
- A CTO's main job, per Thuan: build high talent density and look 18 to 24 months ahead while the team handles the six-month problems.
- With AI agents ("swarm coding" at Faire) greenfield code is easy; the hard part is adding features to millions of lines of legacy code with existing dependencies.
- Career phases: maximum learning in the first 5 to 10 years, outsized impact (perhaps at a smaller company) as senior or staff, then teaching and bringing others along in leadership.

## Links

### Related Pragmatic Engineer deepdives

- [The Platform and Program Split at Uber: A Milestone Special](https://newsletter.pragmaticengineer.com/p/the-platform-and-program-split-at) — The first issue of the newsletter: how Uber organised into program teams owning user-facing outcomes and platform teams owning shared infrastructure; summary from the issue. (not read: fetch limit)
- [How Uber Built its Observability Platform](https://newsletter.pragmaticengineer.com/p/how-uber-built-its-observability-platform) — Deepdive into Uber's in-house monitoring and alerting stack built during hypergrowth; summary from the issue. (not read: fetch limit)
- [Uber's Crazy YOLO App Rewrite, From the Front Seat](https://blog.pragmaticengineer.com/uber-app-rewrite-yolo) — The Helix rider-app rewrite told by someone on the team, including the aggressive timeline; summary from the issue. (not read: fetch limit)
- [Hypergrowth startups: Uber and CloudKitchens with Charles-Axel Dein](https://newsletter.pragmaticengineer.com/p/high-growth-startups-uber-and-cloudkitchens) — Earlier episode on engineering in hypergrowth companies; summary from the issue. (not read: fetch limit)

### Uber engineering posts mentioned

- [Rewriting Uber Engineering: The Opportunities Microservices Provide](https://www.uber.com/blog/building-tincup-microservice-implementation) — Uber's own account of moving work out of the monolith into services; summary from the issue. (not read: fetch limit)
- [Up: Portable Microservices Ready for the Cloud](https://www.uber.com/blog/up-portable-microservices-ready-for-the-cloud) — Uber's platform for making services portable across its data centres and the cloud; summary from the issue. (not read: fetch limit)
- [The Uber Engineering Tech Stack, Part I: The Foundation](https://www.uber.com/blog/tech-stack-part-one-foundation) — Overview of the infrastructure layer under Uber's services; summary from the issue. (not read: fetch limit)
- [How Ringpop from Uber Engineering Helps Distribute Your Application](https://www.uber.com/blog/ringpop-open-source-nodejs-library) — Uber's open-source Node.js library for consistent-hash-ring sharding and membership; summary from the issue. (not read: fetch limit)

### Other mentions

- [Silicon Graphics](https://en.wikipedia.org/wiki/Silicon_Graphics) — Workstation company from Thuan's early career. (not read: fetch limit)
- [PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) and [MySQL](https://www.mysql.com) — Databases discussed in Uber's early scaling story. (not read: fetch limit)

## Packages and tools

- [Ringpop](https://github.com/uber-node/ringpop-node) — Uber's Node.js library for application-level sharding with a consistent hash ring and gossip membership · area: http-networking

## Worth learning next

- The strangler-fig approach to monolith decomposition ("new code lives outside") and how to measure when the monolith actually starts shrinking.
- Team topologies: stream-aligned (program) versus platform teams, and when to make the split.
- Consistent hashing and gossip membership as used by Ringpop.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/scaling-uber-with-thuan-pham-ubers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d49faec3bbd4ba)
