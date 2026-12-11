---
title: "Why Node's event loop monitor can miss a 3-second stall"
source: "Node Weekly"
date: 2026-12-03
topic: nodejs
tags: [nodejs, event-loop, observability, npm, security]
link: "https://nodeweekly.com/issues/650"
---

## Summary

Node Weekly #650 leads with NestJS gaining a direct node:http adapter, npm's creator ending free fixes for tar 7, and a write-up showing that `monitorEventLoopDelay()` can badly under-report a long event loop block. It also flags upcoming security releases for all supported Node lines and several runtime and tooling releases worth tracking.

## Key takeaways

- NestJS can now run directly on `node:http` without Express, for up to roughly 50% more requests per second; it becomes the default in Nest 13.
- tar 8 ships dozens of security fixes that will not be backported to tar 7 (still bundled with npm); code that extracts third-party tarballs should migrate to tar 8.
- `monitorEventLoopDelay()` can report a p99 of about 11 ms (and sometimes miss the max) after a 3-second block because it does not correct for skipped samples; do not rely on it alone to detect stalls.
- Node 26.14 LTS adds `fs.mkstemp()` for atomic temp-file creation; security releases for 26.x, 24.x and 22.x (most severe rated HIGH) are due on or shortly after December 9.
- Import Text (`import ... with { type: 'text' }`) reached TC39 Stage 4 and is unflagged on Node's main branch.
- npm staged publishing now supports releasing a batch of related packages with a single 2FA approval.

## Worth learning next

- How event loop delay histograms sample, and how to add a watchdog (e.g. a timer-drift check) that catches long blocks in production services.
- Plan the December Node security upgrade and audit dependencies that pull in tar 7.
