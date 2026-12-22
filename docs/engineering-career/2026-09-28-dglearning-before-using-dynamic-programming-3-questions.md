---
title: "Before Using Dynamic Programming, Ask These 3 Questions"
source: "Cracking the Tech Interview"
date: 2026-09-28
topic: engineering-career
tags: [coding-interview, dynamic-programming, algorithms, memoization]
link: "https://dglearning.substack.com/p/before-using-dynamic-programming"
gmail_thread: "1a0e82427a1f3872"
---

## Summary

A recognition guide for dynamic programming in coding interviews. Ask three questions: can the problem split into smaller subproblems, do those subproblems repeat, and can the answer be built from smaller states? Then define the state in one sentence, derive the recurrence from the choices available, set base cases, and choose memoization or tabulation. Worked examples: Fibonacci, Climbing Stairs, House Robber, Coin Change, grid paths and stock problems, plus comparisons with backtracking, greedy and divide-and-conquer.

## Key takeaways

- Complexity is number of unique states × work per state; memoization does not automatically make a solution O(n).
- A state must hold exactly what affects future answers: if two calls with the same state could return different answers, the state is incomplete; if it includes history that doesn't matter, it is bloated.
- Derive the recurrence from decisions ("take or skip", "came from i-1 or i-2") instead of memorising formulas.
- Path: brute-force recursion → spot repeated states → memoize → bottom-up → compress space only after it is correct (House Robber drops to O(1) with two variables).
- DP differs from divide-and-conquer by overlapping subproblems, and from greedy by keeping several choices alive when a local choice can't be proven safe.
- In the interview, explain the choices and repeated states, not just "this is DP".

## Links

- [Before Using Dynamic Programming, Ask These 3 Questions](https://dglearning.substack.com/p/before-using-dynamic-programming) — the post itself; its link to a coding-patterns article was a tracking redirect that could not be resolved.

## Worth learning next

- 2D DP on strings (edit distance, LCS) and interval DP.
- State-machine DP for stock buy/sell variants.

## Source

- Issue on the web: https://dglearning.substack.com/p/before-using-dynamic-programming
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e82427a1f3872)
