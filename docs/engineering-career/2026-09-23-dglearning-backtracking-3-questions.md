---
title: "Before Using Backtracking, Ask These 3 Questions"
source: "Cracking the Tech Interview"
date: 2026-09-23
topic: engineering-career
tags: [coding-interviews, algorithms, recursion, interview-prep]
link: "https://dglearning.substack.com/p/before-using-backtracking-ask-these"
gmail_thread: "1a0ce7470440b85e"
---

## Summary

A guide to recognising and writing backtracking solutions by answering three questions instead of memorising templates: what choices can I make, does each choice create another set of choices, and can I undo the choice and try another. It applies them to subsets, permutations, combination sum, valid parentheses and grid word search, covers pruning, compares backtracking with DFS, DP and brute force, and lists common bugs, complexity and how to explain the approach in an interview.

## Key takeaways

- Model the problem as a decision tree: each node is a state, each branch a choice; the code is `if complete: save; for choice: make, recurse, undo`.
- Define the state first (current path plus index, used flags, remaining target or visited cells); the base case is what a complete state looks like.
- Keep make and undo symmetric around the recursive call; unbalanced mutation leaks one branch's choices into its siblings.
- Save a copy of the path (`path.copy()`), not the mutable list itself, or later pops will change stored answers.
- Prune only with a provable rule (positive candidates with a negative remaining target; more closing than opening parentheses), never because a branch "looks unpromising".
- Complexity follows the tree and output size: materialising all subsets is about O(n·2^n), all permutations O(n·n!); pruning helps but cannot beat the size of required output.
- Use backtracking to enumerate actual solutions; if you only need a count or optimum and states repeat, consider memoisation or DP.

## Links

- [Before Using Backtracking, Ask These 3 Questions](https://dglearning.substack.com/p/before-using-backtracking-ask-these) — The post itself, with Python solutions for subsets and permutations (not read: from issue text).

## Worth learning next

- Draw the first two levels of the decision tree before coding any backtracking problem, then write the recursion from the diagram.

## Source

- Issue on the web: https://dglearning.substack.com/p/before-using-backtracking-ask-these
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ce7470440b85e)
