---
title: "When Lifetimes Actually Start: Initialization, UB, and the Heap"
source: "Low-Level Lore"
date: 2026-09-25
topic: backend-apis
tags: [cpp, memory-management, undefined-behavior, initialization]
link: "https://chessman7.substack.com/p/when-lifetimes-actually-start-initialization"
gmail_thread: "1a0d893fa16b5585"
---

## Summary

Part 3 of an eight-part C++ series on object lifetimes. It separates storage allocation from lifetime start, shows how trivial types are left with indeterminate values (reading them is undefined behaviour), explains the static vs dynamic initialisation phases of globals and the static initialisation order problem, and covers heap objects with `new`/`delete` and `new[]`/`delete[]`. It also previews C++26's "erroneous behaviour" proposal (P2795) for uninitialised reads.

## Key takeaways

- An uninitialised `int` (local or `new int`) holds whatever was in memory; reading it is UB, and at `-O2` the compiler may optimise on the assumption it never happens. Use `new int{42}` or value-initialise.
- Global dynamic initialisation runs before `main`, but its order across translation units is unspecified (the static initialisation order fiasco); function-local statics initialise on first call and are thread-safe since C++11.
- Never mix `delete` and `delete[]`; using a pointer after `delete` is a dangling access.
- Tools to catch these: `-fsanitize=undefined`, `valgrind --leak-check=full`.
- C++26 P2795 would turn uninitialised reads into "erroneous behaviour": diagnosed or trapped instead of free licence to optimise.

## Links

- [When Lifetimes Actually Start](https://chessman7.substack.com/p/when-lifetimes-actually-start-initialization) — The post itself; no other links.

## Packages and tools

- [Valgrind](https://valgrind.org/) — Memory error and leak detector suggested for the heap exercises. · area: testing

## Worth learning next

- How V8 and Node.js native addons (N-API) manage object lifetimes across the JS/C++ boundary.
- Why memory-safe languages (Rust, or JS with a GC) remove this class of bugs, and what they still leave (leaks via retained references).

## Source

- Issue on the web: https://chessman7.substack.com/p/when-lifetimes-actually-start-initialization
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d893fa16b5585)
