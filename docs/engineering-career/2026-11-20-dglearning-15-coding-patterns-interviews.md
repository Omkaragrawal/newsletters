---
title: "The 15 Coding Patterns That Solve Most Technical Interview Problems (With Examples)"
source: "Cracking the Tech Interview"
date: 2026-11-20
topic: engineering-career
tags: [interview-prep, algorithms, data-structures, coding-agents]
link: "https://dglearning.substack.com/p/the-15-coding-patterns-that-solve"
gmail_thread: "1a1f6a24d3ce3068"
---

## Summary

A guide to preparing for coding interviews by learning to recognise problem shapes instead of memorising solutions. It walks through 15 patterns with short implementations, explains how to choose between look-alike patterns, gives a six-step approach for unfamiliar problems and a 30-day plan, and suggests using AI as a tutor rather than a solution generator.

## Key takeaways

- Patterns: hash map/set, two pointers, sliding window, fast/slow pointers, binary search (including on the answer), prefix sum, monotonic stack, merge intervals, heap/top-K, tree DFS, BFS, backtracking, DP, graph traversal, topological sort (Kahn's algorithm).
- Before coding, ask: input structure, sortedness, contiguous range vs pair vs dependency, search/count/optimize/generate, and what the constraints imply (n up to 10^5 needs O(n log n) or better).
- Sliding window breaks with negative numbers; prefix sum plus a hash map (seeded with {0: 1}) is the safe default for subarray-sum counting.
- A size-k min-heap gives top-K in O(n log k); BFS gives shortest paths in unweighted graphs; use a deque, not a list, for queues.
- Interview flow: restate and clarify, trace a small example, state brute force, name and justify the pattern, implement and test, then state complexity.
- Understanding the invariant each pattern maintains is what lets you adapt it, and what lets you catch inefficient or wrong AI-generated code.

## Links

- [The 15 Coding Patterns That Solve Most Technical Interview Problems (With Examples)](https://dglearning.substack.com/p/the-15-coding-patterns-that-solve) — The article itself, which has no outbound content links: 15 patterns with short Python implementations, how to tell look-alike patterns apart, a six-step approach to new problems and a 30-day plan.

## Packages and tools

- [LeetCode](https://leetcode.com/) — Practice site the 30-day plan draws problems from, including random mode near the end · area: utilities
- [Python](https://www.python.org/) — Language used for every pattern implementation · area: runtime
- [heapq](https://docs.python.org/3/library/heapq.html) — Python standard-library min-heap, used for the top-K and Kth-largest examples · area: utilities
- [collections.deque](https://docs.python.org/3/library/collections.html#collections.deque) — Double-ended queue used for BFS and topological sort for O(1) pops from the front · area: utilities

## Worth learning next

- Practising the same patterns in JavaScript/TypeScript for Node.js interview rounds.
- Spaced re-solving of problems a week later to confirm the pattern stuck.

## Source

- Issue on the web: https://dglearning.substack.com/p/the-15-coding-patterns-that-solve
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f6a24d3ce3068)
