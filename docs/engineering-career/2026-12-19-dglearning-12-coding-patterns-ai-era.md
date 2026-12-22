---
title: "12 Coding Patterns Still Worth Mastering in the AI Era"
source: "Cracking the Tech Interview"
date: 2026-12-19
topic: engineering-career
tags: [coding-interviews, interview-prep, algorithms, data-structures, ai-code-review]
link: "https://dglearning.substack.com/p/12-coding-patterns-still-worth-mastering"
gmail_thread: "1a28e762ecbdf16a"
---

## Summary

The argument: AI can write a standard solution in seconds, so the bottleneck has moved to choosing the approach, spotting subtly wrong generated code and explaining trade-offs, all of which need pattern knowledge. The guide lists twelve patterns (hash maps, two pointers, sliding window, prefix sums, binary search, stacks, BFS/DFS, heaps, intervals, backtracking, dynamic programming, union-find), each with signals, a short example, twists and what to check in AI output. The email carries the intro and the first three patterns before it cuts off. Paid post: only the free preview is covered.

## Key takeaways

- Knowing the patterns is what lets you review AI code: you spot the nested loop that should be a hash map, the missing empty-input case, and the recursion that will blow the stack on large input. Plausible code without that knowledge is dangerous.
- Naming the shape of the solution in a prompt gets better code: "use a sliding window that shrinks from the left when the sum is too large and return the shortest length" beats "find the best subarray".
- Hash map signals: seen-before checks, counting, grouping, pair-matches-target, repeated lookups; it trades memory to turn quadratic pair checks into one linear pass. Check duplicate and missing-key handling and that keys are immutable.
- Two pointers signals: sorted (or sortable) data, pairs/triples, in-place dedupe, merging sorted lists, palindromes, cycle detection with slow/fast pointers. Sorting is what tells you which pointer to move; check termination and that pointers can't skip answers.
- Sliding window signals: longest/shortest/best contiguous piece under a constraint (sum limit, distinct characters, repeats); each item enters and leaves once, so it is linear.
- To learn a pattern, read the idea, close the page and rewrite the example yourself; rebuilding is what turns reading into skill.

## Links

- [12 Coding Patterns Still Worth Mastering in the AI Era](https://dglearning.substack.com/p/12-coding-patterns-still-worth-mastering) — The full guide with all twelve patterns, a pattern-selection method from problem wording, a practice routine, real-work uses and a checklist; the email stops partway through the third pattern. (not read: from issue text)

## Worth learning next

- Prefix sums, heaps and union-find in TypeScript, with the edge cases you'd check when reviewing generated code.
- Applying these patterns in backend work: sliding-window rate limiters, heaps for top-k and scheduling, union-find for grouping.

## Source

- Issue on the web: https://dglearning.substack.com/p/12-coding-patterns-still-worth-mastering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28e762ecbdf16a)
