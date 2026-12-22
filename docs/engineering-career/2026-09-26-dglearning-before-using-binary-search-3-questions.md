---
title: "Before Using Binary Search, Ask These 3 Questions"
source: "Cracking the Tech Interview"
date: 2026-09-26
topic: engineering-career
tags: [coding-interviews, algorithms, binary-search]
link: "https://dglearning.substack.com/p/before-using-binary-search-ask-these"
gmail_thread: "1a0de0056a505122"
---

## Summary

A guide to deciding when binary search is valid and implementing it without off-by-one bugs. It reframes binary search as safe elimination over any ordered search space (array indices, capacities, speeds, answer values), not just sorted arrays, and separates exact-match search from first/last-boundary search. Python templates cover exact match, lower bound, first occurrence, search insert position and "binary search on the answer", followed by interval conventions, common mistakes and how to explain it in an interview.

## Key takeaways

- Ask: can I define an ordered search space? can one test safely eliminate part of it? am I looking for an exact value or a boundary?
- Binary search on the answer works only when feasibility is monotonic (once a capacity works, every larger one does); cost is O(log R × T), where T is one feasibility check (often O(n log R) total).
- Pick one interval convention and keep it consistent: inclusive `[left, right]` with `left <= right` and `mid ± 1` updates for exact match; half-open `[left, right)` with `left < right`, `right = mid` when valid, `left = mid + 1` when not, for lower bound.
- On a boundary search, equality does not mean stop: a matching midpoint may not be the first occurrence, so keep searching left (first occurrence = lower bound + equality check).
- Every iteration must shrink the interval (`left = mid` in an inclusive search can loop forever); check the 1- and 2-element cases by hand.
- Use `mid = left + (right - left) // 2` to avoid overflow in fixed-width-integer languages.
- Binary search eliminates candidate regions; two pointers maintain a relation between positions; sliding window maintains a contiguous range. A sorted input alone does not choose between them.

## Links

- [Before Using Binary Search, Ask These 3 Questions](https://dglearning.substack.com/p/before-using-binary-search-ask-these) — The post itself; its one inline link (a binary search reference) was a tracking redirect that could not be resolved.

## Worth learning next

- Binary search on the answer for backend capacity questions (minimum worker count or rate to meet a deadline).
- Lower/upper bound semantics in database indexes and range queries.

## Source

- Issue on the web: https://dglearning.substack.com/p/before-using-binary-search-ask-these
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0de0056a505122)
