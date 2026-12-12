---
title: "Deterministic Simulation Testing: When Chaos Engineering Isn't Enough"
source: "The Backend Developers"
date: 2026-11-18
topic: devops-observability
tags: [deterministic-simulation-testing, chaos-engineering, testing, distributed-systems, reliability]
link: "https://thebackenddevelopers.substack.com/p/deterministic-simulation-testing"
gmail_thread: "1a1ebf4e4c347307"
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

## Links

- [Distributed Systems: Testing and Chaos Engineering](https://andrewaltimit.github.io/Documentation/docs/distributed-systems/testing-distributed-systems.html) — A guide to finding bugs in distributed systems, covering chaos engineering, property-based and deterministic simulation testing, model checking and Jepsen-style consistency checks, and why the techniques work best combined.
- [Chaos Testing vs Simulation](https://pierrez.github.io/moonpool/part3-building/06-chaos-vs-simulation.html) — A chapter from the moonpool Rust framework docs comparing chaos engineering on real systems with seeded deterministic simulation that makes every failure replayable, and arguing the two are complementary.
- [Testing Distributed Systems: Chaos Engineering, Integration, and Simulation](https://distributedsystemauthority.com/distributed-system-testing/) — An overview of chaos engineering, integration testing and simulation for multi-node systems, why unit tests miss partitions and partial failures, and a step-by-step chaos experiment process.
- [The chaos sandbox: engineering determinism into distributed system testing](https://blog.alexis-carbillet.com/blog/2026/06/15/the-chaos-sandbox-engineering-determinism-into-distributed-system-testing/) — A blog post on making fault-injection tests deterministic. (summary from the article)
- [Deterministic Simulation Testing (DST) in 2026: The Complete Guide](https://www.tenzed.com/blog/deterministic-simulation-testing-dst-distributed-systems-guide-2026) — Tenzed's guide to the building blocks of deterministic simulation testing (virtual time, a deterministic scheduler, simulated network and disk faults and a single seed), with a TypeScript harness example.
- [Deterministic Simulation Testing: Finding Distributed Systems Bugs](https://mohakchugh.is-a.dev/blog/deterministic-simulation-testing/) — Mohak Chugh explains how deterministic simulation testing runs a whole cluster in one seeded process so failures can be replayed exactly, traces the idea from FoundationDB to TigerBeetle and Antithesis, and covers its limits.
- [What's the big deal about Deterministic Simulation Testing?](https://notes.eatonphil.com/2024-08-20-deterministic-simulation-testing.html) — Phil Eaton explains DST as running all of a system's nodes in one single-threaded process with controlled randomness, time and injected faults, so a bug can be replayed from its seed. He also lists the limits: code must be built for dependency injection and async I/O, results depend on the test workload, external integrations are hard to cover, and seeds stop reproducing once code changes.
- [Deterministic Simulation Testing (Alpha Insights)](https://slavakurilyak.com/posts/deterministic-simulation-testing) — An essay contrasting deterministic simulation testing with chaos testing, using TigerBeetle's VOPR simulator to show a workflow of running many seeds, replaying and minimising failures, and keeping them as regression tests.
- [A Deterministic Simulation Testing (DST) primer](https://www.amplifypartners.com/blog-posts/a-dst-primer-for-unit-test-maxxers) — Amplify Partners' primer on running real code in a repeatable simulated environment, how FoundationDB and others use it and its limits, with a profile of Antithesis, in which the firm is an investor.
- [Protocol-Aware Deterministic Simulation Testing](https://tigerbeetle.com/blog/2026-08-20-protocol-aware-dst) — TigerBeetle describes a simulator that checks safety and liveness invariants inside each replica's consensus and storage state, not only at the database API. Examples include checking that write-ahead logs match across replicas, storage stays byte-identical, and replicas repair locally or fetch only the blocks they are missing.
- [Deterministic Simulation Testing in Rust: A Theater of State Machines](https://www.polarsignals.com/blog/posts/2025/07/08/dst-rust) — Polar Signals explains how it designed its new Rust database as single-threaded state machines talking through messages, so a central bus controls time, concurrency, randomness and fault injection in simulation.
- [How we use formal modeling, lightweight simulations, and chaos testing](https://www.datadoghq.com/blog/engineering/formal-modeling-and-simulation/) — Datadog describes how it used TLA+ models, simulations of node loss and chaos tests while designing Courier, its multi-tenant message queue, and what each method caught, such as a message-loss gap and throughput swings.
- [Diving into FoundationDB's Simulation Framework](https://pierrezemb.fr/posts/diving-into-foundationdb-simulation/) — Explains how FoundationDB's simulator runs the whole cluster in one deterministic process. (not read: failed)
- [Antithesis driven testing](https://sqlsync.dev/posts/antithesis-driven-testing/) — Carl Sverre on testing Graft, his open-source storage engine, with Antithesis's deterministic hypervisor, covering fault injection and guided exploration, and the recovery and cache bugs it found.
- [How to debug large, distributed systems: Antithesis](https://newsletter.pragmaticengineer.com/p/antithesis) — The Pragmatic Engineer's deep dive on the history of debugging and on Antithesis, which runs software in a deterministic, fault-injecting environment so any bug can be replayed, including where the approach is overkill.

## Packages and tools

- [Antithesis](https://antithesis.com/) — Deterministic hypervisor platform that runs existing binaries under controlled, replayable conditions. · area: testing
- [Jepsen](https://jepsen.io/) — Fault-injection and consistency-checking framework for distributed databases. · area: testing
- [FoundationDB](https://www.foundationdb.org/) — Distributed database famous for its built-in deterministic simulation framework. · area: databases-orms
- [TigerBeetle](https://tigerbeetle.com/) — Financial transactions database built around deterministic simulation testing. · area: databases-orms
- [Chaos Monkey](https://github.com/Netflix/chaosmonkey) — Netflix tool that randomly terminates instances, the classic chaos engineering example. · area: testing
- [blanket](https://pypi.org/project/blanket/) — Larry Hastings's Python library for deterministic testing of multithreaded code. · area: testing

## Worth learning next

- Make Node.js services simulation-friendly by injecting clock, random and network dependencies.
- Jepsen reports for databases and queues you use (Postgres, Kafka, Redis).

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/deterministic-simulation-testing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ebf4e4c347307)
