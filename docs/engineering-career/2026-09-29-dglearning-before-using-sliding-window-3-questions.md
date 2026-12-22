---
title: "Before Using Sliding Window, Ask These 3 Questions"
source: "Cracking the Tech Interview"
date: 2026-09-29
topic: engineering-career
tags: [coding-interview, sliding-window, algorithms, two-pointers]
link: "https://dglearning.substack.com/p/before-using-sliding-window-ask-these"
gmail_thread: "1a0ed3da3ee0bdcc"
---

## Summary

A recognition guide for the sliding-window pattern. Ask: is the answer a contiguous range, can the window's summary (sum, counts, distinct count) be updated as elements enter and leave, and is there a safe rule for when to expand or shrink? It contrasts fixed-size windows (size k given) with variable windows (condition given), works through max sum of size k, longest substring without repeats, minimum-size subarray sum and at most k distinct characters, and compares the pattern with two pointers, prefix sums and hash maps.

## Key takeaways

- State the window invariant in one sentence before coding ("no character repeats", "at most k zeros"); every pointer move should preserve or restore it.
- Variable windows on sums rely on non-negative values; with negative numbers shrinking may not move you toward validity, so consider prefix sums plus a hash map instead.
- A `while` loop inside the `for` loop is still O(n) because each element enters and leaves the window at most once.
- Use `while` (not `if`) to shrink when one new element can break the invariant by more than one step.
- For the longest valid window, shrink until valid then record; for the shortest valid window, record while valid and keep shrinking.
- Subsequence problems (elements can be skipped) are generally not sliding-window problems.

## Links

- [Before Using Sliding Window, Ask These 3 Questions](https://dglearning.substack.com/p/before-using-sliding-window-ask-these) — the post itself.

## Worth learning next

- Monotonic deque for sliding-window maximum.
- Prefix sum with hash map for subarray-sum-equals-k.

## Source

- Issue on the web: https://dglearning.substack.com/p/before-using-sliding-window-ask-these
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ed3da3ee0bdcc)
