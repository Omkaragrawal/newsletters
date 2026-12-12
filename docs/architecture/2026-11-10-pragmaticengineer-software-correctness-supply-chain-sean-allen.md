---
title: "Software correctness & supply chain security, with Sean Allen"
source: "The Pragmatic Engineer"
date: 2026-11-10
topic: architecture
tags: [testing, isolation-levels, distributed-systems, supply-chain-security, technical-debt]
link: "https://newsletter.pragmaticengineer.com/p/software-correctness"
gmail_thread: "1a1c6022ebe15ab9"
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

## Links

- [Sense/Net](https://williamgibson.fandom.com/wiki/Sense/Net) — A William Gibson wiki entry on Sense/Net, the Neuromancer media consortium whose data library held the Dixie Flatline construct and which dominated the SimStim entertainment business.
- [CoRecursive podcast](https://corecursive.com/) — The homepage of CoRecursive, Adam Gordon Bell's podcast where each guest tells the story behind a piece of software, with episodes on topics like the birth of Unix and the history of SQLite.
- [How do I know it's working?](https://www.seantallen.com/posts/how-do-i-know-its-working/) — Sean argues that tests are only one means to the real goal of knowing a system works, so he designs around that question and prefers strong type systems that make whole classes of bugs impossible to write.
- [Jepsen](https://jepsen.io/) — The homepage of Jepsen, which tests distributed databases, queues and consensus systems against their documented safety claims, publishes free analyses and maintains an open-source testing library.
- [Surfing Complexity](https://surfingcomplexity.blog/) — Lorin Hochstein's blog on software, complex systems and incident analysis, with posts dissecting public outages and how safety measures and redundancy can create new failure modes.

## Packages and tools

- [Pony](https://www.ponylang.io/) — Actor-model programming language with a capabilities-based type system for data-race-free concurrency; Sean is a core contributor · area: runtime
- [Jepsen](https://github.com/jepsen-io/jepsen) — Framework for testing distributed databases for consistency bugs under faults · area: testing
- [Antithesis](https://antithesis.com/) — Deterministic simulation testing platform where Sean works on software correctness · area: testing
- [Rust](https://www.rust-lang.org/) — Systems language cited for a type system that rules out whole classes of bugs · area: runtime
- [OCaml](https://ocaml.org/) — ML-family language mentioned in the discussion of languages built for correctness · area: runtime

## Worth learning next
- Property-based testing in Node.js with fast-check, including stateful model-based tests for a service or queue.
- Writing a Bank Test-style isolation check against Postgres or MySQL and comparing isolation levels.
- Discriminated unions with exhaustive switch checks in TypeScript to make illegal states unrepresentable.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/software-correctness
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c6022ebe15ab9)
