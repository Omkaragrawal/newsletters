---
title: "Issue #641: Bots learn to move like players, Gamedev.js Jam 2026 started, and Phaser 4 released"
source: "Gamedev.js Weekly"
date: 2026-04-18
topic: nodejs
tags: [javascript, digest, game-development, phaser]
link: ""
gmail_thread: "19da0e4fdbe388c7"
---

## Summary

Gamedev.js Weekly #641 (17 April 2026) rounds up web game development news. The headline items are the final Phaser 4.0.0 release with a rebuilt WebGL renderer, the start of Gamedev.js Jam 2026 (theme: machines), and a tutorial on generating bot navigation graphs by simulating player inputs. Industry articles cover the Stop Killing Games hearing in the European Parliament, leaked "SteamGPT" files hinting at AI moderation on Steam, Supergiant on Hades founding a subgenre, and a survey on games-industry redundancies.

## Key takeaways

- Instead of hand-coding bot paths, simulate the player's real inputs (run, jump, grapple) from every floor point headlessly and faster than real time, then join the reachable positions into a navigation graph; a complex map is mapped in seconds and new mechanics need no new path code.
- Phaser 4.0.0 replaces the v3 pipeline system with small node-based render nodes, merges FX and masks into one Filter system and adds GPU layers for very large sprite and tilemap counts, while keeping the familiar API.
- Phaser 4 ships AI agent skill files in its repo, including one for v3-to-v4 migration, a sign that libraries now document themselves for coding agents too.
- A Skillsearch survey found 22% of games-industry staff were laid off in the past year and 44% have considered leaving the industry.

## Links

### Articles

- Stop Killing Games delivers "absolutely incredible" hearing in European Parliament (PC Gamer) — The consumer campaign against games being shut down after purchase got a positive reception from MEPs. (not read: link not resolved)
- What leaked "SteamGPT" files could mean for the PC gaming platform's use of AI (Ars Technica) — Leaked files suggest Valve may use AI tools to help moderators sort through large volumes of suspicious incidents. (not read: link not resolved)
- Hades devs: accidentally inventing a subgenre was "surreal" (Game Developer) — Supergiant reflects on the success of the Hades series. (not read: link not resolved)
- 44% of games industry professionals have considered leaving the industry as a result of redundancies (GamesIndustry.biz) — A Skillsearch report on layoffs and attrition in games. (not read: link not resolved)

### Tutorials

- [Letting Bots Learn to Move Like Players](https://remvst.substack.com/p/letting-bots-learn-to-move-like-players) — For a 2D multiplayer platformer shooter, the author replaced brittle per-level bot movement code with headless simulations of basic inputs from floor points, linking the positions reached into a navigation graph that bots path-find over, including shortcuts; larger levels and moving platforms may need refinement.

### Competitions

- [Gamedev.js Jam 2026 start and theme announcement](https://dev.to/end3r/gamedevjs-jam-2026-start-and-theme-announcement-1pie) — The 13-day jam runs 13 to 26 April 2026 with the theme "machines" and five optional challenges (open source on GitHub, Phaser, YouTube Playables, Wavedash, Ethereum).
- Ludum Dare 59 lives, countdown to 64 — A post on the Ludum Dare jam continuing. (not read: link not resolved)

### Tools

- [Phaser v4.0.0](https://github.com/phaserjs/phaser/discussions/7274) — Release notes for Phaser 4: node-based render nodes, a unified Filter system, SpriteGPULayer and TilemapGPULayer, six tint modes, new Gradient and Noise objects, one-call lighting, plus a migration guide and agent skill files.
- Migrating from Phaser 3 to Phaser 4 — The official migration guide for moving projects to v4. (not read: link not resolved)
- New ad format supported by Playgama: advanced banners — Playgama's web games platform adds a richer banner ad format. (not read: link not resolved)

### Demos and games

- Demos Mitosis, Neonoise and the dweet of the week (the spine); games Brighten Up and Beam Moo Up. (not read: link not resolved)

## Packages and tools

- [phaser](https://www.npmjs.com/package/phaser) — HTML5 game framework; 4.0.0 released with a rebuilt WebGL renderer and Filter system. · area: frontend-ui
- [Playgama](https://playgama.com/) — Web games distribution and monetisation platform; adds advanced banner ads. · area: frontend-ui

## Worth learning next

- Simulation-generated graphs are a general trick: think about where a backend could precompute reachable states (for example workflow or state-machine transitions) instead of hand-writing rules.
- Read how Phaser 4 structures its agent skill files and consider the same for internal Node.js libraries your team's coding agents use.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19da0e4fdbe388c7)
