---
title: "Deterministic Simulation Testing: When Chaos Engineering Isn't Enough"
source: "The Backend Developers"
date: 2026-11-18
topic: devops-observability
tags: [deterministic-simulation-testing, chaos-engineering, testing, distributed-systems, reliability]
link: "https://thebackenddevelopers.substack.com/p/deterministic-simulation-testing"
---

## Summary

Argues that chaos engineering is good at showing a system can break but poor at reproducing how, and presents Deterministic Simulation Testing (DST) as the complement: run real production code inside a simulator that controls every source of nondeterminism so failures replay exactly from a seed. It covers FoundationDB and TigerBeetle as reference users, the tooling landscape (Antithesis, Jepsen, newer libraries), the economics, and a small Python simulator demonstrating a reproducible lost-update bug.

## Key takeaways

- Chaos engineering asks "does it survive?"; DST asks "can I replay the exact moment it didn't?".
- DST routes clock, network, randomness and scheduling through a simulator: virtual clocks, time compression, seeded RNGs and systematic exploration of interleavings.
- It tests the real code, not mocks; the same seed reproduces the same failure every time, turning rare races into regression tests.
- It works best when systems are designed for simulation from the start; FoundationDB spent ~18 months on its framework. Antithesis offers a deterministic hypervisor to retrofit existing binaries.
- Chaos engineering's real costs are infrastructure, skills and production risk; DST is a larger upfront investment but cheaper to keep running.
- Recommended hybrid: chaos engineering to surface issues in production, DST to reproduce and fix them.

## Worth learning next

- Make Node.js services simulation-friendly by injecting clock, random and network dependencies.
- Jepsen reports for databases and queues you use (Postgres, Kafka, Redis).
