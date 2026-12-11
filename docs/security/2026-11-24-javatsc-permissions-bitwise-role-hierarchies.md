---
title: "Day 88: Permissions System - Bitwise Logic for Role Hierarchies and Overwrites"
source: "Build Discord With Java"
date: 2026-11-24
topic: security
tags: [authorization, rbac, performance, bitmasks]
link: "https://javatsc.substack.com/p/day-88-permissions-system-bitwise"
---

## Summary

A lesson in a build-Discord course on modelling role permissions as bitmasks instead of a roles/permissions join table turned into a `Set<String>`. A measured benchmark shows the bitwise check running about 3.8x faster on a hot path, with the rest of the lesson (role hierarchy and channel overwrites) for paid readers.

## Key takeaways

- Model each permission as a bit, a role's permission set as an integer, membership checks as AND and combining roles as OR; Discord's public API represents permissions this way.
- Measured on a ten-role guild over three million checks: 11.9M checks/s bitwise versus 3.1M checks/s with a HashSet rebuilt from the role join.
- The cost of the naive model shows up as allocation rate and GC pauses on hot paths (every message send, reaction, voice join), not as errors, so it is easy to miss.
- A relational many-to-many schema is fine for storage and admin; the per-request check should not need a query or string hashing.

## Worth learning next

- Bitmask permissions in Node.js (BigInt for more than 31-53 bits) and caching resolved permissions per member.
- RBAC versus ABAC trade-offs for multi-tenant backends.
