---
title: "Your Code Works. Now Prove It: How to Test Your Solution in 3 Minutes"
source: "Cracking the Tech Interview"
date: 2026-12-28
topic: engineering-career
tags: [coding-interviews, interview-prep, testing, debugging]
link: "https://dglearning.substack.com/p/your-code-works-now-prove-it-how"
gmail_thread: "1a2bcbdc57284828"
---

## Summary

A three-minute routine for testing your own solution in a coding interview before the interviewer asks: trace a small awkward input by hand, run a short checklist of bug-finding inputs, then make the smallest fix and explain it. It is shown on a "second largest number" function that passes its example but has two bugs, followed by input checklists per data structure, a way to trace recursion, a one-minute fallback and a palindrome exercise with answers.

## Key takeaways

- One passing example proves little; volunteer a self-test with "Before I call this finished, I'd like to test it with a few inputs" and find your own bugs, which reads as how you'd work on a real team.
- The five input types catch most bugs: empty, one item, repeated or all-equal values, sorted and reverse-sorted order, and edges (negatives, zero, max size). In the example, a repeated maximum got counted twice and a sentinel of negative infinity leaked out for empty or single-item lists.
- Write the expected answer before tracing or running, so you can't talk yourself into a wrong output; trace with three or four items, writing each variable after every step.
- Bugs cluster where a loop starts or ends or a condition flips, so pick per-structure cases: strings (empty, one char, case, punctuation), linked lists (first/last node changes), trees (empty, single node, one-child chain), grids (one row/column, borders), graphs (cycle, disconnected, isolated node), intervals (touching, nested, unsorted), binary search (target first/last/missing, one or two items).
- Test recursion from the smallest input up: an empty tree and a one-node tree exposed a max-depth function that never counted the current node.
- Underline key words in the task ("spaces", "punctuation", "capital letters") and map each to a test; ask rather than guess on unspecified cases such as an empty string. Fix one bug at a time and re-run the failing input.

## Links

- Big O notation guide — The newsletter's guide for stating time and space complexity with confidence. (not read: from issue text; redirect-only link)

## Worth learning next

- Turning the five input types into a habit for unit tests in Node.js (node:test or Jest table-driven cases) and property-based tests with fast-check.
- Keeping a personal list of the bug types you repeat, as the post suggests, across your next five practice problems.

## Source

- Issue on the web: https://dglearning.substack.com/p/your-code-works-now-prove-it-how
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2bcbdc57284828)
