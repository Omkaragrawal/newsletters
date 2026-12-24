---
title: "Issue #659: Gamedev.js Survey open, verity engine, and LittleJS Arcade"
source: "Gamedev.js Weekly"
date: 2026-08-22
topic: nodejs
tags: [javascript, digest, game-development, webgpu]
link: "https://gamedevjsweekly.pages.dev/659"
gmail_thread: "1a02a6a7714fc13f"
---

## Summary

A short web game development digest. The technical highlights are a Codrops tutorial on relighting flat images in the browser with depth maps, Three.js Shading Language (TSL) and WebGPU, and Open SA, a from-scratch WebGPU engine that reads GTA San Andreas (RenderWare) assets. The articles are game-industry pieces: Godot's growing adoption, the cost of Sony's live-service pivot, a cloud game shut down without refunds, and more leaked GTA 6 details. The Gamedev.js Survey 2026 is open, Defold 1.13.1 shipped, and the rest is CodePen demos and the LittleJS Arcade.

## Key takeaways

- A depth map can turn a flat 2D image into a relightable surface: derive surface detail from depth, then light and self-shadow it in a WebGPU shader written in TSL, with no 3D model at all.
- WebGPU is now strong enough for hobby projects to reimplement a full classic game engine in the browser (Open SA reads RenderWare assets from GTA San Andreas).
- Godot's lightweight, open-source footprint is the main reason developers say they stay with it.
- Cloud-only versions of games can disappear with no refund, a reminder that digital purchases depend on the publisher keeping servers running.

## Links

### Articles

- [Godot adoption is rising: what are devs getting out of the engine?](https://www.gamedeveloper.com/programming/godot-adoption-is-rising-what-are-devs-enjoying-about-the-engine-) — Game Developer asks developers why they're moving to Godot; its lightweight design is the main draw. (not read: fetch limit)
- [The opportunity cost of Sony's live service pivot is enormous](https://www.gamesindustry.biz/the-opportunity-cost-of-sonys-live-service-pivot-is-enormous-opinion) — Opinion piece arguing the real cost of Sony's live-service bet is its biggest studios being largely absent through the PS5 era, not only the money. (not read: failed)
- [Developer Cold Iron Studios shuts down cloud version of $60 game with no refunds](https://arstechnica.com/gadgets/2026/08/players-lose-access-to-aliens-fireteam-elite-on-nintendo-switch-without-refunds/) — Ars Technica on Switch players losing the cloud version of Aliens: Fireteam Elite with no refunds, as a case study in fragile digital ownership. (not read: fetch limit)
- [Still more GTA 6 details from the latest leaked video](https://www.pcgamer.com/games/grand-theft-auto/still-more-gta-6-details-from-the-latest-leaked-video-traffic-cameras-car-trackers-and-drivers-that-put-up-a-fight/) — PC Gamer on traffic cameras, car trackers and NPC drivers that fight back, seen in a new leaked GTA 6 clip. (not read: fetch limit)

### Tutorials

- [Relighting images with depth maps and Three.js](https://tympanus.net/codrops/2026/08/19/relighting-images-with-depth-maps-and-three-js/) — Codrops tutorial combining depth maps, TSL and WebGPU to give flat images realistic lighting, surface detail and self-shadowing. (not read: fetch limit)

### Tools

- [Open SA](https://github.com/AlexSergey/opensa) — A from-scratch, high-performance WebGPU engine compatible with RenderWare, the engine behind GTA San Andreas. (not read: fetch limit)
- [Defold 1.13.1 released](https://defold.com/2026/08/17/Defold-1-13-1/) — Patch release of the free Defold game engine. (not read: fetch limit)

### Resources

- [Gamedev.js Survey 2026 is open](https://gamedevjs.com/survey/gamedev-js-survey-2026-is-open/) — The yearly survey of web game developers is taking answers. (not read: fetch limit)

### Demos and games

- [Verity engine](https://codepen.io/oathanrex/full/WbGOOxQ) — A CodePen engine demo. (not read: fetch limit)
- [Circle pattern animation lighten](https://codepen.io/inclushe/full/OPWreWR) — A CodePen animated circle pattern. (not read: fetch limit)
- [Dweet of the week: plastic](https://www.dwitter.net/d/36125) — A 140-character canvas animation. (not read: fetch limit)
- [LittleJS Arcade](https://killedbyapixel.github.io/LittleJSArcade/) — A collection of games built with the LittleJS engine, playable in the browser. (not read: fetch limit)

## Packages and tools

- [three](https://www.npmjs.com/package/three) — Three.js 3D library; the tutorial uses its TSL shading language on WebGPU · area: frontend-ui
- [Open SA](https://github.com/AlexSergey/opensa) — WebGPU engine compatible with RenderWare (GTA San Andreas) assets · area: frontend-ui
- [Defold](https://defold.com/) — Free cross-platform game engine; 1.13.1 released · area: frontend-ui
- [Godot](https://godotengine.org/) — Open-source game engine with rising adoption · area: frontend-ui
- [LittleJS](https://github.com/KilledByAPixel/LittleJS) — Tiny JavaScript game engine behind the LittleJS Arcade · area: frontend-ui

## Worth learning next

- WebGPU and TSL basics: how node-based shaders in Three.js compile to WGSL.

## Source

- Issue on the web: https://gamedevjsweekly.pages.dev/659
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a02a6a7714fc13f)
