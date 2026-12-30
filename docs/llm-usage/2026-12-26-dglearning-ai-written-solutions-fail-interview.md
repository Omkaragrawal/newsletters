---
title: "5 AI-Written Solutions That Look Right but Fail the Interview"
source: "Cracking the Tech Interview"
date: 2026-12-26
topic: llm-usage
tags: [ai-code-review, interview-prep, code-review, testing, edge-cases]
link: "https://dglearning.substack.com/p/5-ai-written-solutions-that-look"
gmail_thread: "1a2af5bed105b8f7"
---

## Summary

Five short Python solutions written with an AI tool that pass the obvious example and fail on a second input: Two Sum that sorts and loses original positions, a BST check that only compares direct children, interval merging that shrinks a range nested inside another (and crashes on empty input), a leaf collector with a shared mutable default argument, and a correct but quadratic de-duplication. Each comes with the breaking input, the fix and the sentence to say in an interview. The post turns them into a five-question check for any AI-written code, applies it to a set-based anagram check, and gives a four-part way to report a bug aloud.

## Key takeaways

- AI-written code fails on one untested assumption, not syntax, so before accepting it ask five questions: does it return exactly what was asked (positions or values, copy or original)? does it check the whole rule or only the nearest part? what if items nest, repeat or the input is empty? does it work the second time? is it fast enough for the largest input?
- Sorting to use two pointers destroys original indices; a hash map of value to position solves Two Sum in one pass without reordering.
- A BST rule applies to every ancestor, so carry a (low, high) range down the recursion instead of comparing a node with its children.
- When merging intervals, keep `max(existing_end, end)`: `[[1,10],[2,3]]` otherwise becomes `[[1,3]]`. Start from an empty result so an empty input doesn't crash.
- Python evaluates a default argument like `result=[]` once, so state leaks between calls; use `None` and create the list inside. Running a function twice is a cheap way to catch this class of bug.
- `item not in list` inside a loop is O(n²): about 5 billion comparisons for 100,000 unique items. Keep a set beside the list for O(1) membership.
- Report a bug as input, expected vs actual, cause, fix. If you find none, say which edge cases you tried and which part you're least sure about instead of "looks good". Only use AI in an interview round if the company confirms in writing that it's allowed.

## Links

- Big O notation guide — A beginner's explanation of time complexity, linked from the de-duplication example. (not read: from issue text; redirect-only link)
- Grokking the Code Review Interview — A course on finding bugs that passing tests miss; course promotion. (not read: from issue text; redirect-only link)

## Worth learning next

- Property-based testing (fast-check in Node.js) to generate the nested, repeated, empty and large inputs this check asks for, instead of writing them by hand.
- Apply the five-question check to the next AI-generated pull request in your Node.js services, especially for shared mutable state and quadratic loops.

## Source

- Issue on the web: https://dglearning.substack.com/p/5-ai-written-solutions-that-look
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2af5bed105b8f7)
