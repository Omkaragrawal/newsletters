---
title: "Issue #646: Spears N' Coins, GMRT, and Dynamine"
source: "Gamedev.js Weekly"
date: 2026-05-22
topic: nodejs
tags: [javascript, digest, game-development, webgl, typescript]
link: ""
gmail_thread: "19e4fe11133c99db"
---

## Summary

A short week for web game development. The articles are industry reading on MMOs making a comeback, text animation tips from Latin American indie developers, the end of Destiny, and a game that simulates the Strait of Hormuz shipping crisis. The one tutorial builds a tiny endless runner in Phaser 4.1 and TypeScript, and the tools section covers GameMaker's new GMRT runtime and the Three.js r184 release, followed by a few browser demos and the game Dynamine.

## Key takeaways

- Three.js r184 adds HTMLTexture, a NodeMaterial compatibility layer for WebGLRenderer, non-blocking compileAsync() and dynamic lights in WebGPURenderer, and claims about 3x faster TSL shader compilation; the WebGPU path keeps maturing.
- Phaser 4.1 with TypeScript is a practical stack for small HTML5 games; the tutorial rebuilds Dashy Panda's collect-coins, dodge-spikes loop as Spears N' Coins.
- GameMaker's GMRT is a new runtime aimed at larger, professional workflows, a sign that engine vendors are rebuilding runtimes rather than patching old ones.

## Links

### Articles

- "People want MMOs, and the sales of New World proved it" (GamesIndustry.biz) — Cryptic Studios' Jack Emmert argues MMOs are ripe for reinvention, pointing to players still in World of Warcraft. (not read: failed)
- LATAM indie devs lay out how to improve your text animation (Game Developer) — Tips for animating on-screen text so players actually read it. (not read: failed)
- The internet reacts to the end of Bungie's sci-fi MMO Destiny (Kotaku) — Reactions to the series' end. (not read: failed)
- Everyone's a loser in Strait of Hormuz game that simulates global crisis (Ars Technica) — A simulation where players look for the least-bad options at a shipping chokepoint. (not read: failed)

### Tutorials

- [HTML5 game Spears N' Coins with Phaser 4.1 and TypeScript](https://emanueleferonato.com/2026/05/20/html5-game-spears-n-coins-with-phaser-4-1-and-typescript-a-tiny-endless-runner-like-dashy-panda/) — Emanuele Feronato rebuilds the Dashy Panda mechanic (collect coins, avoid spikes) as a tiny endless runner. (not read: fetch limit)

### Tools

- GameMaker launches GMRT: the runtime professional developers have been waiting for — Announcement of GameMaker's next-generation runtime for larger-scale development. (not read: fetch limit)
- [Three.js r184 released](https://github.com/mrdoob/three.js/releases/tag/r184) — HTMLTexture, LightProbeGrid diffuse GI, NodeMaterial compatibility for WebGLRenderer, redesigned DevTools, compileAsync() and dynamic lights in WebGPURenderer, faster TSL compilation and wider USDLoader support.

### Demos and games

- Yotta, a parallelizable cloth simulation, the dweet of the week "VHS", and the game Dynamine — Browser demos and a game featured this week. (not read: failed)

## Packages and tools

- [three](https://www.npmjs.com/package/three) — 3D library for WebGL and WebGPU; r184 released. · area: frontend-ui
- [phaser](https://www.npmjs.com/package/phaser) — HTML5 game framework; version 4.1 used in this week's tutorial. · area: frontend-ui
- [GameMaker](https://gamemaker.io/) — Game engine whose new GMRT runtime launched. · area: build-tooling

## Worth learning next

- Try Three.js's WebGPURenderer and TSL if you build browser 3D views; compare compile times with the WebGL path.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e4fe11133c99db)
