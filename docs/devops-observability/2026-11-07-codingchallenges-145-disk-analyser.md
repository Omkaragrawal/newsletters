---
title: "Coding Challenge #145 - Disk Analyser"
source: "Coding Challenges"
date: 2026-11-07
topic: devops-observability
tags: [coding-challenge, linux, file-io, filesystems]
link: "https://codingchallenges.substack.com/p/coding-challenge-145-disk-analyser"
---

## Summary
This week's challenge is to build a disk space analyser in the style of DaisyDisk or WinDirStat, as a terminal, web or desktop app. Over twelve steps you scan a directory tree read-only, compute real disk usage versus apparent size, handle hard links and symlinks correctly, draw a squarified treemap, and add age colouring and largest-file views. The later steps build a safe cleanup flow: detect reclaimable caches and build folders, stage items without touching disk, review with protected paths and re-checks, and move items to the Trash while reporting what actually changed.

## Key takeaways
- Apparent size and allocated disk usage differ: sparse files can claim 1 GB while using almost nothing, and tiny files still occupy a full block.
- Count hard-linked storage once (track inode numbers) and never follow symlinks, or totals double and loops become possible.
- Scan directories in parallel and show live progress to keep the tool fast and responsive on large trees.
- A directory's "age" should be its most recently modified descendant, so one fresh file marks the folder as active.
- Staged totals must deduplicate nested items and hard links; predicted free space = current free space + staged total.
- Safe deletion means a review screen, refusing protected system paths and paths outside the scan root, re-validating each path right before acting, and moving to Trash instead of deleting.

## Worth learning next
- Implement the scanner in Node.js with `fs.promises.lstat` and a bounded worker pool, using `blocks * 512` for real usage and `ino`/`dev` for hard-link dedupe.
- Add reclaimable rules for Docker images and build caches, which tie in to everyday container work.
