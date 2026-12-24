---
title: "Issue #642: SameGame, floaties, and GOTO Town"
source: "Gamedev.js Weekly"
date: 2026-04-24
topic: nodejs
tags: [javascript, digest, game-development, typescript]
link: ""
gmail_thread: "19dbf414f934ac75"
---

## Summary

A weekly digest about building games for the web. The one tutorial is Emanuele Feronato's SameGame for Phaser 4, built on a headless TypeScript engine class kept separate from rendering. The rest is industry news (the Super Mario Galaxy movie passing $755M, Microsoft's Advanced Shader Delivery to remove shader-compilation waits on PC, a tariff-refund lawsuit against Nintendo, a Guardian column on the BAFTA game awards), two game jams, tool releases (Defold 1.12.3, Construct 3 r478, an AI bitmap-font generator), demos and a game.

## Key takeaways

- Keep game rules in a headless, framework-free TypeScript class and let Phaser only render it; the same engine can then be tested, reused or ported without touching the UI.
- Microsoft's Advanced Shader Delivery ships precompiled shaders so PC games can skip the "compiling shaders" wait and get console-like load times.
- Phaser's create-game scaffolding plus an upgrade to Phaser 4 is a quick way to start a new HTML5 game from a template.

## Links

### Articles

- Super Mario Galaxy Movie surpasses $755m globally (GamesIndustry.biz) — The film became 2026's top grosser and pushed the Mario animated franchise past $2 billion. (not read: link not resolved)
- [Microsoft is working to eliminate PC gaming's "compiling shaders" wait times](https://gamedev.net/news/2150-microsoft-is-working-to-eliminate-pc-gamings-compiling-shaders-wait-times/) — Advanced Shader Delivery precompiles shaders for console-like load times across PC hardware; the issue linked Ars Technica's story, and this is a syndicated copy found by search. (not read: fetch limit)
- Nintendo is being sued by customers seeking tariff refunds (Game Developer) — Two US consumers claim Nintendo profited unfairly from tariff-driven price rises. (not read: link not resolved)
- The Bafta games awards showed me again that honouring art over commerce is a win for all (The Guardian) — Keza MacDonald on winners such as Clair Obscur and Blue Prince and why games matter beyond sales. (not read: link not resolved)

### Tutorials

- [Phaser 4 HTML5 SameGame powered by samegame-engine, a headless TypeScript class (Emanuele Feronato)](https://emanueleferonato.com/2026/04/09/phaser-4-html5-samegame-powered-by-samegame-engine-a-headless-typescript-class/) — Builds a reusable, rendering-free SameGame engine in TypeScript (on GitHub), then wires it into a Phaser 4 app scaffolded with create-game. (not read: fetch limit)

### Competitions

- Gamedev.js Jam 2026 — The newsletter's own jam, ending two days after this issue. (not read: link not resolved)
- Green Game Jam 2026 — Jam themed on environmental messages in games. (not read: link not resolved)

### Tools

- Defold 1.12.3, Construct 3 r478 and CopyPxl (an AI bitmap font generator) — Release notes and a new tool featured this week. (not read: link not resolved)

### Demos and games

- Floaties, Submerge, a "3D vase spin" dweet and GOTO Town — Browser demos and a game featured this week. (not read: link not resolved)

## Packages and tools

- [Phaser](https://www.npmjs.com/package/phaser) — HTML5 game framework; the SameGame tutorial targets Phaser 4 · area: frontend-ui
- [Defold](https://github.com/defold/defold) — Free game engine; 1.12.3 released · area: frontend-ui
- [Construct 3](https://www.construct.net/) — Browser-based no-code game engine; r478 released · area: frontend-ui

## Worth learning next

- Separate domain logic from I/O in a Node.js service the same way: a pure core class with adapters around it (hexagonal style).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dbf414f934ac75)
