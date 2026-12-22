---
title: "The Coding Interview Pattern Decision Tree: 15 Questions to Ask Before You Code"
source: "Cracking the Tech Interview"
date: 2026-09-24
topic: engineering-career
tags: [coding-interviews, dsa, patterns, problem-solving]
link: "https://dglearning.substack.com/p/the-coding-interview-pattern-decision"
gmail_thread: "1a0d39faebb3e435"
---

## Summary

Fifteen questions that map a coding problem's clues to a likely pattern (hash map, two pointers, sliding window, prefix sum, binary search, heap, stack, BFS, DFS, backtracking, DP, greedy), plus a short 60-second process: check constraints, write the brute force, find where it wastes work, then pick the pattern that removes that waste.

## Key takeaways

- Start from brute force and ask where it wastes work: repeated lookups point to a hash map, rebuilt ranges to a sliding window or prefix sum, repeated states to DP, and large removable search spaces to binary search.
- Constraints first: n near 100,000 rules out O(n²); very small n allows exploring combinations.
- The real binary-search clue is being able to discard half the remaining space, including "binary search on the answer" over speeds, capacities or distances.
- Subarray/substring/consecutive wording signals a contiguous range: expand, check, shrink for sliding window; prefix sum plus hash map for subarray-sum targets.
- Minimum steps with equal-cost moves means BFS, even when the "graph" is a grid, word ladder or lock state.
- Backtracking is choose, explore, undo, with pruning when a partial solution cannot work; greedy needs an argument that the choice never has to be revisited.
- Do not force a label: explain to the interviewer why the pattern removes the brute force's repeated work.

## Links

- [The Coding Interview Pattern Decision Tree](https://dglearning.substack.com/p/the-coding-interview-pattern-decision) — The full post (not read: from issue text).

## Packages and tools

None named.

## Worth learning next

- Practise the brute force to wasted work to pattern loop on unfamiliar problems instead of recalling solutions.

## Source

- Issue on the web: https://dglearning.substack.com/p/the-coding-interview-pattern-decision
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d39faebb3e435)
