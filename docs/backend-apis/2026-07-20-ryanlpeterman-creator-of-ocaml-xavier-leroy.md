---
title: "Creator of OCaml: Functional Programming, Formal Verification, Programming Languages | Xavier Leroy"
source: "The Peterman Pod"
date: 2026-07-20
topic: backend-apis
tags: [ocaml, formal-verification, functional-programming, garbage-collection, programming-languages, ai-generated-code]
link: "https://www.developing.dev/p/creator-of-ocaml-functional-programming"
gmail_thread: "19f7fa829e019de0"
---

## Summary

Ryan Peterman interviews Xavier Leroy, creator of OCaml and leader of CompCert, a C compiler proven correct with the Rocq (formerly Coq) proof assistant. They compare OCaml with Rust and JavaScript, explain why manual memory management can beat garbage collection, cover type inference, what formal verification and proof assistants like Lean actually do, why OCaml's multicore support took until 2022, and how languages call each other. Leroy is sceptical of "almost correct" LLM code: writing code may be cheap, but checking it is not, and he sees machine-checked proofs as the most promising way to trust AI output. He closes with book picks and advice to get a broad CS background.

## Key takeaways

- "Every new line of code is a liability": LLMs cut the cost of writing code, not of testing, verifying and maintaining it, and there isn't enough human time to review AI output at volume.
- AI-written proofs in a formal language (Lean) can be rechecked by a machine, but watch for the AI quietly changing the statement or definitions, and for specs with unsatisfiable preconditions that make any body "verify".
- Garbage collection costs roughly 10 to 30% runtime overhead in some workloads; short-lived objects are cheap (they die before the next GC), long-lived structures are scanned repeatedly, so stack-allocating short-lived data wins less than expected.
- A trick from the Ensemble network stack: run GC while packets are in flight, when the program would be idle anyway; a low-latency GC is what made OCaml viable for systems work and Jane Street's trading stack.
- Formal methods prove properties for all inputs (never crashes, array accesses in bounds, no data leaks, bounded float error), which testing can't; CompCert proves the compiler never miscompiles, and seL4 verifies about 8,000 lines of microkernel C.
- Leroy prefers message passing to shared-memory concurrency ("breaking into your neighbour's house and moving the furniture"); adding multicore meant rewriting OCaml's allocator and GC to work concurrently without a global lock.
- JavaScript's fully dynamic semantics (redefinable method invocation, call-stack introspection) make programs fragile and hard to secure, though it hides a small Lisp-like functional core.

## Links

- [Episode on YouTube](https://youtu.be/9Cswiqrq6So) — The full video interview, with timestamped chapters. (not read: failed)
- [Xavier Leroy](https://en.wikipedia.org/wiki/Xavier_Leroy) — French computer scientist at the Collège de France, main developer of OCaml, leader of CompCert and original author of LinuxThreads.
- [CompCert](https://en.wikipedia.org/wiki/CompCert) — A C compiler for a C99-based dialect and five architectures whose correctness is mechanically proven in Rocq; its code performs near GCC at -O1, under a noncommercial licence.
- [OCaml](https://en.wikipedia.org/wiki/OCaml) — The functional-plus-imperative language discussed throughout, with a predictable cost model and low-latency GC. (not read: fetch limit)
- [How to Design Programs](https://en.wikipedia.org/wiki/How_to_Design_Programs) — Leroy's second book pick: a textbook by Felleisen, Findler, Flatt and Krishnamurthi that teaches a six-step design recipe starting from the data a program consumes and produces, free online, using Racket.
- [Structure and Interpretation of Computer Programs](https://en.wikipedia.org/wiki/Structure_and_Interpretation_of_Computer_Programs) — The classic MIT course and book that How to Design Programs modernises. (not read: fetch limit)

## Packages and tools

- [OCaml](https://ocaml.org/) — Statically typed functional language with full imperative features, effect handlers and multicore since 5.0 · area: runtime
- [CompCert](https://compcert.org/) — Formally verified optimising C compiler · area: build-tooling
- [Rocq](https://rocq-prover.org/) — Proof assistant (formerly Coq) used to verify CompCert · area: testing
- [Lean](https://lean-lang.org/) — Proof assistant and language used for machine-checked maths and, increasingly, AI-generated proofs · area: testing
- [OxCaml](https://github.com/oxcaml/oxcaml) — Jane Street's experimental OCaml variant adding Rust-inspired features such as stack allocation · area: runtime
- [MirageOS](https://mirage.io/) — Library operating system for building unikernels in OCaml · area: devops-infra
- [seL4](https://sel4.systems/) — Formally verified microkernel, used as a hypervisor · area: security
- [MLIR](https://mlir.llvm.org/) — LLVM compiler infrastructure for heterogeneous and tensor hardware, cited as progress on programming GPUs · area: build-tooling
- [Halide](https://halide-lang.org/) — Domain-specific language for fast image and tensor processing pipelines · area: build-tooling

## Worth learning next

- How V8's generational GC handles short- versus long-lived objects, and what that means for allocation patterns in Node.js services.
- Property-based testing as a lightweight step towards specifications for backend code.
- Message passing (Erlang, worker threads with postMessage, Kafka) versus shared memory for concurrency in your own systems.

## Source

- Issue on the web: https://www.developing.dev/p/creator-of-ocaml-functional-programming
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f7fa829e019de0)
