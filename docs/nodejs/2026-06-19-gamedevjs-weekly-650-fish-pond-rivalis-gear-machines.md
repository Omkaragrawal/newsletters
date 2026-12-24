---
title: "Issue #650: Fish pond, Rivalis, and In the Hall of the Gear Machines"
source: "Gamedev.js Weekly"
date: 2026-06-19
topic: nodejs
tags: [javascript, digest, game-development, phaser, websockets]
link: ""
gmail_thread: "19ee08167a7d5046"
---

## Summary

A light web game development issue. The tech items are a PixiJS fish-pond workshop (sprites, TilingSprite and the displacement filter), Rivalis, an open-source real-time multiplayer framework for Node.js, and the Phaser 4.2.0 release with Mesh2D, stencil rendering and a new AlphaStrategy option. The articles are industry news (Poncle reviewing a Fortnite collaboration after Epic's AI announcement, Pokémon Go location data feeding AI with military drone uses, Steam Controller reservations slipping to 2027), plus the js13kGames 2026 countdown, a few demos, two videos and three browser games. A playtesting tool promo is left out.

## Key takeaways

- Rivalis gives Node.js developers rooms, actors and a binary wire protocol over WebSockets for multiplayer games, an alternative to rolling your own on Socket.IO.
- Phaser 4.2.0 adds Mesh2D (deformable 2D meshes) and stencil-based rendering, useful for masking and skeletal animation such as Spine.
- PixiJS's displacement filter plus a TilingSprite is a cheap way to fake water ripples in 2D scenes.
- Player data collected by games (Pokémon Go scans) can end up training AI for very different uses, a reminder to read data-reuse terms.

## Links

Most links in this issue go through Mailchimp tracking redirects; items without a clean URL are listed by title.

### Articles

- Vampire Survivors dev "reviewing" Fortnite collab after Epic's AI announcement (Game Developer) — Poncle publicly questioned the collaboration within hours of Epic's AI news. (not read: failed)
- Pokémon Go players unwittingly contributed to tech with military drone uses (Ars Technica) — How data from the game's players was repurposed for AI with defence applications. (not read: failed)
- Steam Controller demand is so high that new reservations won't be fulfilled until 2027 (PC Gamer) — Valve's queue now gives better estimates, but they are long. (not read: failed)

### Tutorials

- Fish pond workshop with PixiJS (PixiJS Tutorials) — Builds a virtual pond of fish while teaching Sprites, TilingSprite and the Displacement Filter. (not read: failed)

### Competitions

- Countdown to js13kGames 2026 — The yearly 13 KB JavaScript game jam is approaching. (not read: failed)

### Tools

- [Rivalis multiplayer for Phaser games](https://phaser.io/news/2026/05/rivalis-multiplayer-phaser-games) — Open-source real-time framework for Node.js with WebSockets, rooms and actors. (not read: fetch limit)
- [Phaser v4.2.0 released](https://phaser.io/news/2026/06/phaser-v4-2-0-released) — Release adding Mesh2D, stencil rendering and AlphaStrategy. (not read: fetch limit)

### Demos, videos and games

- Demos: Mediterranean drift; Sub-quantum cellular automata; Dweet of the week. (not read: failed)
- Chong-U: vibe coding an entire Street Fighter game with AI (Cursor, Codex, Opus 4.8) — Video of building a fighting game mostly with AI coding tools. (not read: failed)
- The PrimeTime: the craziest coding contest ever — Video. (not read: failed)
- Games: In the Hall of the Gear Machines; Draft Punks; Orb Knight. (not read: failed)

## Packages and tools

- [@rivalis/core](https://www.npmjs.com/package/@rivalis/core) — Real-time multiplayer framework for Node.js (rooms, actors, binary protocol over WebSockets). · area: http-networking
- [phaser](https://www.npmjs.com/package/phaser) — HTML5 game framework; 4.2.0 adds Mesh2D, stencil rendering and AlphaStrategy. · area: frontend-ui
- [pixi.js](https://www.npmjs.com/package/pixi.js) — 2D WebGL rendering engine used in the fish pond workshop. · area: frontend-ui
- [Cursor](https://cursor.com/) — AI code editor used in the vibe-coding video. · area: ai-llm

## Worth learning next

- Room and actor patterns for WebSocket servers in Node.js, and binary message encoding.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ee08167a7d5046)
