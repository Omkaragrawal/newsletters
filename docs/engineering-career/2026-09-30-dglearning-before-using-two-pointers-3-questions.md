---
title: "Before Using Two Pointers, Ask These 3 Questions"
source: "Cracking the Tech Interview"
date: 2026-09-30
topic: engineering-career
tags: [coding-interview, two-pointers, algorithms, invariants]
link: "https://dglearning.substack.com/p/before-using-two-pointers-ask-these"
gmail_thread: "1a0f0ecc5ab88442"
---

## Summary

A recognition guide for the two-pointers pattern. Ask: can two positions represent the candidates you compare, does the input's order or structure tell you which pointer to move, and does each move safely eliminate possibilities? It covers opposite-direction pointers (sorted Two Sum, palindrome), same-direction read/write pointers (remove duplicates, move zeroes), fast/slow pointers for cycle detection, 3Sum after sorting, and contrasts with sliding window, binary search and hash maps.

## Key takeaways

- The speed-up comes from one comparison eliminating many candidates (in sorted Two Sum, if the smallest plus largest is too big, the largest can pair with nothing).
- State the movement rule and why it is safe in plain English before coding; give each pointer a one-sentence meaning (for example read = element being inspected, write = next slot for an accepted element).
- Sorted input is a clue, not a decision; palindromes and in-place compaction use pointers without sorting.
- For unsorted Two Sum a hash map is expected O(n); sorting first costs O(n log n) and loses original indices.
- Sorting plus an outer loop with inner two pointers turns 3Sum from O(n³) to O(n²); skip adjacent duplicates for unique triplets.
- Sliding window maintains a range between the pointers; two pointers just coordinates two positions.

## Links

- [Before Using Two Pointers, Ask These 3 Questions](https://dglearning.substack.com/p/before-using-two-pointers-ask-these) — the post itself.

## Worth learning next

- Floyd's cycle detection and finding the cycle start.
- Container With Most Water and why moving the shorter side is safe.

## Source

- Issue on the web: https://dglearning.substack.com/p/before-using-two-pointers-ask-these
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f0ecc5ab88442)
