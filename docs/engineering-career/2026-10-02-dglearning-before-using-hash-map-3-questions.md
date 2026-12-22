---
title: "Before Using a Hash Map, Ask These 3 Questions"
source: "Cracking the Tech Interview"
date: 2026-10-02
topic: engineering-career
tags: [coding-interviews, data-structures, hash-maps, algorithms]
link: "https://dglearning.substack.com/p/before-using-a-hash-map-ask-these"
gmail_thread: "1a0fb3b28c19a67c"
---

## Summary

A coding interview guide that turns "reach for a hash map" into a deliberate choice by asking three questions in the first minute: does the problem really need fast lookup, does it need key-value data or only keys, and is O(n) extra space acceptable. It works through Two Sum variants and classic LeetCode problems where sorted or bounded inputs allow O(1) space, and lists the problem types where a hash map is clearly right.

## Key takeaways

- If the input is sorted, two pointers or adjacent comparison usually replace hashing with O(1) space (Two Sum II, duplicates in a sorted array).
- Use a set when you only ask "seen before?" (Contains Duplicate); use a map when you need something per key such as an index, count or last position (Two Sum, longest substring without repeats).
- With values bounded to 1..n, the input array can act as the hash table by negating `nums[v-1]` (missing numbers, duplicates); say out loud that this mutates the input.
- Arithmetic and XOR remove data structures entirely: missing number = n(n+1)/2 minus the sum; the single non-duplicated number = XOR of all elements; Floyd's cycle detection finds a duplicate in O(1) space.
- Hash maps are the right call for frequency counting, grouping (Group Anagrams), graphs with non-integer labels and memoisation.
- Narrate the choice before coding ("unsorted, need indices, so a map; O(n) space, no bounded structure to exploit"); it pre-empts the usual follow-ups. Worst case is O(n) per lookup on collisions; Java's HashMap falls back to red-black trees in long buckets.

## Worth learning next

- Two pointers and sliding window patterns in JavaScript
- How V8 implements `Map` and object property lookup

## Source

- Issue on the web: https://dglearning.substack.com/p/before-using-a-hash-map-ask-these
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0fb3b28c19a67c)
