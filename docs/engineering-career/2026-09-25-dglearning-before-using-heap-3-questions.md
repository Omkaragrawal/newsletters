---
title: "Before Using a Heap, Ask These 3 Questions"
source: "Cracking the Tech Interview"
date: 2026-09-25
topic: engineering-career
tags: [coding-interviews, data-structures, heaps, algorithms]
link: "https://dglearning.substack.com/p/before-using-a-heap-ask-these-3-questions"
gmail_thread: "1a0d8d07d694244e"
---

## Summary

A guide to recognising heap (priority queue) problems in coding interviews by asking what work a heap removes, rather than reacting to words like "largest". Three diagnostic questions frame the decision, with Python `heapq` solutions for connecting ropes at minimum cost, k largest and kth largest, merging k sorted lists and the running median with two heaps. It also covers when sorting or a linear scan is simpler, heaps in Dijkstra's algorithm, and six common mistakes.

## Key takeaways

- Ask: do I repeatedly need the smallest/largest candidate? do I need everything sorted or only the best K? does the candidate set change as I go? Any "yes" points to a heap.
- Put at the root the element you must remove next: a size-k min-heap keeps the k largest (evict the weakest), a max-heap keeps the k smallest. Cost O(n log k) vs O(n log n) for a full sort.
- Merge k sorted lists with a heap of one front element per list: O(N log k) time, O(k) space.
- Running median: max-heap for the lower half, min-heap for the upper half, sizes within one; O(log n) insert, O(1) median.
- Mistakes: assuming the heap is fully sorted, forgetting `heapify` is O(n) vs n pushes O(n log n), using a heap for membership checks, ties between uncomparable items (add a counter: `(priority, counter, task)`), and promising fast arbitrary priority updates (use lazy deletion instead).
- Python `heapq` is a min-heap; negate values for a max-heap (Python 3.14 adds `heappush_max` and friends).

## Links

- [Before Using a Heap, Ask These 3 Questions](https://dglearning.substack.com/p/before-using-a-heap-ask-these-3-questions) — The post itself; no other links in the email.

## Packages and tools

- [heapq](https://docs.python.org/3/library/heapq.html) — Python's binary min-heap module (`heapify`, `heappush`, `heappop`, `heapreplace`, `merge`). · area: utilities

## Worth learning next

- Priority queues in Node.js job schedulers (for example delayed jobs in BullMQ) and how they map to heaps.
- Implementing a small typed binary heap in TypeScript for interview practice.

## Source

- Issue on the web: https://dglearning.substack.com/p/before-using-a-heap-ask-these-3-questions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d8d07d694244e)
