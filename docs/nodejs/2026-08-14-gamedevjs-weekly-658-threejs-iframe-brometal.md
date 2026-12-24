---
title: "Issue #658: Shipping Three.js into an iframe, js13kGames 2026 started, and BroMetal"
source: "Gamedev.js Weekly"
date: 2026-08-14
topic: nodejs
tags: [javascript, digest, game-development, webgl, webgpu]
link: "https://gamedevjsweekly.pages.dev/658"
gmail_thread: "1a0005bfdb39bbc1"
---

## Summary

A web game development digest. The standout is a tutorial on eleven things that broke when shipping two Three.js games into third-party iframes with no bundler or build step, covering WebGL context probing, tone mapping, shader units, touch handling and cache-busting ES module imports. The articles are game-industry business (Unity's record quarter on AI-driven ad tooling, Coffee Stain's results, the Fallout 3 remaster) and a PC Gamer piece on static recompilation of retro games. js13kGames 2026 has started, and BroMetal offers a 2 KB WebGPU runtime for the 13 KB limit; the rest is jams, demos and games.

## Key takeaways

- Without a bundler, cache-busting must cover the whole import graph: put the same `?v=` key on every relative import and bump them together, or browsers mix old and new modules into a half-updated release.
- Probe WebGL support on a throwaway canvas and call `loseContext()` afterwards; probing on the real canvas locks its context type.
- In an embeddable iframe, scope `touch-action: none` to the game surface and only during play, or the host page can't scroll.
- Flush queued input on every state transition so one key press doesn't both start a run and trigger an action.
- Static recompilation turns a retro game's original code into native PC code instead of emulating the console, which runs well on modest hardware and makes features like high frame rates and ultrawide support possible.
- Unity's Grow Solutions (ads and user acquisition with Vector AI) rose 35% to $389 million in Q2 and drove total revenue to $546 million, its best quarter since listing.

## Links

### Articles

- [Unity records "best quarter in history" following continued success of Vector AI](https://www.gamesindustry.biz/unity-records-best-quarter-in-history-following-continued-success-of-vector-ai) — Revenue up 24% to $546 million and net loss down to $23 million from $107 million; Grow Solutions rose 35% to $389 million on the Unity Ads Network and Vector AI-assisted user acquisition (read via a gamedev.net summary; the original site blocked fetching).
- [Fallout 3 dev excited for the remaster because the original game's visuals were "100 percent not what we intended"](https://kotaku.com/fallout-3-dev-excited-for-the-remaster-because-the-original-games-visuals-were-100-percent-not-what-we-intended-2000721988) — A former Bethesda artist recalls caps on light counts, small textures and constant memory budgeting, and hopes the remaster finally matches the original vision.
- [Coffee Stain bullish despite underperformance of Deep Rock Galactic spinoff](https://www.gamedeveloper.com/business/coffee-stain-bullish-despite-underperformance-of-deep-rock-galactic-spinoff) — Q1 net sales rose 37% to SEK 253 million on console Satisfactory, Roblox and mobile brought SEK 36 million (SEK 20 million from Welcome to Bloxburg), Rogue Core launched below expectations, and the Fellowship team shrinks from 35 to 15.
- [If you're not paying attention to retro game recompilations, you're missing the most exciting thing in gaming right now](https://www.pcgamer.com/gaming-industry/if-youre-not-paying-attention-to-retro-game-recompilations-youre-missing-the-most-exciting-thing-in-gaming-right-now/) — Explains static recompilation and names N64 Recompiled, ReXGlue (Xbox 360) and RecompOne (PlayStation), plus fan ports such as Ship of Harkinian and DK64: Recompiled.

### Tutorials

- [No build step, no bundler: 11 things that broke shipping Three.js into an iframe](https://dev.to/kentog751/no-build-step-no-bundler-11-things-that-broke-shipping-threejs-into-an-iframe-2292) — Eleven bugs and fixes from vendoring Three.js r185 into native ES modules: probe WebGL on a spare canvas, use `NoToneMapping` for stylised colours, remember `gl_PointSize` is world units over depth, use a `HemisphereLight`, bake colour variation into vertices, fade additive light shafts, scope `touch-action`, version every import, force one update after resets, flush input on state changes, and replace the deprecated `PCFSoftShadowMap`.

### Events and competitions

- [The Poki Party at Gamescom 2026](https://www.eventbrite.nl/e/the-poki-party-gamescom-2026-tickets-1995672397864) — A web-games party in Cologne on 26 August 2026, already sold out.
- [js13kGames 2026 has started](https://js13kgames.com/2026/blog/competition-has-started) — The fifteenth edition of the month-long jam where the whole web game must fit in a 13 KB zip.
- [Craftpix Indie Jam #1-2026](https://itch.io/jam/craftpix-indie-jam-1-2026) — A roughly 12-day jam in early September requiring at least one Craftpix asset, banning AI-generated content and asking for a browser-playable build, with prizes for the top five.

### Tools

- [BroMetal for js13k](https://brometal.dev/js13k) — A 2 KB WebGPU runtime whose shaders are written in typed TypeScript and compiled to WGSL ahead of time, leaving about 10 KB for the game.
- [Sprite Fusion pixel art generator](https://www.spritefusion.com/pixel-art-generator) — AI pixel-art generator and editor for sprites, animations and 8-direction sets from 16x16 to 128x128; paid plans, with a free normal-map generator.

### Demos and games

- [Strings](https://codepen.io/shubniggurath/full/ZYpjorm) — A CodePen string-physics simulation.
- [Celestial transmutation](https://codepen.io/VoXelo/full/yygKOVy) — Four planets morphing into each other with shader effects and volumetric particles.
- [Dweet of the week: abstract forest](https://www.dwitter.net/d/36106) — A 140-character canvas animation.
- [The Sole Surviving Sanitation Specialist of the Blue Giant](https://deathray.itch.io/blue-giant-sanitation-low-rez) — A 64x64 LowRez Jam 2026 game built with LittleJS about power-washing a spaceship and buying upgrades.
- [Snail Walk](https://snailwalk.app/) — A mobile fitness game where your real daily steps keep you ahead of a giant snail.

## Packages and tools

- [three](https://www.npmjs.com/package/three) — Three.js 3D library; the tutorial vendors r185 without a bundler · area: frontend-ui
- [BroMetal](https://github.com/ericdrowell/brometal) — 2 KB WebGPU runtime with TypeScript shaders compiled to WGSL, aimed at js13k · area: frontend-ui
- [LittleJS](https://github.com/KilledByAPixel/LittleJS) — Tiny JavaScript game engine used for the featured LowRez game · area: frontend-ui
- [Sprite Fusion](https://www.spritefusion.com/pixel-art-generator) — AI pixel-art and sprite generator · area: ai-llm

## Worth learning next

- Cache-busting and versioning native ES modules served without a bundler (import maps, hashed file names).
- WebGPU basics and how WGSL compares with GLSL.

## Source

- Issue on the web: https://gamedevjsweekly.pages.dev/658
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0005bfdb39bbc1)
