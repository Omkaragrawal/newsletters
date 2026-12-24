---
title: "Adaptive Radix Tree"
source: "Software Design: Tidy First?"
date: 2026-05-05
topic: databases
tags: [data-structures, database-internals, indexing, tries, golang]
link: "https://tidyfirst.substack.com/p/adaptive-radix-tree"
gmail_thread: "19df801af112dbda"
---

## Summary

Kent Beck opens a forthcoming book, "Adaptive Radix Tree: Sorted Maps For Fun & Profit", with a primer on tries for Go programmers who already know `map[K]V` and B-tree or red-black sorted maps. The chapter explains how a trie walks keys byte by byte instead of comparing them, what that costs, and how the book will grow a naive trie into a production ART in eight steps, each adding one design decision and measuring its worth.

## Key takeaways

- Sorted maps have three classic options: a hash map plus a hand-maintained sorted index (O(1) lookup, O(n) or O(log n) per mutation), a balanced tree (O(log n), but each comparison reads key bytes until they differ), or a trie, which never compares keys and just follows one edge per key byte.
- Tries give sorted iteration for free (visit children in byte order) and shared work for shared prefixes; cost depends on key shape, not map size.
- The catch: one pointer dereference per key byte (a 16-byte key can be 16 cache misses) and wasted nodes for sparse keys; a naive 256-way trie uses about 33 MB for 1,000 random 16-byte keys.
- ART fixes this with lazy expansion (no inner nodes for sibling-less tails), path compression (one node for several non-branching bytes), and adaptive node sizes of 4, 16, 48 and 256 children, which also cut memory pressure and so time.
- Teaching structure borrowed from Parnas and Clements' "fake a rational design process": start with a simple-but-slow version and fix one slowness per chapter. "Make the hard change easy, then make the easy change" drives the polymorphism step.

## Links

- [A Rational Design Process: How and Why to Fake It](https://doi.org/10.1109/TSE.1986.6312940) — Parnas and Clements' 1986 paper arguing that design documentation should present an idealised rational process even though real design is messy. (not read: fetch limit)
- [The Adaptive Radix Tree: ARTful Indexing for Main-Memory Databases](https://db.in.tum.de/~leis/papers/ART.pdf) — Leis, Kemper and Neumann's ICDE 2013 paper introducing ART with adaptive node types and path compression for in-memory database indexes. (not read: fetch limit)

## Packages and tools

- [google/btree](https://github.com/google/btree) — In-memory B-tree for Go, the baseline sorted map the book compares against. · area: utilities

## Worth learning next

- How in-memory indexes in databases you use (for example DuckDB's ART indexes, Redis rax radix trees) trade memory for cache-friendly lookups.
- Implement a small radix tree in TypeScript for prefix routing (the same idea behind fast HTTP routers like find-my-way).

## Source

- Issue on the web: https://tidyfirst.substack.com/p/adaptive-radix-tree
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19df801af112dbda)
