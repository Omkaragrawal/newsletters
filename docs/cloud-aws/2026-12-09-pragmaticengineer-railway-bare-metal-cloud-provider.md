---
title: "Building a bare-metal cloud provider with 48 people: Railway"
source: "The Pragmatic Engineer"
date: 2026-12-09
topic: cloud-aws
tags: [bare-metal, cloud-infrastructure, formal-verification, incident-response, engineering-culture]
link: "https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider"
---

## Summary

Podcast takeaways from Railway's founder on how a team of under 50 runs its own bare-metal cloud for over 5 million users. Topics include the economics of leaving GCP for owned racks, designing fully redundant hardware so no engineers are needed on site, a shift to Rust with formal verification, lessons from an October security breach, and how the team onboards and works with AI agents.

## Key takeaways

- Server payback: conventional wisdom says about 4 years, but at Railway's pricing it was about 2.5 months (longer now as hardware prices rise); repeated GCP outages triggered the move.
- Racks are designed with double or triple redundancy (NICs, PSUs, storage) so data centres run remotely; pulling a live production cable caused no impact.
- About 70% of Railway users are now AI agents (5% in January), helped by a Stack Overflow-style public support forum that models were trained on.
- Rust is preferred because the compiler catches more errors inside the agent validation loop; they verify distributed systems with TLA+, Stateright and Antithesis, including a custom Rust filesystem (NVMe write, peer quorum, then NAS copy).
- After the breach: continuously attack your own code with models before attackers do, strip unnecessary access, and prefer broad public disclosure.
- Systems at hypergrowth companies now need to last 6-9 months for 1-2 orders of magnitude of growth (versus 18 months before); write many more tests since they are nearly free. Standout engineers show taste, structure and agency.

## Worth learning next

- Cloud versus bare-metal cost modelling (payback period, utilisation, redundancy overhead).
- Deterministic simulation testing and TLA+ basics for distributed backend components.
