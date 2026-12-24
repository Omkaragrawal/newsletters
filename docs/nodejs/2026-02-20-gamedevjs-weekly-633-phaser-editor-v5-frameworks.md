---
title: "Issue #633: Phaser Editor v5 Beta, 3 web game frameworks, and Three.js Descent"
source: "Gamedev.js Weekly"
date: 2026-02-20
topic: nodejs
tags: [javascript, digest, game-development, open-source, ai-coding-agents]
link: ""
gmail_thread: "19c7b5a68637b8e2"
---

## Summary

A weekly digest on web game development. The most relevant item for engineers outside games is that Godot maintainer Rémi Verschelde says low-quality, LLM-generated pull requests ("AI slop") are overwhelming the open-source engine's reviewers. Other articles cover productivity games as a Steam niche, Sony shutting down remake studio Bluepoint Games (about 70 jobs), and a RAM shortage making the Steam Deck only intermittently available. There is a Phaser tutorial on perimeter movement with rotating gravity without a physics engine, the Phaser Editor v5 beta, an AI spritesheet generator, a video comparing three web game frameworks (Kaplay, Phaser, Excalibur), a 64 KB shooter, and a Three.js remake of Descent.

## Key takeaways

- AI-generated pull requests are now a real maintenance cost for open-source projects: maintainers report the review load as draining, which pushes projects toward contribution policies such as disclosure rules, stricter templates or human-authored-only requirements.
- If you use coding agents to contribute upstream, read the project's AI policy, test locally and explain the change yourself; unexplained agent PRs get closed and hurt your reputation.
- Movement along a shape's perimeter with gravity that changes direction per side can be done with simple geometry (track the current edge, rotate at corners, flip the gravity vector) instead of a physics engine.
- For picking a browser game framework, Kaplay, Phaser and Excalibur differ mainly in API style and how much they give you out of the box; a side-by-side build of the same small game is the fastest way to choose.

## Links

### Articles

- The rise of productivity games on Steam (Over Powered Game Marketing) — What a niche but strong subgenre of focus and productivity games teaches about positioning on Steam. (not read: link not resolved)
- [Godot maintainers struggle with "draining and demoralizing" AI slop submissions (The Register)](https://www.theregister.com/2026/02/18/godot_maintainers_struggle_with_draining/) — Coverage of the Godot maintainer's complaint, also reported by Game Developer (the issue's original link), about the flood of LLM-generated pull requests. (not read: fetch limit)
- Remake specialist Bluepoint Games shut down by Sony (GamesIndustry.biz) — Sony closed the studio behind several remakes and co-developer of God of War Ragnarök, with about 70 job losses, blaming a tough industry environment. (not read: link not resolved)
- RAM shortage hits Valve's Steam Deck, now available "intermittently" (Ars Technica) — Memory supply problems are limiting stock of Valve's four-year-old handheld. (not read: link not resolved)

### Tutorials

- Simulating rotating gravity and perimeter-based movement like in Be Brave, Barb with Phaser, without any physics engine (Emanuele Feronato) — A character walks around the outside of floating shapes, rotates at corners and has gravity follow the side it is attached to. (not read: link not resolved)

### Tools

- Phaser Editor v5 Beta — New major version of the visual editor for Phaser games. (not read: link not resolved)
- AutoSprite — AI tool that generates spritesheets. (not read: link not resolved)

### Resources

- A paper-style map for OpenMW and a Humble RPG bundle of Fallout tabletop books. (not read: link not resolved)

### Demos, videos and games

- Memento mori, Knight murmurations and the dweet of the week (color waves) — Small creative-coding demos in the browser. (not read: link not resolved)
- JSLegendDev: I tried 3 web game frameworks (Kaplay, Phaser, Excalibur) so you don't have to — Video comparison of three JavaScript game frameworks. (not read: link not resolved)
- Daivuk: How I made a shooter game in 64 KB — Video on size-constrained game development. (not read: link not resolved)
- Three.js Descent — A browser remake of the classic 6DOF shooter built on Three.js. (not read: link not resolved)

## Packages and tools

- [phaser](https://www.npmjs.com/package/phaser) — HTML5 2D game framework for the browser; Phaser Editor v5 entered beta. · area: frontend-ui
- [kaplay](https://www.npmjs.com/package/kaplay) — JavaScript game library (successor to Kaboom.js) compared in the framework video. · area: frontend-ui
- [excalibur](https://www.npmjs.com/package/excalibur) — TypeScript 2D game engine for the web. · area: frontend-ui
- [three](https://www.npmjs.com/package/three) — 3D library for WebGL and WebGPU, used for the Descent remake. · area: frontend-ui

## Worth learning next

- Writing a CONTRIBUTING policy for AI-assisted contributions in your own repos (disclosure, tests required, maintainers may close without review).
- Basic 2D vector maths (rotation, normals) behind gravity and movement tricks like the Phaser tutorial.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c7b5a68637b8e2)
