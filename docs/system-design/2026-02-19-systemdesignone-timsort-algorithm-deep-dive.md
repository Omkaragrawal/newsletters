---
title: "Timsort Algorithm - A Deep Dive"
source: "The System Design Newsletter (Neo Kim)"
date: 2026-02-19
topic: system-design
tags: [algorithms, sorting, data-structures, javascript, performance]
link: "https://newsletter.systemdesign.one/p/timsort-algorithm"
gmail_thread: "19c75a20940e9956"
---

## Summary

A guest post by Kirupa Chinnathambi explains Timsort, the hybrid of insertion sort and merge sort that is the default sort in Python, Java, Rust and other languages. It walks through splitting input into runs, insertion-sorting each run and merging adjacent runs, then covers the optimisations that make it fast on real, partially ordered data: reversing descending runs, galloping mode, size-balanced merging and plain insertion sort for small inputs. It links a browser-friendly JavaScript port of a Node.js implementation.

## Key takeaways

- No single sort wins on every input: quicksort degrades to O(n²) on sorted input with a bad pivot, while bubble or insertion sort hit O(n) on sorted input. Hybrid sorts pick the right strategy per data shape.
- Timsort splits data into runs (usually 32 to 64 items), insertion-sorts each run (fast on small or nearly sorted chunks) and merges runs merge-sort style.
- Strictly descending runs are reversed in place first (insertion sort's worst case), and already ascending runs are left alone so only merging work remains.
- Galloping mode: when one run keeps winning comparisons during a merge, Timsort jumps ahead (binary-search style) and copies a block at once, cutting comparisons when runs barely overlap.
- Adaptive merging merges the smallest runs first to keep merge pairs balanced and avoid one huge, costly final merge; inputs below the run threshold just use insertion sort.
- Complexity: O(n) best case on sorted or nearly sorted data, O(n log n) average and worst, O(n) extra memory; it beats quicksort on partially sorted data. Introsort (quicksort + heapsort + insertion sort) is the other common hybrid, default in Swift and C#.

## Links

- [node-timsort](https://github.com/mziccard/node-timsort) — Marco Ziccardi's Node.js Timsort implementation that the author adapted for the browser; usage is `timsort.sort(array, compareFn)`. (not read: fetch limit)
- [Introsort](https://en.wikipedia.org/wiki/Introsort) — The other widely used hybrid sort, switching between quicksort, heapsort and insertion sort. (not read: fetch limit)
- [KIRUPA.com](https://www.kirupa.com/) — The guest author's site with articles, videos and his Absolute Beginner's Guide to Algorithms book. (not read: fetch limit)

## Packages and tools

- [timsort](https://www.npmjs.com/package/timsort) — npm package with a fast Timsort implementation for JavaScript arrays and a custom comparator. · area: utilities

## Worth learning next

- V8 has used Timsort for `Array.prototype.sort` since 2018 (Torque implementation, stable sort): check how this affects sorting large, mostly sorted arrays in Node.js.
- Stability in sorting and why it matters for multi-key sorts in API responses.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/timsort-algorithm
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c75a20940e9956)
