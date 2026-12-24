---
title: "Creator of Scala: Comparing Languages And How AI Will Impact Them | Martin Odersky"
source: "The Peterman Pod (Ryan Peterman)"
date: 2026-08-31
topic: backend-apis
tags: [programming-languages, functional-programming, language-design, memory-safety, agent-safety, podcast]
link: "https://www.developing.dev/p/creator-of-scala-comparing-languages"
gmail_thread: "1a057f37d1b6052e"
---

## Summary

Ryan Peterman interviews Martin Odersky, creator of Scala, with a full transcript. Odersky explains why mostly-functional, statically typed code is a sweet spot for correctness, then compares Scala with Rust, Go, Zig and Python, covers how Scala runs on the JVM (plus JS, Wasm and Native), why compilers are hard, and why Twitter adopted Scala early. The longest section is about AI: as agents write more code, he expects types and interfaces to become the human-AI contract, and argues for capability tracking in the type system so agents provably can't leak secrets or keep access they were only lent. He also reflects on Scala's culture clashes and what he would do differently.

## Key takeaways

- If AI writes the code, review moves to interfaces and types: Odersky expects much stronger, hole-free type systems to act as a concise contract a human can check and an agent must obey.
- Memory safety is table stakes but not enough for agents; you also need capability safety, where a type must declare every capability (file, secret, network) a value holds, so it can't be hidden, kept past its scope or forged.
- Write about 95% of a program as pure values and functions and allow well-documented side effects in the last 5%; going fully pure (everything in monads) quickly gets inconvenient.
- Rust is, in his view, overused high up the stack where a garbage collector is fine; GC'd languages trade some memory and small pauses for much simpler code, while Rust and Zig fit embedded and tight-memory work.
- Scala 3 inlining is guaranteed (unlike optimiser inlining) and may not introduce new type errors after expansion, which avoids the C++ template error problem; Zig's comptime is the closest equivalent.
- Prompts should become first-class artefacts kept next to the code, so a change to the prompt can drive an incremental code change instead of a nondeterministic rewrite of code already reviewed.
- Lesson from Scala's history: shipping powerful abstractions all at once invited over-abstraction and culture fights; adding features later (as Go did with generics) can protect a community's style.
- He expects fewer, more highly qualified software engineers in ten years, needing more logic and maths to keep AI on track; recommends learning C then Rust, plus Lean or Rocq for an intuition of correctness, and SICP as the top book.

## Links

- [Martin Odersky (Wikipedia)](https://en.wikipedia.org/wiki/Martin_Odersky) — Biography of the EPFL professor who designed Scala and earlier worked on Java generics and the javac compiler. (not read: fetch limit)
- [Tracking Capabilities for Safer Agents](https://arxiv.org/abs/2603.00991) — Paper by Odersky and colleagues proposing that agents express their actions as Scala 3 code with capture checking instead of calling tools directly; capabilities are tracked statically, "local purity" stops sub-computations from leaking classified data, and experiments show agents can write such code with little loss in task performance while leaks and malicious side effects are blocked.
- [Episode on YouTube](https://youtu.be/LdN4sPWM-WY) — Video version of the interview. (not read: failed)
- [Episode on Spotify](https://open.spotify.com/episode/0EHxXlNhBNbZuXc876W52m) — Audio version. (not read: failed)
- [The Peterman Pod on Apple Podcasts](https://podcasts.apple.com/us/podcast/the-peterman-pod/id1777363835) — The podcast's Apple listing. (not read: failed)
- [Scala (Wikipedia)](https://en.wikipedia.org/wiki/Scala_(programming_language)) — Background on the language that fuses object-oriented and functional programming. (not read: fetch limit)
- [Zig (Wikipedia)](https://en.wikipedia.org/wiki/Zig_(programming_language)) — Background on the low-level language whose compile-time evaluation Odersky praises. (not read: fetch limit)
- [Rocq (Wikipedia)](https://en.wikipedia.org/wiki/Rocq) — The proof assistant (formerly Coq) he recommends for learning what program correctness means. (not read: fetch limit)
- [Pizza (Wikipedia)](https://en.wikipedia.org/wiki/Pizza_(programming_language)) — The Java superset Odersky built with Phil Wadler before Scala. (not read: fetch limit)
- [Just-in-time compilation (Wikipedia)](https://en.wikipedia.org/wiki/Just-in-time_compilation) — How the JVM runs bytecode first interpreted, then JIT-compiled. (not read: fetch limit)

## Packages and tools

- [Scala](https://www.scala-lang.org/) — JVM language mixing OO and FP; Scala 3 has guaranteed inlining and experimental capture checking, and also targets JS, Wasm and Native. · area: runtime
- [Rust](https://www.rust-lang.org/) — Memory-safe systems language without a GC. · area: runtime
- [Zig](https://ziglang.org/) — Low-level systems language with compile-time evaluation and manual allocators. · area: runtime
- [Lean](https://lean-lang.org/) — Functional language and proof assistant for formal verification. · area: utilities
- [Rocq](https://rocq-prover.org/) — Proof assistant (formerly Coq). · area: utilities
- [OCaml](https://ocaml.org/) — ML-family language with a strong module system; one of Scala's influences. · area: runtime

## Worth learning next

- Capability-based security and how it could apply to agent tool access in your own Node.js services.
- TypeScript's soundness holes (any, casts, unchecked JSON) and patterns like branded types to close them.
- JVM vs Node.js runtime models: JIT, garbage collection and memory trade-offs.

## Source

- Issue on the web: https://www.developing.dev/p/creator-of-scala-comparing-languages
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a057f37d1b6052e)
