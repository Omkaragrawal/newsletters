---
title: "Coding Challenge #141 - Tail"
source: "Coding Challenges"
date: 2026-10-17
topic: devops-observability
tags: [coding-challenge, logging, file-io, linux]
link: "https://codingchallenges.substack.com/p/coding-challenge-141-tail"
---

## Summary

This week's challenge is to rebuild the Unix `tail` utility, from printing the last N lines up to a robust `-f` follow mode. The steps add `-n`, `-n +NUM`, `-c` bytes mode, stdin input, multiple files with headers, and then efficient reading of huge files by seeking from the end. Follow mode starts as polling and is then upgraded to OS file notifications (inotify on Linux, kqueue on macOS/BSD). The later steps handle truncation, log rotation via `-F` (follow by name rather than by file handle), multiple followed files, `-q` and clean Ctrl+C shutdown.

## Key takeaways

- Read the tail of a large file by seeking to the end and reading backwards in chunks until enough newlines are found; `seq 1 5000000` makes a good benchmark file.
- Stdin can't be seeked, so keep a ring buffer of the last N lines (or bytes) while streaming.
- Prefer inotify or kqueue over a polling loop for near-instant updates, but keep polling as a fallback for filesystems without notifications.
- Detect copy-and-truncate rotation by noticing the file got shorter than the last read offset, then restart from offset 0.
- `-f` follows the open file descriptor (it keeps reading a renamed file), while `-F` follows the path and reopens when a new file appears, which is what logrotate's rename-and-create needs.
- Release watchers and file handles on SIGINT so the tool exits cleanly.

## Worth learning next

- Node.js `fs.watch` vs `fs.watchFile` and how they map to inotify/kqueue
- How log shippers (Fluent Bit, Vector, Promtail) track file offsets across rotation
