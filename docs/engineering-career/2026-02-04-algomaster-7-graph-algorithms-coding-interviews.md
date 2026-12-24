---
title: "7 Graph Algorithms You Should Know for Coding Interviews in 2026"
source: "AlgoMaster"
date: 2026-02-04
topic: engineering-career
tags: [algorithms, dsa, coding-interviews, interview-prep, graphs]
link: "https://blog.algomaster.io/p/7-graph-algorithms-you-should-know"
gmail_thread: "19c26d2fe51819fb"
---

## Summary

A guest post by a Codeforces International Grandmaster claims graphs appear in about 35-40% of big-tech coding interviews and that seven patterns cover about 85% of them: BFS, DFS, Dijkstra, topological sort (Kahn's algorithm), Union-Find, minimum spanning tree (Kruskal) and bipartite checking. For each it explains when to reach for it, how it works with pseudocode, a worked sample problem and a LeetCode practice list. It closes with a cue-to-algorithm mapping and advice to implement each from scratch under a 20-30 minute limit.

## Key takeaways

- Match the wording to the algorithm: unweighted "minimum steps" means BFS; non-negative weights and "minimum cost" means Dijkstra; "prerequisites" or "dependencies" means topological sort; "minimum cost to connect everything" means MST; "split into two groups" means bipartite two-colouring.
- BFS finds shortest paths in unweighted graphs because the queue visits nodes level by level; grids are graphs where each cell's neighbours are up, down, left and right.
- Directed-graph cycle detection with DFS needs three states (unvisited, in progress, done): reaching an in-progress node is a back edge, so a cycle.
- In Dijkstra, skip a popped heap entry whose distance is worse than the best known (`if d > dist[node] continue`); with non-negative weights the first pop of a node is final.
- Kahn's algorithm doubles as cycle detection: if the queue empties before every node is output, the dependency graph has a cycle (useful for build systems and job schedulers).
- Union-Find with path compression and union by rank gives near-constant connectivity checks and powers Kruskal's MST and "redundant edge" detection.

## Links

- [Repovive graph theory roadmap](https://repovive.com/roadmaps/graph-theory) — The free roadmap this post is based on, from graph representations and BFS/DFS through shortest paths, spanning trees, network flow and matching, with general and grid practice problems.

### BFS practice

- [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) — Shortest clear path across a 0/1 grid with 8-directional moves; classic grid BFS. (not read: fetch limit)
- [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) — Minutes until every orange rots when rot spreads to neighbours each minute; multi-source BFS. (not read: fetch limit)
- [Number of Islands](https://leetcode.com/problems/number-of-islands/) — Count connected land regions in a grid; flood fill by BFS or DFS. (not read: fetch limit)
- [01 Matrix](https://leetcode.com/problems/01-matrix/) — Distance from each cell to the nearest 0; multi-source BFS from all zeros. (not read: fetch limit)
- [Word Ladder](https://leetcode.com/problems/word-ladder/) — Fewest one-letter transformations between two words; BFS over an implicit word graph. (not read: fetch limit)

### DFS practice

- [Clone Graph](https://leetcode.com/problems/clone-graph/) — Deep-copy a graph while tracking visited nodes. (not read: fetch limit)
- [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) — Count connected components in an adjacency matrix; DFS or Union-Find. (not read: fetch limit)
- [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) — Largest connected land region in a grid. (not read: fetch limit)
- [Course Schedule](https://leetcode.com/problems/course-schedule/) — Can all courses be finished given prerequisites? Cycle detection in a directed graph (also solvable with topological sort). (not read: fetch limit)
- [All Paths From Source to Target](https://leetcode.com/problems/all-paths-from-source-to-target/) — Enumerate every path in a DAG with DFS and backtracking. (not read: fetch limit)

### Dijkstra practice

- [Network Delay Time](https://leetcode.com/problems/network-delay-time/) — Time for a signal from one node to reach all nodes: Dijkstra, then take the maximum distance. (not read: fetch limit)
- [Path with Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) — Grid path minimising the largest height step; Dijkstra on a different cost function. (not read: fetch limit)
- [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) — Cheapest route with a cap on stops; modified Dijkstra or Bellman-Ford. (not read: fetch limit)
- [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) — Earliest time to cross a grid as water rises; minimise the maximum cell on the path. (not read: fetch limit)

### Topological sort practice

- [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) — Return a valid course order or empty if a cycle exists; Kahn's algorithm. (not read: fetch limit)
- [Alien Dictionary](https://leetcode.com/problems/alien-dictionary/) — Derive letter order from sorted alien words, then topologically sort it. (not read: fetch limit)
- [Parallel Courses](https://leetcode.com/problems/parallel-courses/) — Minimum semesters to finish courses with prerequisites; level-by-level Kahn's. (not read: fetch limit)

### Union-Find practice

- [Redundant Connection](https://leetcode.com/problems/redundant-connection/) — Find the extra edge that turned a tree into a cyclic graph. (not read: fetch limit)
- [Accounts Merge](https://leetcode.com/problems/accounts-merge/) — Merge accounts that share an email; Union-Find over emails. (not read: fetch limit)
- [Satisfiability of Equality Equations](https://leetcode.com/problems/satisfiability-of-equality-equations/) — Check whether a set of == and != constraints between variables can all hold. (not read: fetch limit)

### MST practice

- [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) — Minimum total Manhattan distance to connect points; Kruskal or Prim. (not read: fetch limit)
- [Connecting Cities With Minimum Cost](https://leetcode.com/problems/connecting-cities-with-minimum-cost/) — Cheapest set of roads joining all cities. (not read: fetch limit)
- [Find Critical and Pseudo-Critical Edges in MST](https://leetcode.com/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/) — Classify edges by whether every, some or no MST uses them. (not read: fetch limit)

### Bipartite practice

- [Is Graph Bipartite?](https://leetcode.com/problems/is-graph-bipartite/) — Two-colour each component with BFS or DFS. (not read: fetch limit)
- [Possible Bipartition](https://leetcode.com/problems/possible-bipartition/) — Split people into two groups so no two who dislike each other share a group. (not read: fetch limit)

## Worth learning next

- Topological sort applied to real backend work: job DAGs, migration ordering and dependency resolution.
- Dijkstra and its variants (bounded stops, minimax paths) for routing and latency-weighted service graphs.
- Strongly connected components and network flow, the next topics the roadmap covers.

## Source

- Issue on the web: https://blog.algomaster.io/p/7-graph-algorithms-you-should-know
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c26d2fe51819fb)
