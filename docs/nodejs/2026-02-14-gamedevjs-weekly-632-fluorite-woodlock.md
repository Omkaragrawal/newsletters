---
title: "Issue #632: Countdown to Gamedev.js Jam 2026, Fluorite Game Engine, and Woodlock"
source: "Gamedev.js Weekly"
date: 2026-02-14
topic: nodejs
tags: [javascript, digest, algorithms, canvas, game-development]
link: ""
gmail_thread: "19c59197e3775e3e"
---

## Summary

A weekly digest about building games for the web. This issue announces that the seventh Gamedev.js Jam starts in two months (with a call for partners), links three game-industry articles (a new Diablo II expansion, big publishers handing franchises to indie studios, and lessons from the troubled launch of Highguard), and has one technical tutorial on turning a Tiled collision layer into a small set of merged rectangles. Tools are Fluorite, a console-grade game engine built on Flutter, and a Unity build-size plugin; the rest are browser demos and two web games. An event promo (React Summit) is left out.

## Key takeaways

- A tile map's collision layer is a dense grid with one value per cell; greedily merging runs of solid cells into maximal rectangles cuts the number of physics bodies dramatically, which speeds up collision checks.
- The same greedy rectangle-merging trick applies outside games: compressing occupancy grids, bitmaps or calendar slots into ranges.
- Fluorite, backed by Toyota, aims to bring console-grade 3D rendering to Flutter and Dart apps, a sign that UI frameworks are being stretched into real-time graphics.
- The industry pieces argue that launch execution and communication can sink a technically decent game, and that large publishers increasingly outsource fresh ideas to indie studios.

## Links

### Articles

- [Countdown to Gamedev.js Jam 2026 and call for partners](https://dev.to/end3r/countdown-to-gamedevjs-jam-2026-and-call-for-partners-4kpd) — Announcement that the seventh online web-game jam starts in two months, with an invitation for sponsors and partners. (not read: fetch limit)
- Party like it's 2001: Diablo II gets a new expansion and playable class (Ars Technica) — Blizzard adds endgame content and a Warlock class that will reach other Diablo games. (not read: link not resolved)
- The biggest gaming series are going indie (Polygon) — Big publishers are leaning on indie studios to refresh their most valuable franchises. (not read: link not resolved)
- Highguard's high-profile mistakes should be a lesson for other developers (GamesIndustry.biz) — Wildlight's launch missteps left the game in a tough spot, offered as a warning to other studios. (not read: link not resolved)

### Tutorials

- [Reducing Tiled maps to optimized collision rectangles with greedy merging](https://emanueleferonato.com/?p=15637) — Emanuele Feronato shows how to take a Tiled collision layer, a dense grid of cells, and merge contiguous solid areas into a few rectangles with a greedy algorithm. (not read: fetch limit)

### Tools

- Unity Build Optimization Tool — Unity plugin claiming to shrink builds from about 100 MB to 30 MB. (not read: link not resolved)

### Demos and games

- Breathing shutter, Lorenz attractor (chaos and prediction), and the dweet of the week (pool of blue dots) — Small creative-coding demos in the browser. (not read: link not resolved)
- Woodlock and Trois-Rivières — Two web games featured this week. (not read: link not resolved)

## Packages and tools

- [Fluorite](https://fluorite.game) — Open-source, console-grade 3D game engine fully integrated with Flutter and Dart. · area: frontend-ui

## Worth learning next

- Greedy and sweep-line algorithms on grids: merging rectangles, interval merging and run-length encoding.
- Canvas and WebGL basics if you want to build browser visualisations or a small game for a jam.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c59197e3775e3e)
