---
title: "DSA was HARD until I Learned these 20 Patterns"
source: "AlgoMaster"
date: 2026-01-20
topic: engineering-career
tags: [dsa, coding-interviews, algorithms, data-structures, dynamic-programming]
link: "https://blog.algomaster.io/p/20-dsa-patterns"
gmail_thread: "19bd9c2164c8506e"
---

## Summary

A long interview-prep guide arguing that DSA skill comes from recognising a small set of patterns, not from grinding problem counts. It walks through 20 patterns (prefix sum, two pointers, sliding window, fast/slow pointers, in-place list reversal, frequency counting, monotonic stack, bit tricks, top-k heaps, intervals, modified binary search, tree traversals, DFS, BFS, shortest path, grid traversal, backtracking, tries, greedy and DP). Each pattern gets "when to use it" signals, a reusable Java template, a traced sample problem and 4 to 7 LeetCode practice problems.

## Key takeaways

- Learn the trigger for each pattern, not just the code: "many range-sum queries" means prefix sums (range sum = prefix[r+1] - prefix[l]); "contiguous subarray/substring with a property" means sliding window; "next greater/smaller" means a monotonic stack.
- Two pointers and sliding windows turn O(n^2) scans into O(n); the variable window template is expand right, shrink left while the condition is violated, then record the answer.
- Fast/slow pointers detect cycles and find a list's middle with O(1) memory; in-place reversal is the four-line prev/curr/next loop that underlies sub-range and k-group reversal.
- Frequency maps (or a 26-slot array for lowercase letters) trade space for time in anagram, duplicate and top-k problems; a size-k heap gives top-k in O(n log k).
- Interval problems almost always start by sorting on start time; graph problems split into DFS (paths, topological order), BFS (unweighted shortest path, multi-source spread) and Dijkstra (weighted).
- DP is for overlapping subproblems with optimal substructure; start with the recurrence (climbing stairs: dp[i] = dp[i-1] + dp[i-2]) before optimising space.

## Links

### Pattern chapters on AlgoMaster

