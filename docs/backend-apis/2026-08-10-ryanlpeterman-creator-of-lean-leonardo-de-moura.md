---
title: "Creator of Lean: Handwritten Math Will Change Dramatically | Leonardo de Moura"
source: "The Peterman Pod"
date: 2026-08-10
topic: backend-apis
tags: [formal-verification, lean, property-based-testing, ai-generated-code, podcast, interviews]
link: "https://www.developing.dev/p/creator-of-lean-the-end-of-handwritten"
gmail_thread: "19febccfba76a0bc"
---

## Summary

A podcast interview, with full transcript in the email, with Leonardo de Moura, creator of the Lean proof assistant and earlier of the Z3 SMT solver (now at AWS). He explains how Lean lets you write code, state properties about it and get machine-checked proofs, and how C or Rust programs are verified by translating them into Lean. He argues that AI now writes and maintains proofs well enough to make formal verification practical beyond safety-critical code. Other topics: Lean's role in AI maths results (IMO medals, a million-line formal proof for a conjecture), when formalising software is worth it, why Z3's push-button approach could find bugs but not prove their absence, the pain of making Lean self-hosting, dependent types versus higher-order logic, and the nonprofit's push to make Lean a mainstream verified programming language.

## Key takeaways

- Tests show bugs are present, proofs show they are absent: with AI writing and repairing proofs, a spec plus proofs is becoming a practical superset of a test suite. A colleague had AI translate zlib from C to Lean, pass zlib's tests and prove decompress(compress(x)) = x, in about a week.
- A slow, obviously-correct program is a valid specification: write the naive version, then ask the AI for an optimised version plus a proof that the two are equivalent. Proofs make bold optimisations safe because you no longer have to inspect AI-optimised code for regressions.
- The costly part of formal verification was never the spec but writing and maintaining proofs as code changes (often about 10x the effort of the code itself); AI removes most of that maintenance pain, which is why de Moura expects it to spread beyond critical components.
- Two ways to verify code in another language: shallow embedding (translate it, e.g. Rust to Lean with the Aeneas tool) or deep embedding (model the language's semantics in Lean and reason about programs as data). Proofs must stay modular to scale, even when AI writes them.
- Z3 versus Lean: an SMT solver is push-button and great for finding bug-triggering inputs over bounded paths, but on non-trivial properties it times out or suffers "proof instability" (reordering a formula breaks a proof). Lean's step-by-step tactic proofs are controllable, which is also what lets AI drive them.
- Only Lean's small kernel (about 5,000 lines for a fast one) must be trusted, since proof checking is type checking; independent kernels in other languages re-check exported proofs.
- Formalise when code is safety-critical or when you don't fully understand it; the process deepens understanding. Learning Lean is now fastest with an AI agent beside the editor and Infoview.

## Links

### Intro

- [AlphaProof: AI solves IMO problems at silver-medal level](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/) — DeepMind's AlphaProof and AlphaGeometry 2 solved 4 of 6 problems at IMO 2024 for 28 of 42 points, one point short of gold; AlphaGeometry 2 solved 83% of 25 years of IMO geometry problems.
- [Ten advances in mathematics (OpenAI)](https://openai.com/index/ten-advances-in-mathematics/) — OpenAI's release of AI-generated results on open maths problems, which the interview notes Lean is used to formally verify. (not read: fetch limit)
- [Amazon is investing in the Lean-focused research organization](http://amazon.science/news/amazon-is-investing-in-the-lean-focused-research-organization) — Amazon's announcement of funding for the Lean nonprofit, aimed at pushing Lean as a language for software and hardware verification. (not read: fetch limit)
- [Leonardo de Moura (LinkedIn)](https://www.linkedin.com/in/leonardo-de-moura-26a27b5/) — The guest's profile. (not read: failed)
- [Episode on YouTube](https://youtu.be/KzdYKeAqWhY) — The full video interview with chapters. (not read: failed)
- [Episode on Spotify](https://open.spotify.com/episode/34dbrI4zjw94K2R4S43BI3) — Audio version. (not read: failed)
- [The Peterman Pod on Apple Podcasts](https://podcasts.apple.com/us/podcast/the-peterman-pod/id1777363835) — The show's podcast page. (not read: failed)

### Background references in the transcript

- [Edsger W. Dijkstra](https://en.wikipedia.org/wiki/Edsger_W._Dijkstra) — Source of the opening quote that testing shows the presence of bugs, never their absence. (not read: fetch limit)
- [Lean (proof assistant)](https://en.wikipedia.org/wiki/Lean_(proof_assistant)) — The functional language and proof assistant built on dependent type theory that the episode is about. (not read: fetch limit)
- [Rust](https://en.wikipedia.org/wiki/Rust_(programming_language)) — Used as the example of translating code into Lean for verification. (not read: fetch limit)
- [Dependent type](https://en.wikipedia.org/wiki/Dependent_type) — Types that depend on values; through the Curry-Howard correspondence they let languages such as Agda, Idris and Lean express logical statements as types and catch errors at compile time.
- [Rocq](https://en.wikipedia.org/wiki/Rocq) — The other major dependent-type proof assistant (formerly Coq) named alongside Lean. (not read: fetch limit)
- [Haskell](https://en.wikipedia.org/wiki/Haskell) — The functional language de Moura says Lean feels closest to. (not read: fetch limit)
- [Higher-order logic](https://en.wikipedia.org/wiki/Higher-order_logic) — The simpler logic de Moura first considered; he argues it can't treat abstract structures (groups, rings) as first-class values the way dependent types can. (not read: fetch limit)
- [Jeremy Avigad](https://en.wikipedia.org/wiki/Jeremy_Avigad) — Lean's first user, who persuaded de Moura to choose dependent type theory to attract research mathematicians. (not read: fetch limit)
- [Harmonic](https://en.wikipedia.org/wiki/Harmonic_(company)) — An AI maths startup that reached IMO gold-level results using Lean. (not read: fetch limit)

## Packages and tools

- [Lean](https://lean-lang.org/) — Functional language and proof assistant with machine-checked proofs, implemented in Lean · area: testing
- [Z3](https://github.com/Z3Prover/z3) — Microsoft Research SMT solver for constraint solving, test generation and bug finding · area: testing
- [Lake](https://github.com/leanprover/lean4/tree/master/src/lake) — Lean's build system and package manager (its Cargo) · area: build-tooling
- [Mathlib](https://github.com/leanprover-community/mathlib4) — Lean's large mathematical library, needed even to state most problems · area: utilities
- [Aeneas](https://github.com/AeneasVerif/aeneas) — Translates Rust programs into Lean so their properties can be proved · area: testing
- [Verso](https://github.com/leanprover/verso) — Documentation authoring system written in Lean · area: build-tooling
- [Veil](https://github.com/verse-lab/veil) — Lean-embedded language for protocol verification · area: testing
- [Lean Verbose](https://github.com/PatrickMassot/verbose-lean4) — Lean extension that lets proofs be written as structured English or French for teaching · area: utilities
- [Rocq](https://rocq-prover.org/) — Dependent-type proof assistant (formerly Coq) · area: testing
- [seL4](https://sel4.systems/) — Microkernel verified by hand before AI, cited as a costly milestone · area: security

## Worth learning next

- Property-based testing in Node.js (e.g. fast-check) as a step toward writing specs, then try stating one property in Lean.
- Using a naive reference implementation as an oracle when asking an AI to optimise or rewrite a hot path.
- Where an SMT solver (Z3 via its JS bindings) can check invariants in config or access-control rules.

## Source

- Issue on the web: https://www.developing.dev/p/creator-of-lean-the-end-of-handwritten
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19febccfba76a0bc)
