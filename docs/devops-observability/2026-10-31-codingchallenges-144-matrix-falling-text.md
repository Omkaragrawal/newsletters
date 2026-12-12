---
title: "Coding Challenge #144 - Matrix Falling Text Generator"
source: "Coding Challenges"
date: 2026-10-31
topic: devops-observability
tags: [coding-challenge, linux]
link: "https://codingchallenges.substack.com/p/coding-challenge-144-matrix-falling"
gmail_thread: "1a191347753648b8"
---

## Summary

This week's challenge is to build `ccmatrix`, a clone of cmatrix that fills the terminal with falling green characters like the film. It is a small program, but it teaches how a terminal really works: raw mode, drawing anywhere on the screen with escape codes, producing colours, reading key presses without Enter, and redrawing when the window is resized. The steps go from one falling character to full-screen trails, then add screensaver mode, speed and colour flags, half-width katakana and resize handling.

## Key takeaways

- Raw mode gives you key presses as they happen and full control of cursor placement. The program must restore the terminal on exit (cursor, colours, echo, screen contents) or the user is left with a broken prompt.
- Each column is a small state machine: a bright white head, a green trail a few rows long, then blank cells, each column starting at a random time and falling at its own speed.
- Command-line options need validation: `-u` takes a delay from 0 to 10 (default 4), and values out of range or not numeric must print a clear error and exit with a non-zero code. Speed can also change live with keys 0–9.
- `-C` picks a trail colour from a fixed list (an unknown colour prints the supported list), `-r` gives rainbow trails, and `-s` exits on any key or mouse event.
- `-c` draws half-width katakana, which needs a UTF-8 terminal and a font that supports them. Handling window resizes (in practice, SIGWINCH) means redrawing to the new size with no leftover pieces or columns drawn outside the window.
- Extensions: bold modes, asynchronous column speeds, a hidden-message mode, a config file, flickering characters, true-colour fades and measuring CPU use.

## Links

- [Coding Challenges Shared Solutions](https://github.com/CodingChallengesFYI/SharedSolutions) — Community GitHub repo where readers add links to their solutions; its Solutions folder has one markdown page per challenge (wc, JSON parser, Redis server, grep and more), and new entries come in by pull request.

## Packages and tools

- [cmatrix](https://github.com/abishekvashok/cmatrix) — Terminal program that shows Matrix-style falling characters; the challenge builds a clone of it called ccmatrix · area: cli-terminal

## Worth learning next

- Building the challenge in Node.js: `process.stdin.setRawMode`, ANSI escape sequences, `process.stdout.on('resize')`, and cleanup in `exit`/`SIGINT` handlers.
- Signals and terminal state on Linux (SIGWINCH, SIGINT, termios), which also matter for CLI tools and for containers run with `docker run -it`.
- Profiling a render loop's CPU use and reducing redraws by only updating changed cells.

## Source

- Issue on the web: https://codingchallenges.substack.com/p/coding-challenge-144-matrix-falling
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a191347753648b8)
