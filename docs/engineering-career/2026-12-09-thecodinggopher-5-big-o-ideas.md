---
title: "The 5 Big O Ideas Every Engineer Should Know"
source: "The Coding Gopher"
date: 2026-12-09
topic: engineering-career
tags: [algorithms, data-structures, interview-prep, performance]
link: "https://thecodinggopher.substack.com/p/the-5-big-o-ideas-every-engineer-should-know"
gmail_thread: "1a25851d6fa5bbd3"
---

## Summary

A compact refresher on complexity analysis built around one example: checking a million user IDs for duplicates. It covers counting work and keeping the dominant term, the five common growth classes with what happens at 1,000x input, best/average/worst cases, space complexity, and amortized cost of dynamic-array appends. It is a lesson from the author's paid DSA course, but the email carries the full lesson.

## Key takeaways

- Always say which case and which resource: hash lookups are O(1) on average but O(n) worst case (Java 8+ HashMap trees long buckets to O(log n) for Comparable keys), and "O(n) time and O(n) space" is a complete answer where "it's O(n)" is half of one.
- Growth at 1,000x input: O(log n) goes from about 10 to 20 steps, O(n log n) does about 2,000x the work, and O(n²) does 1,000,000x — a 1-second job becomes about 11.6 days.
- Comparing all pairs of 1,000,000 IDs is about 500 billion comparisons; a hash set does it in one pass at the cost of O(n) memory; sort-then-scan sits between at O(n log n) with O(1) extra space for in-place heapsort (but it reorders input).
- Keep only the dominant term: at n = 1,000, the 3n² part of 3n² + 5n + 100 is 99.8% of the work; constants matter in practice but cannot rescue a quadratic algorithm on large input.
- Quicksort is O(n²) on bad pivots, which is why real implementations use median-of-three or random pivots and fall back to heapsort on deep recursion.
- Dynamic-array append is amortized O(1): with doubling, total copying for n appends stays under 2n; any growth factor above 1 works (about 1.5x in Java ArrayList, about 1.125x in CPython lists, 2x then about 1.25x in Go slices).

## Links

- [The 5 Big O Ideas Every Engineer Should Know](https://thecodinggopher.substack.com/p/the-5-big-o-ideas-every-engineer-should-know) — The post itself, with Python code for the pairwise and hash-set duplicate checks; its other links are to the author's paid courses.

## Worth learning next

- Complexity of JavaScript built-ins in Node.js (Map and Set average cases, Array.prototype.includes, shift versus pop) and where hidden O(n²) appears in request handlers.
- Hash-flooding attacks that force worst-case hash table behaviour.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/the-5-big-o-ideas-every-engineer-should-know
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25851d6fa5bbd3)
