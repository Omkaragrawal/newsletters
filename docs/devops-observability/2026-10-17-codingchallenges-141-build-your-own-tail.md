---
title: "Coding Challenge #141 - Tail"
source: "Coding Challenges"
date: 2026-10-17
topic: devops-observability
tags: [coding-challenge, logging, file-io, linux]
link: "https://codingchallenges.substack.com/p/coding-challenge-141-tail"
gmail_thread: "1a148e50906b5689"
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

## Links

- [Coding Challenges Shared Solutions](https://github.com/CodingChallengesFYI/SharedSolutions) — Community GitHub repo where readers add links to their solutions; its Solutions folder has one markdown page per challenge (wc, JSON parser, Redis server, grep and more), and new entries come in by pull request.

## Packages and tools

- [GNU coreutils](https://www.gnu.org/software/coreutils/) — Provides the real `tail` (including `-f` and `-F`) to compare against, plus `seq`, `cat`, `mv` and the other commands the steps use to build test files · area: cli-terminal
- [logrotate](https://github.com/logrotate/logrotate) — Log rotation tool; its rename-and-create and copy-and-truncate modes are the cases follow-by-name and truncation detection must survive · area: devops-infra
- [inotify](https://man7.org/linux/man-pages/man7/inotify.7.html) — Linux kernel API for file-change notifications, suggested to replace the polling loop in follow mode · area: utilities
- [kqueue](https://man.freebsd.org/cgi/man.cgi?query=kqueue) — BSD and macOS kernel event notification interface, the equivalent of inotify on those systems · area: utilities
- [gzip](https://www.gnu.org/software/gzip/) — Standard compression tool, mentioned in the challenge alongside rotated log files · area: utilities
- [mtail](https://github.com/google/mtail) — Google tool that follows log files and turns matched lines into metrics, named as a related tool · area: observability
- [MultiTail](https://www.vanheusden.com/multitail/) — Terminal program that follows several files at once in split windows, named as a related tool · area: cli-terminal

## Worth learning next

- Node.js `fs.watch` vs `fs.watchFile` and how they map to inotify/kqueue
- How log shippers (Fluent Bit, Vector, Promtail) track file offsets across rotation

## Source

- Issue on the web: https://codingchallenges.substack.com/p/coding-challenge-141-tail
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a148e50906b5689)
