---
title: "Issue #645: Gamedev.js Jam 2026 winners announced, GemShell, and 8-Bit Tennis"
source: "Gamedev.js Weekly"
date: 2026-05-16
topic: nodejs
tags: [javascript, digest, game-development, webgl]
link: ""
gmail_thread: "19e2d97dfe66f092"
---

## Summary

A light week for web game development. The articles are mostly industry reading: why video codecs remain painful in games, the rise of mix-and-match indie publishers, labour instability on the MTG Arena team and a cut Baldur's Gate 2 plot. The one tutorial covers building performant 3D web experiences with WebGL and Three.js end to end. The newsletter announces the Gamedev.js Jam 2026 winners and challenge picks, and the tools section has GemShell (wrapping HTML5 games as native apps) and PixiJS 8.17.

## Key takeaways

- The Three.js tutorial treats performance as a pipeline concern, from scene setup through asset preparation to deployment, rather than a last-minute tweak; most 3D web slowness comes from assets and draw calls, not JavaScript.
- Playing video inside games is still hard across platforms because of codec licensing and hardware-decoding differences, so developers resort to workarounds like re-encoding per platform.
- Wrapping an HTML5/JS game as a native desktop or mobile app (GemShell) is a common way to ship web-built games to stores.
- PixiJS keeps shipping steady 8.x releases (8.17 here), so it remains the default 2D WebGL renderer for browser games.

## Links

### Articles

- Video codecs are a nightmare for game developers, but there's no solution in sight (Game Developer) — Diego Argüello on the lengths developers go to just to make video play in games. (not read: fetch limit)
- "The old school publishing model is dead" - Silver Lining Interactive joins the new wave of pick and mix publishers (GamesIndustry.biz) — Founder Luke Keighran on an open market where publishers offer services à la carte. (not read: fetch limit)
- The workers behind MTG Arena say success hasn't protected them from instability (Polygon) — Union organisers speak ahead of a June election. (not read: fetch limit)
- Baldur's Gate 2 almost had a 'time travel plot' (PC Gamer) — A cut storyline that would have let players visit a future ruled by BG1's villain. (not read: fetch limit)

### Tutorials

- WebGL and Three.js: building 3D web experiences that actually perform (Simplified Media) — The full pipeline from scene setup to deployment with the optimisation techniques the authors use in their own projects and asset pipeline. (not read: fetch limit)

### Competitions

- Gamedev.js Jam 2026 winners announced, best entries from the jam's challenges, and the new jam t-shirt — The newsletter's own jam results. (not read: fetch limit)

### Demos and games

- Grid run, Modern visual, the dweet of the week "organic spiral" and the game 8-Bit Tennis — Browser demos and a game featured this week. (not read: fetch limit)

## Packages and tools

- [GemShell](https://gemshell.dev/) — Packages HTML5 games as native desktop and mobile apps. · area: build-tooling
- [pixi.js](https://www.npmjs.com/package/pixi.js) — Fast 2D WebGL/WebGPU renderer for the web; 8.17 released. · area: frontend-ui
- [three](https://www.npmjs.com/package/three) — 3D library for WebGL used in this week's performance tutorial. · area: frontend-ui

## Worth learning next

- Three.js performance basics (draw calls, instancing, texture compression) if you ever build 3D dashboards or visualisations.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e2d97dfe66f092)
