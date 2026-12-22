---
title: "TLA+ for Consensus Verification"
source: "System Design Primer"
date: 2026-12-21
topic: system-design
tags: [formal-methods, formal-verification, consensus, distributed-systems, testing]
link: "https://systemdesignprimer.substack.com/p/tla-for-consensus-verification"
gmail_thread: "1a2980c57e24c59a"
---

## Summary

Consensus bugs live in rare interleavings of events across machines, not in individual lines of code, so unit tests and even chaos testing miss them. The lesson explains how a TLA+ spec (Init, Next, an invariant) turns a protocol into a state graph that the TLC model checker explores exhaustively, where model checking stops and proof (TLAPS, inductive invariants) begins, how to read a counterexample trace, and the three traps teams fall into.

## Key takeaways

- TLA+ checks your design, not your code: describe what can happen and the checker finds the scenarios. The safety promise of single-value consensus fits in one line: any two chosen values are equal.
- TLC searches breadth-first, so the counterexample it prints is the shortest sequence of steps that breaks the invariant, a short story you can debate with the team.
- Model checking covers a small, finite world (say 3 nodes, 2 ballots, 2 values) completely; trusting it for bigger clusters is the "small scope hypothesis". Only an inductive invariant checked by TLAPS proves it for any size; Apalache (SMT-based) sits in between.
- Vacuous pass trap: if TLC finds no error, deliberately remove a safeguard and confirm it now fails; otherwise the spec or invariant isn't testing what you think.
- Liveness checks need fairness assumptions, and a wrong one makes the result meaningless; safety ("nothing bad happens") is the easier, more valuable first check.
- The spec drifts from the code unless you close the gap with trace validation (replay real logs against the spec) or tests generated from spec states.
- If billions of distinct states pile up and the queue keeps growing, shrink parameters or declare symmetry (swapping node names gives no new state).

## Links

- [TLA+ for Consensus Verification](https://systemdesignprimer.substack.com/p/tla-for-consensus-verification) — The lesson itself, read from the email; it links back to the earlier Quorum Intersection lesson and ahead to paid lessons on deterministic simulation testing and trace validation.

## Packages and tools

- [TLA+ tools (TLC)](https://github.com/tlaplus/tlaplus) — The TLA+ specification language tools, including the TLC explicit-state model checker. · area: testing
- [Apalache](https://github.com/apalache-mc/apalache) — Symbolic model checker for TLA+ that uses an SMT solver to handle larger parameters to a bounded depth. · area: testing
- [TLAPS](https://github.com/tlaplus/tlapm) — The TLA+ proof system, which mechanically checks proofs such as inductive invariants. · area: testing

## Worth learning next

- Write a small TLA+ spec for a Kafka consumer offset-commit or leader-election flow you already run, and check one safety invariant with TLC.
- Deterministic simulation testing, the natural next step for exploring real code, timers and crashes.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/tla-for-consensus-verification
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2980c57e24c59a)