- [Prefix Sum](https://algomaster.io/learn/dsa/prefix-sum-introduction) — Chapter on precompute running totals so any range sum is one subtraction; extends to hash-map subarray counting, 2D matrices, difference arrays and prefix XOR.
- [Two Pointers](https://algomaster.io/learn/dsa/two-pointers-introduction) — Chapter on two indexes replace a nested loop; the chapter covers converging pointers, same-direction (read/write, window, fast/slow) and fixed-offset variants.
- [Sliding Window](https://algomaster.io/learn/dsa/sliding-window-introduction) — Chapter on keep a fixed or variable window over contiguous elements and update it incrementally instead of recomputing. (not read: fetch limit)
- [Fast & Slow Pointers](https://algomaster.io/learn/dsa/fast-slow-pointers-introduction) — Chapter on tortoise-and-hare pointers for cycle detection, cycle start and the middle of a list. (not read: fetch limit)
- [LinkedList In-place Reversal](https://algomaster.io/learn/dsa/linked-list-in-place-reversal-introduction) — Chapter on reverse a whole list, a sub-range or k-groups by rewiring next pointers with O(1) extra space. (not read: fetch limit)
- [Frequency Counting](https://algomaster.io/learn/dsa/frequency-counting-introduction) — Chapter on hash maps or fixed arrays of counts turn repeated lookups into O(n) passes (anagrams, duplicates, k-times elements). (not read: fetch limit)
- [Monotonic Stack](https://algomaster.io/learn/dsa/monotonic-stack-introduction) — Chapter on a stack kept increasing or decreasing answers next-greater/next-smaller questions in one pass. (not read: fetch limit)
- [Bit Manipulation](https://algomaster.io/learn/dsa/bit-manipulation-introduction) — Chapter on XOR, masks and shifts for single-number, bit counting and power-of-two checks. (not read: fetch limit)
- [Top 'K' Elements](https://algomaster.io/learn/dsa/top-k-elements-introduction) — Chapter on a size-k heap gives the k largest, smallest or most frequent items in O(n log k). (not read: fetch limit)
- [Overlapping Intervals](https://algomaster.io/learn/dsa/intervals-introduction) — Chapter on sort by start, then merge, insert or count overlaps (meeting rooms needs a min-heap of end times). (not read: fetch limit)
- [Modified Binary Search](https://algomaster.io/learn/dsa/binary-search-introduction) — Chapter on binary search on rotated arrays, matrices, peaks and on the answer space. (not read: fetch limit)
- [Binary Tree Traversal](https://algomaster.io/learn/dsa/binary-tree-introduction) — Chapter on pre-, in- and post-order traversals; in-order on a BST yields sorted order. (not read: fetch limit)
- [Depth-First Search (DFS)](https://algomaster.io/learn/dsa/dfs-introduction) — Chapter on recursive or stack-based exploration for paths, graph cloning and topological order. (not read: fetch limit)
- [Breadth-First Search (BFS)](https://algomaster.io/learn/dsa/bfs-introduction) — Chapter on level-by-level queue traversal; gives shortest paths in unweighted graphs and multi-source spreading. (not read: fetch limit)
- [Shortest Path](https://algomaster.io/learn/dsa/shortest-path-introduction) — Chapter on Dijkstra with a min-heap for weighted graphs, Bellman-Ford style relaxation when the number of edges is bounded. (not read: fetch limit)
- [Matrix Traversal](https://algomaster.io/learn/dsa/matrix-traversal-introduction) — Chapter on treat a grid as a graph and run DFS/BFS over 4 neighbours, marking visited cells. (not read: fetch limit)
- [Backtracking](https://algomaster.io/learn/dsa/backtracking-introduction) — Chapter on choose, explore, un-choose to enumerate subsets, permutations and constrained placements. (not read: fetch limit)
- [Prefix Search (Trie)](https://algomaster.io/learn/dsa/tries-introduction) — Chapter on a trie stores strings by shared prefix for fast prefix lookup and word search. (not read: fetch limit)
- [Greedy](https://algomaster.io/learn/dsa/greedy-introduction) — Chapter on take the locally best choice when it provably leads to the global optimum (reach, fuel, scheduling). (not read: fetch limit)
- [20 Patterns to Master Dynamic Programming](https://blog.algomaster.io/p/20-patterns-to-master-dynamic-programming) — Companion post that orders 20 DP patterns from easy to hard (Fibonacci, Kadane, 0/1 and unbounded knapsack, LCS, LIS, edit distance, grid, tree, digit, bitmask and state-machine DP), each with when to use it and practice problems.
- [AlgoMaster](https://algomaster.io/) — The author's DSA learning site with the full pattern chapters and problem lists. (not read: fetch limit)

### Practice problems (LeetCode), by pattern

- Prefix Sum: [Range Sum Query - Immutable (#303)](https://leetcode.com/problems/range-sum-query-immutable/), [Contiguous Array (#525)](https://leetcode.com/problems/contiguous-array/), [Subarray Sum Equals K (#560)](https://leetcode.com/problems/subarray-sum-equals-k/), [Product of Array Except Self (#238)](https://leetcode.com/problems/product-of-array-except-self/)
- Two Pointers: [Two Sum II - Input Array is Sorted (#167)](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/), [3Sum (#15)](https://leetcode.com/problems/3sum/), [Container With Most Water (#11)](https://leetcode.com/problems/container-with-most-water/), [Trapping Rain Water (#42)](https://leetcode.com/problems/trapping-rain-water/), [Valid Palindrome (#125)](https://leetcode.com/problems/valid-palindrome/)
- Sliding Window: [Maximum Average Subarray I (#643)](https://leetcode.com/problems/maximum-average-subarray-i/), [Longest Substring Without Repeating Characters (#3)](https://leetcode.com/problems/longest-substring-without-repeating-characters/), [Minimum Window Substring (#76)](https://leetcode.com/problems/minimum-window-substring/), [Permutation in String (#567)](https://leetcode.com/problems/permutation-in-string/), [Sliding Window Maximum (#239)](https://leetcode.com/problems/sliding-window-maximum/)
- Fast & Slow Pointers: [Linked List Cycle (#141)](https://leetcode.com/problems/linked-list-cycle/), [Linked List Cycle II (#142)](https://leetcode.com/problems/linked-list-cycle-ii/), [Happy Number (#202)](https://leetcode.com/problems/happy-number/), [Find the Duplicate Number (#287)](https://leetcode.com/problems/find-the-duplicate-number/), [Middle of the Linked List (#876)](https://leetcode.com/problems/middle-of-the-linked-list/)
- LinkedList In-place Reversal: [Reverse Linked List (#206)](https://leetcode.com/problems/reverse-linked-list/), [Reverse Linked List II (#92)](https://leetcode.com/problems/reverse-linked-list-ii/), [Swap Nodes in Pairs (#24)](https://leetcode.com/problems/swap-nodes-in-pairs/), [Reverse Nodes in k-Group (#25)](https://leetcode.com/problems/reverse-nodes-in-k-group/), [Palindrome Linked List (#234)](https://leetcode.com/problems/palindrome-linked-list/)
- Frequency Counting: [Valid Anagram (#242)](https://leetcode.com/problems/valid-anagram/), [Group Anagrams (#49)](https://leetcode.com/problems/group-anagrams/), [Top K Frequent Elements (#347)](https://leetcode.com/problems/top-k-frequent-elements/), [First Unique Character in a String (#387)](https://leetcode.com/problems/first-unique-character-in-a-string/)
- Monotonic Stack: [Next Greater Element I (#496)](https://leetcode.com/problems/next-greater-element-i/), [Daily Temperatures (#739)](https://leetcode.com/problems/daily-temperatures/), [Largest Rectangle in Histogram (#84)](https://leetcode.com/problems/largest-rectangle-in-histogram/), [Trapping Rain Water (#42)](https://leetcode.com/problems/trapping-rain-water/), [Online Stock Span (#901)](https://leetcode.com/problems/online-stock-span/)
- Bit Manipulation: [Single Number (#136)](https://leetcode.com/problems/single-number/), [Number of 1 Bits (#191)](https://leetcode.com/problems/number-of-1-bits/), [Counting Bits (#338)](https://leetcode.com/problems/counting-bits/), [Power of Two (#231)](https://leetcode.com/problems/power-of-two/), [Missing Number (#268)](https://leetcode.com/problems/missing-number/)
- Top 'K' Elements: [Kth Largest Element in an Array (#215)](https://leetcode.com/problems/kth-largest-element-in-an-array/), [Top K Frequent Elements (#347)](https://leetcode.com/problems/top-k-frequent-elements/), [K Closest Points to Origin (#973)](https://leetcode.com/problems/k-closest-points-to-origin/), [Find K Pairs with Smallest Sums (#373)](https://leetcode.com/problems/find-k-pairs-with-smallest-sums/), [Kth Largest Element in a Stream (#703)](https://leetcode.com/problems/kth-largest-element-in-a-stream/)
- Overlapping Intervals: [Merge Intervals (#56)](https://leetcode.com/problems/merge-intervals/), [Insert Interval (#57)](https://leetcode.com/problems/insert-interval/), [Non-overlapping Intervals (#435)](https://leetcode.com/problems/non-overlapping-intervals/), [Meeting Rooms (#252)](https://leetcode.com/problems/meeting-rooms/), [Meeting Rooms II (#253)](https://leetcode.com/problems/meeting-rooms-ii/)
- Modified Binary Search: [Search in Rotated Sorted Array (#33)](https://leetcode.com/problems/search-in-rotated-sorted-array/), [Find Minimum in Rotated Sorted Array (#153)](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/), [Search a 2D Matrix (#74)](https://leetcode.com/problems/search-a-2d-matrix/), [Find Peak Element (#162)](https://leetcode.com/problems/find-peak-element/), [First Bad Version (#278)](https://leetcode.com/problems/first-bad-version/)
- Binary Tree Traversal: [Binary Tree Inorder Traversal (#94)](https://leetcode.com/problems/binary-tree-inorder-traversal/), [Binary Tree Preorder Traversal (#144)](https://leetcode.com/problems/binary-tree-preorder-traversal/), [Binary Tree Postorder Traversal (#145)](https://leetcode.com/problems/binary-tree-postorder-traversal/), [Kth Smallest Element in a BST (#230)](https://leetcode.com/problems/kth-smallest-element-in-a-bst/), [Validate Binary Search Tree (#98)](https://leetcode.com/problems/validate-binary-search-tree/)
- Depth-First Search (DFS): [Path Sum (#112)](https://leetcode.com/problems/path-sum/), [Path Sum II (#113)](https://leetcode.com/problems/path-sum-ii/), [Clone Graph (#133)](https://leetcode.com/problems/clone-graph/), [Course Schedule II (#210)](https://leetcode.com/problems/course-schedule-ii/), [Number of Islands (#200)](https://leetcode.com/problems/number-of-islands/)
- Breadth-First Search (BFS): [Binary Tree Level Order Traversal (#102)](https://leetcode.com/problems/binary-tree-level-order-traversal/), [Rotting Oranges (#994)](https://leetcode.com/problems/rotting-oranges/), [Word Ladder (#127)](https://leetcode.com/problems/word-ladder/), [Minimum Depth of Binary Tree (#111)](https://leetcode.com/problems/minimum-depth-of-binary-tree/), [Walls and Gates (#286)](https://leetcode.com/problems/walls-and-gates/)
- Shortest Path: [Network Delay Time (#743)](https://leetcode.com/problems/network-delay-time/), [Cheapest Flights Within K Stops (#787)](https://leetcode.com/problems/cheapest-flights-within-k-stops/), [Path with Maximum Probability (#1514)](https://leetcode.com/problems/path-with-maximum-probability/), [Swim in Rising Water (#778)](https://leetcode.com/problems/swim-in-rising-water/), [Path with Minimum Effort (#1631)](https://leetcode.com/problems/path-with-minimum-effort/)
- Matrix Traversal: [Number of Islands (#200)](https://leetcode.com/problems/number-of-islands/), [Flood Fill (#733)](https://leetcode.com/problems/flood-fill/), [Surrounded Regions (#130)](https://leetcode.com/problems/surrounded-regions/), [Max Area of Island (#695)](https://leetcode.com/problems/max-area-of-island/), [Pacific Atlantic Water Flow (#417)](https://leetcode.com/problems/pacific-atlantic-water-flow/)
- Backtracking: [Subsets (#78)](https://leetcode.com/problems/subsets/), [Permutations (#46)](https://leetcode.com/problems/permutations/), [Combination Sum (#39)](https://leetcode.com/problems/combination-sum/), [N-Queens (#51)](https://leetcode.com/problems/n-queens/), [Word Search (#79)](https://leetcode.com/problems/word-search/)
- Prefix Search (Trie): [Implement Trie (#208)](https://leetcode.com/problems/implement-trie-prefix-tree/), [Word Search II (#212)](https://leetcode.com/problems/word-search-ii/), [Design Add and Search Words Data Structure (#211)](https://leetcode.com/problems/design-add-and-search-words-data-structure/), [Replace Words (#648)](https://leetcode.com/problems/replace-words/), [Longest Word in Dictionary (#720)](https://leetcode.com/problems/longest-word-in-dictionary/)
- Greedy: [Jump Game (#55)](https://leetcode.com/problems/jump-game/), [Jump Game II (#45)](https://leetcode.com/problems/jump-game-ii/), [Gas Station (#134)](https://leetcode.com/problems/gas-station/), [Task Scheduler (#621)](https://leetcode.com/problems/task-scheduler/), [Partition Labels (#763)](https://leetcode.com/problems/partition-labels/)
- Dynamic Programming: [Climbing Stairs (#70)](https://leetcode.com/problems/climbing-stairs/), [House Robber (#198)](https://leetcode.com/problems/house-robber/), [Coin Change (#322)](https://leetcode.com/problems/coin-change/), [Longest Common Subsequence (#1143)](https://leetcode.com/problems/longest-common-subsequence/), [Longest Increasing Subsequence (#300)](https://leetcode.com/problems/longest-increasing-subsequence/), [Partition Equal Subset Sum (#416)](https://leetcode.com/problems/partition-equal-subset-sum/), [Edit Distance (#72)](https://leetcode.com/problems/edit-distance/)

## Worth learning next

- Map patterns to backend work: sliding windows and monotonic deques in rate limiters, heaps in schedulers and top-k analytics, tries in autocomplete and routing tables.
- Practise the DP patterns post (knapsack, LCS, grid DP) for senior-level interview loops.
- Graph shortest paths (Dijkstra, Bellman-Ford) as the base for routing and dependency problems.

## Source

- Issue on the web: https://blog.algomaster.io/p/20-dsa-patterns
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bd9c2164c8506e)
