---
title: "Formal methods with Hillel Wayne"
source: "The Pragmatic Engineer"
date: 2026-07-29
topic: architecture
tags: [formal-methods, property-based-testing, distributed-systems, concurrency, podcast]
link: "https://newsletter.pragmaticengineer.com/p/formal-methods-with-hillel-wayne"
gmail_thread: "19faeb5876d5fe42"
---

## Summary

Gergely Orosz talks with Hillel Wayne, a formal methods consultant and author, about whether AI will make formal verification mainstream. They compare software engineering with traditional engineering (from Hillel's Crossover Project interviews), walk through TLA+ and other tools, discuss why distributed systems are hard to reason about, and look at where formal methods pay off. Hillel's view: formal methods stay niche, property-based testing is what most engineers should adopt, and AI will raise formal-methods use somewhat without making it common.

## Key takeaways

- Most engineers should adopt property-based testing (define properties, let the tool throw thousands of generated inputs at the code) and stop there; full formal methods are a niche tool.
- TLA+ models a system as a state machine, enumerates every reachable state from the initial one and checks properties you defined upfront, so race conditions show up the moment you run the checker instead of months later in production.
- AWS found a design bug with TLA+ whose shortest error trace was 35 steps; it had passed design review, code review and extensive testing.
- Real-world specs are the hard part: even "find the file with the most lines" raises questions about newline encodings, unreadable files and symlinks, which is why formal methods cost so much for the last 1% of cases.
- AI will not make formal verification mainstream, but moving industry use from about 0.1% to 0.3% would still be big; people who succeed at AI-generated specs tend to already be formal-methods experts.
- Time-of-check to time-of-use (TOCTOU) bugs, such as checking a balance and then withdrawing, are a category worth designing against explicitly.
- Software lacks "fundamentals" books other fields have (there is no standard book on versioning an API), and most variability in software (versions, API drift, integration bugs) is self-inflicted rather than inherent in the materials.

## Links

### Pragmatic Engineer deep dives

- [How to debug large, distributed systems: Antithesis](https://newsletter.pragmaticengineer.com/p/antithesis) — Deep dive on Antithesis's deterministic simulation testing for finding distributed-systems bugs. (not read: fetch limit)
- [How AWS S3 is built](https://newsletter.pragmaticengineer.com/p/how-aws-s3-is-built) — Earlier episode on how S3 is engineered, including its use of formal methods. (not read: fetch limit)
- The issue also links deep dives on paying down tech debt, how Big Tech does QA, bug management that works and resiliency in distributed systems (only tracking links in the email).

### Mentioned in the episode

- [Hillel Wayne's newsletter](https://buttondown.com/hillelwayne) — Hillel's newsletter on formal methods, software history and programming. (not read: fetch limit)
- [Hillel Wayne's website](https://www.hillelwayne.com) — Hillel's essays, talks and TLA+ material. (not read: fetch limit)
- [The Crossover Project](https://www.hillelwayne.com/tags/crossover-project) — Essay series from interviews with people who worked in both traditional and software engineering. (not read: fetch limit)
- [Real Software Engineering (Glenn Vanderburg)](https://vanderburg.org/blog/series/real-software-engineering) — Blog series arguing software engineering is real engineering, just different in method. (not read: fetch limit)
- [New Austrian tunneling method](https://en.wikipedia.org/wiki/New_Austrian_tunneling_method) — Tunnelling approach that adapts the design to observed ground behaviour, used as an example of iterative engineering. (not read: fetch limit)
- [The Design of Everyday Things](https://www.amazon.com/dp/0465050654) — Don Norman's classic on usability and design. (not read: fetch limit)
- [The First Snap-Fit Handbook](https://www.amazon.com/dp/1569902798) — A 500-page reference on plastic snap-fit clips, Hillel's example of fields documenting even mundane fundamentals. (not read: fetch limit)
- [Use of Formal Methods at Amazon Web Services](https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf) — The AWS paper on using TLA+ for DynamoDB, S3 and other systems, including the 35-step bug. (not read: fetch limit)
- [Common Sense Computing](https://link.springer.com/chapter/10.1007/978-3-642-04391-8_33) — Book chapter on common-sense reasoning in AI, from the Society of Mind line of work. (not read: fetch limit)
- [Time-of-check to time-of-use](https://en.wikipedia.org/wiki/Time-of-check_to_time-of-use) — Explains the race between checking a condition and acting on it. (not read: fetch limit)
- [The Coming AI Revolution in Distributed Systems](https://zfhuang99.github.io/github%20copilot/formal%20verification/tla+/2025/05/24/ai-revolution-in-distributed-systems.html) — Post on using AI assistants to write TLA+ specs for distributed protocols. (not read: fetch limit)
- [CRAQ.tla (lamport-agent)](https://github.com/zfhuang99/lamport-agent/blob/main/spec/CRAQ/CRAQ.tla) — An AI-assisted TLA+ spec of the CRAQ chain-replication protocol. (not read: fetch limit)
- [Lamport Agent: AI-assisted formal specification](https://zfhuang99.github.io/github%20copilot/formal%20verification/tla+/2025/11/14/lamport-agent.html) — Follow-up post on an agent workflow for writing TLA+ specs. (not read: fetch limit)
- [My EuroSys 2026 paper is obsolete](https://claudiacauli.com/2026/03/08/my-eurosys-2026-paper-is-obsolete) — A researcher on AI overtaking their formal-methods research before publication. (not read: fetch limit)
- [Situated Software (Clay Shirky, 2004)](https://gwern.net/doc/technology/2004-03-30-shirky-situatedsoftware.html) — Essay on software built for a specific small group rather than for scale. (not read: fetch limit)
- [I formally modeled Dreidel for no good reason](https://buttondown.com/hillelwayne/archive/i-formally-modeled-dreidel-for-no-good-reason) — Hillel models the dreidel game formally as a playful example. (not read: fetch limit)
- [Formally modeling dreidel, the sequel](https://buttondown.com/hillelwayne/archive/formally-modeling-dreidel-the-sequel) — The follow-up model. (not read: fetch limit)
- [LLMs are bad at vibing specifications](https://buttondown.com/hillelwayne/archive/llms-are-bad-at-vibing-specifications) — Hillel on why LLM-written formal specs tend to be wrong without expert guidance. (not read: fetch limit)
- [Logic for Programmers](https://leanpub.com/logic) — Hillel's book on applying logic to everyday programming. (not read: fetch limit)
- [Engineering a Safer World](https://www.amazon.com/dp/0262533693) — Nancy Leveson's book on systems thinking for safety. (not read: fetch limit)
- [The following can all be true (Hillel on LinkedIn)](https://www.linkedin.com/posts/hillel-wayne_the-following-can-all-be-true-1-vibe-coders-share-7341040573711073281-3V8C) — Hillel's 2025 post with predictions on AI's impact on software jobs. (not read: failed)
- [The third golden age of software engineering, with Grady Booch](https://newsletter.pragmaticengineer.com/p/the-third-golden-age-of-software) — Earlier episode on AI as a new era for software engineering. (not read: fetch limit)
- [Data and Reality](https://www.amazon.com/dp/1935504215) — William Kent's book on how data models simplify messy reality. (not read: fetch limit)
- [Debugging: The 9 Indispensable Rules](https://www.amazon.com/Debugging-Indispensable-Software-Hardware-Problems/dp/0814474578) — David Agans's classic set of debugging rules. (not read: fetch limit)

## Packages and tools

- [TLA+](https://github.com/tlaplus) — Leslie Lamport's formal specification language and model checker for concurrent and distributed systems. · area: testing
- [Alloy](https://alloytools.org) — Declarative modelling language and analyser for software structures. · area: testing
- [P](https://github.com/p-org/P) — Language for formal modelling and analysis of distributed systems, used at AWS. · area: testing
- [Quint](https://quint.sh) — Modern specification language with TLA+ semantics and a friendlier syntax. · area: testing
- [PRISM](https://www.prismmodelchecker.org) — Probabilistic model checker. · area: testing
- [NuSMV](https://nusmv.fbk.eu/) — Symbolic model checker. · area: testing
- [Event-B](https://eventb-soton.github.io/en-us) — Formal method for system-level modelling with refinement. · area: testing
- [mCRL2](https://mcrl2.org/web/index.html) — Toolset for modelling and verifying concurrent processes. · area: testing
- [KeYmaera X](https://keymaerax.org) — Theorem prover for hybrid (cyber-physical) systems. · area: testing
- [Dafny](https://dafny.org) — Verification-aware programming language. · area: testing
- [OpenJML](https://www.openjml.org) — Verification tooling for Java Modeling Language specs. · area: testing
- [Frama-C](https://frama-c.com) — Analysis and verification platform for C code. · area: testing
- [SPARK (Ada)](https://www.adacore.com/languages/spark) — Formally verifiable subset of Ada. · area: testing
- [Antithesis](https://antithesis.com/) — Sponsor: deterministic simulation testing with aggressive fault injection. · area: testing

## Worth learning next

- Property-based testing in Node.js with fast-check, starting with invariants in a webhook or payment pipeline.
- A small TLA+ or Quint model of a retry/idempotency flow to see race conditions found by a model checker.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/formal-methods-with-hillel-wayne
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19faeb5876d5fe42)
