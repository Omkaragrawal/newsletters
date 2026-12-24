---
title: "Issue #637: Hill Climb Racing, RetroZone, and box flow system"
source: "Gamedev.js Weekly"
date: 2026-03-20
topic: nodejs
tags: [javascript, digest, game-development, phaser, webgpu]
link: ""
gmail_thread: "19d0bebaf5959450"
---

## Summary

A weekly digest about web game development. Articles: Fingersoft on porting Hill Climb Racing to the web with the Defold engine for the Poki portal, Meta Horizon Worlds dropping VR play, an EU rule on replaceable batteries that could hit Nintendo, the history of Monopoly's anti-landlord original, and a debate on AI in game narrative. A tutorial builds a mobile virtual joystick for Phaser. Tools: RetroZone (CRT and vector display effects for Phaser) and Mystral Native.js (a native WebGPU JavaScript runtime on SDL3), plus demos, two videos and a game. All links in the mail are tracking redirects and the fetch budget was used up, so items were found by search where possible and not opened.

## Key takeaways

- A native WebGPU runtime for JavaScript (Mystral Native.js, built on SDL3) lets web-API game code ship as a desktop binary without Electron or a browser.
- Big mobile studios now port flagship titles to web portals like Poki with lightweight engines (Defold) to reach players with no install step.
- Touch controls are a design problem on their own: a good on-screen joystick (dead zones, follow behaviour, feel) is worth packaging as a reusable plugin.
- Regulation can force hardware design changes: the EU's replaceable-battery rule for portable devices takes effect next year.

## Links

### Articles

- [Why did Fingersoft use Defold to bring Hill Climb Racing to Poki?](https://defold.com/2026/03/12/Interview-Fingersoft/) — Defold's interview with Fingersoft's Shiho Kaneko about building Hill Climb Racing Lite for the web. (not read: fetch limit)
- Meta Horizon Worlds will no longer be playable in VR (Game Developer) — Meta moves its social world to flat screens. (not read: link not resolved)
- Nintendo could be forced to shed one of its biggest anti-consumer practices (Kotaku) — The EU's replaceable-battery requirement for portable devices from next year. (not read: link not resolved)
- Parker Brothers canonized the wrong version of Monopoly (Polygon) — The Landlord's Game was meant to warn about wealth inequality; the surviving version did the reverse. (not read: link not resolved)
- The big debate: what role should AI have in video game narrative? (GamesIndustry.biz) — A games writer and an AI game creator discuss AI in storytelling. (not read: link not resolved)

### Tutorials

- [I built the best virtual joystick for PhaserJS, then went to bed](https://dev.to/cassinodev/i-built-the-best-virtual-joystick-for-phaserjs-then-went-to-bed-dig) — Renato Cassino on building an on-screen joystick for a mobile Phaser game (the issue links the Medium copy). (not read: fetch limit)

### Tools, demos, videos and games

- [RetroZone: open source retro display engine for Phaser](https://phaser.io/news/2026/03/retrozone-open-source-retro-display-engine-phaser) — CRT, scanline and vector display effects for HTML5 games. (not read: fetch limit)
- Mystral Native.js — Native WebGPU JavaScript runtime using SDL3 for desktop games. (not read: link not resolved)
- Demos Box flow system, Bioluminescence and the dweet "win95 dialog colour blank"; game Blumgi Slime. (not read: link not resolved)
- Peter Yang: Zero to shipped game with Claude Code in 20 minutes (video) — Building and shipping a small game with a coding agent. (not read: link not resolved)
- Tsoding: One formula that demystifies 3D graphics (video) — The projection maths behind 3D rendering. (not read: link not resolved)

## Packages and tools

- [Defold](https://defold.com/) — Lightweight game engine with HTML5 export, used for Hill Climb Racing Lite · area: frontend-ui
- [Phaser](https://phaser.io/) — HTML5 game framework the joystick tutorial and RetroZone target · area: frontend-ui
- [Phaser Virtual Joystick (phaser-toolkit)](https://renatocassino.github.io/phaser-toolkit/phaser-virtual-joystick) — The tutorial author's on-screen joystick for Phaser · area: frontend-ui
- [RetroZone](https://phaser.io/news/2026/03/retrozone-open-source-retro-display-engine-phaser) — Open source CRT and vector display effects engine for Phaser · area: frontend-ui

## Worth learning next

- Look at how a native WebGPU runtime maps web APIs onto SDL3, as a contrast with Node's own native-addon model.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d0bebaf5959450)
