---
title: "Coding Challenge #145 - Disk Analyser"
source: "Coding Challenges"
date: 2026-11-07
topic: devops-observability
tags: [coding-challenge, linux, file-io, filesystems]
link: "https://codingchallenges.substack.com/p/coding-challenge-145-disk-analyser"
gmail_thread: "1a1b540a060c4788"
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

## Links

- [GrandPerspective](https://grandperspectiv.sourceforge.net/) — Free, open-source macOS utility that draws disk usage as a treemap with each file sized by its space; the site offers it on SourceForge or as a paid App Store build, with filtering and colour schemes.
- [WinDirStat](https://windirstat.net/) — Free, open-source Windows tool that shows which files and folders use disk space and helps clean them up.
- [Treemapping](https://en.wikipedia.org/wiki/Treemapping) — Wikipedia article on drawing a hierarchy as nested rectangles whose areas follow a value; it credits the 1994 squarified approach with making rectangles closer to square, at the cost of ordering and stability.
- [Coding Challenges Shared Solutions](https://github.com/CodingChallengesFYI/SharedSolutions) — Community GitHub repo where readers add links to their solutions; its Solutions folder has one markdown page per challenge (wc, JSON parser, Redis server, grep and more), and new entries come in by pull request.

## Packages and tools

- [DaisyDisk](https://daisydiskapp.com/) — Commercial macOS disk analyser, named as one of the tools the challenge is modelled on · area: utilities
- [GrandPerspective](https://grandperspectiv.sourceforge.net/) — Open-source macOS treemap disk usage viewer, suggested for hands-on comparison · area: utilities
- [WinDirStat](https://windirstat.net/) — Open-source Windows disk usage analyser and cleanup tool, the other suggested reference · area: utilities
- [GNU coreutils](https://www.gnu.org/software/coreutils/) — Supplies `du`, `df`, `ls`, `head` and `truncate`, used to build the test tree and to check disk usage against apparent size · area: cli-terminal
- [GNU findutils](https://www.gnu.org/software/findutils/) — Provides `find`, used in the tests to count items and to checksum every file before and after a scan · area: cli-terminal
- [WSL](https://learn.microsoft.com/en-us/windows/wsl/) — Windows Subsystem for Linux, suggested for running the test-setup commands on Windows · area: devops-infra

## Worth learning next
- Implement the scanner in Node.js with `fs.promises.lstat` and a bounded worker pool, using `blocks * 512` for real usage and `ino`/`dev` for hard-link dedupe.
- Add reclaimable rules for Docker images and build caches, which tie in to everyday container work.

## Source

- Issue on the web: https://codingchallenges.substack.com/p/coding-challenge-145-disk-analyser
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1b540a060c4788)
