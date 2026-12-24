---
title: "Why Rust is different, with Alice Ryhl"
source: "The Pragmatic Engineer"
date: 2026-05-20
topic: backend-apis
tags: [rust, programming-languages, memory-safety, linux-kernel, open-source, coding-agents]
link: "https://newsletter.pragmaticengineer.com/p/why-rust-is-different-with-alice"
gmail_thread: "19e4638253883f49"
---

## Summary

Gergely Orosz's podcast with Alice Ryhl, a Tokio core maintainer on Google's Android Rust team, on what sets Rust apart from TypeScript, Go and C++. They cover memory safety, ownership and borrowing, `unsafe`, Cargo, how the language is governed (RFCs, feature flags, six-week releases, editions), how people get paid to work on Rust, Rust's status in the Linux kernel, and how Rust fits AI-assisted coding. The mail carries Gergely's twelve takeaways plus the episode references.

## Key takeaways

- Rust is designed to turn the things other languages let you forget (null checks, uninitialised variables, unhandled errors via `?`) into compile errors, which is why "once it compiles, it works" mostly holds; the backend pitch over TypeScript is reliability, not speed.
- Refactoring is cheap: change a return type or struct field, then fix compiler errors until they stop, and every call site is updated. The same tight compiler feedback loop makes Rust a good target for coding agents.
- The hard part of learning Rust is data-structure design, not syntax: newcomers build cyclic object graphs (a Book pointing to Pages that point back), which fight the ownership model; prefer plain structs and ownership trees.
- Editions (2015, 2018, 2021, 2024) let Rust make breaking syntax changes without an ecosystem migration, because crates on different editions interoperate; this is how `async`/`await` became keywords.
- Rust in the Linux kernel is no longer experimental (agreed at the December 2025 maintainer summit), and the kernel community is trying AI bots that review mailing-list patches, a sign that AI review may matter more than generation in safety-critical code.
- Watch for false fluency with AI-written Rust: code that compiles can still contain pointless additions (an agent added Rust versions of C build flags), and juniors may not understand why the compiler accepted it.
- Open-source work can be a hiring path: Ryhl got her Google role after years of answering forum questions and maintaining Tokio, without applying.

## Links

### Episode references

- [Why Cargo Exists](https://doc.rust-lang.org/cargo/guide/why-cargo-exists.html) — The Cargo book's explanation: calling `rustc` by hand breaks down once you need flags and versioned dependencies, so Cargo adds a package abstraction with manifest and lock metadata, fetches and builds dependencies from registries, and gives every project the same `cargo build` workflow.
- [Null's creator regrets inventing it (Hacker News)](https://news.ycombinator.com/item?id=12427069) — Discussion of Tony Hoare calling the null reference his "billion-dollar mistake", cited for why Rust has no null. (not read: fetch limit)
- [Rust Users Forum](https://users.rust-lang.org) — The community help forum where Ryhl spent years answering questions. (not read: fetch limit)
- [Inside Amazon's Engineering Culture](https://newsletter.pragmaticengineer.com/p/amazon) — Earlier Pragmatic Engineer deep dive on how Amazon's engineering organisation works. (not read: fetch limit)
- [How Linux is built with Greg Kroah-Hartman](https://newsletter.pragmaticengineer.com/p/how-linux-is-built-with-greg-kroah) — Earlier episode on how the Linux kernel is developed and maintained. (not read: fetch limit)
- [Rust Foundation Community Grants Program](https://rustfoundation.org/media/tag/community-grants-program) — Grants that fund individual contributors, one of the ways people get paid to work on Rust. (not read: fetch limit)
- [Rust Zulip](https://forge.rust-lang.org/platforms/zulip.html) — The chat platform where Rust project teams coordinate. (not read: fetch limit)
- [Rust Week 2026](https://2026.rustweek.org) — Rust conference mentioned in the episode. (not read: fetch limit)
- [The Rust Programming Language](https://doc.rust-lang.org/book) — The official free book, Ryhl's suggested starting point. (not read: fetch limit)
- [Rust for Rustaceans](https://www.amazon.com/Rust-Rustaceans-Programming-Experienced-Developers/dp/1718501854) — Book on idiomatic Rust for developers past the basics, the episode's book recommendation. (not read: fetch limit)
- [Rustlings](https://rustlings.rust-lang.org) — Small exercises for learning to read and write Rust. (not read: fetch limit)
- [Linux Plumbers Conference](https://lpc.events) — Kernel and low-level developer conference mentioned in the kernel discussion. (not read: fetch limit)

## Packages and tools

- [Tokio](https://tokio.rs) — The most widely used async runtime for Rust · area: runtime
- [Cargo](https://doc.rust-lang.org/cargo/) — Rust's build tool and package manager · area: build-tooling
- [Hegel-Rust (hegeltest)](https://github.com/hegeldev) — Property-based testing library for Rust from the Hypothesis team, maintained by Antithesis (sponsor mention) · area: testing
- [Sentry Seer](https://sentry.io/) — Sentry's debugging agent inside its error monitoring (sponsor mention) · area: observability

## Worth learning next

- Work through Rustlings and write a small Tokio HTTP service to compare its error handling with an Express or Fastify equivalent.
- Learn how ownership shapes data modelling (trees and arenas instead of cyclic object graphs) before reaching for `Rc<RefCell<...>>`.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/why-rust-is-different-with-alice
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e4638253883f49)
