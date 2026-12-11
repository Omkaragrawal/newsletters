---
title: "Software correctness & supply chain security, with Sean Allen"
source: "The Pragmatic Engineer"
date: 2026-11-10
topic: architecture
tags: [testing, isolation-levels, distributed-systems, supply-chain-security, technical-debt]
link: "https://newsletter.pragmaticengineer.com/p/software-correctness"
---

## Summary
An interview with Sean Allen, a Pony language contributor who works on software correctness at Antithesis, about building software that works without relying mainly on tests. He argues that strong type systems should make illegal states impossible to express, and that the testing that remains should be driven by well-designed workloads rather than random inputs. The email covers his views on languages, testing and workloads in depth; the later sections on quality gates, tech debt, supply chain security, garbage collection and up-front design appear only as a summary because the email is cut off.

## Key takeaways
- Correct software does what the business needs and doesn't page anyone at 2 a.m.; thinking in invariants makes that expectation explicit.
- ML-family features (sum types, pattern matching, exhaustive matching, as found in Rust) turn "forgot to handle the new case" bugs into compile errors.
- Tests check what you can't prove another way; push as much as possible into the type system first ("make illegal states unrepresentable").
- Property-based testing needs a designed workload (inputs plus validation); purely random operations rarely reach deep states like resharding or disk spill.
- The Bank Test moves money between accounts inside transactions while a reader checks that the total never changes, which exposes isolation bugs, especially under injected network and node faults (as in Jepsen).
- Quality should be built in from the start with feedback loops, not added as late CI "gates"; tech debt often never has to be repaid because popular systems get rewritten.
- There is no simple fix for supply chain attacks, because popular language ecosystems assume packages can be trusted.

## Worth learning next
- Property-based testing in Node.js with fast-check, including stateful model-based tests for a service or queue.
- Writing a Bank Test-style isolation check against Postgres or MySQL and comparing isolation levels.
- Discriminated unions with exhaustive switch checks in TypeScript to make illegal states unrepresentable.
