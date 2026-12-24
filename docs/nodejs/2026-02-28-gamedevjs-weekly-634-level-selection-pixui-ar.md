---
title: "Issue #634: Level selection screen, PixUI, and AR Templates"
source: "Gamedev.js Weekly"
date: 2026-02-28
topic: nodejs
tags: [javascript, digest, game-development, claude-code, typescript]
link: ""
gmail_thread: "19ca48e3d1bef40d"
---

## Summary

A weekly digest about building games for the web. The standout piece is Caleb Leak's experiment letting his dog "vibe code" games: random keystrokes go to Claude Code, which is told to treat them as a cryptic designer's instructions and is boxed in by guardrails and automated feedback tools. The rest: game-industry news (New York suing Valve over loot boxes, Netflix dropping its Warner Bros. bid, an indie support offer from Mellow, Enclave Games' yearly review), a Phaser + TypeScript level-selection tutorial, two tool releases (Phaser PixUI and Wonderland Engine 1.5.3), and demos and games.

## Key takeaways

- Coding agents can turn even nonsense input into working output when the harness is strong: a fixed checklist of minimum requirements (audio, WASD/arrow controls, an obstacle, a visible player) plus tools that let the agent screenshot, play-test with scripted inputs and lint files.
- The lesson carries to real work: the value moves from the prompt to the guardrails and the automated feedback loop around the agent.
- Filter the input channel before it reaches the agent (the dog setup strips Esc, Tab and other special keys), the same idea as sanitising tool inputs.
- Pixel-art UIs stay crisp across screens only with integer scaling; PixUI packages that for Phaser 4 as typed components.
- New York's suit against Valve hinges on Steam items being resellable for real money, which is what turns loot boxes into gambling under its argument.

## Links

### Articles

- [I taught my dog to vibe code games (Caleb Leak)](https://calebleak.com/posts/dog-game) — A Bluetooth keyboard feeds the dog's keystrokes through a Raspberry Pi to a small Rust app that drops special keys and forwards the rest to Claude Code; the prompt says the input comes from an eccentric designer speaking in cryptic commands, a requirements checklist keeps games playable, and tools let Claude screenshot, play-test and lint the Godot projects.
- [Mellow launches support program for indie studios](https://mellow.io/news-and-articles/mellows-support-program-for-indie-studios) — Contractor-management platform Mellow offers indie studios six months of its recruitment and contractor tools for $1 per contractor per month. (not read: fetch limit)
- [Attorney General James sues game developer for promoting illegal gambling through video games](https://ag.ny.gov/press-release/2026/attorney-general-james-sues-game-developer-promoting-illegal-gambling-through) — New York's lawsuit against Valve over loot boxes, built on Steam items being resellable for real value; the issue linked Ars Technica's coverage, which could not be resolved, so the AG's release stands in. (not read: fetch limit)
- [Enclave Games 2025 review and 2026 plans](https://enclavegames.com/blog/2026) — Andrzej Mazur's yearly review: no new games released, but the usual events and community activities ran on schedule. (not read: fetch limit)
- [Netflix isn't going to buy Warner Bros after all](https://www.pcgamer.com/movies-tv/netflix-isnt-going-to-buy-warner-bros-after-all-meaning-paramount-is-set-to-take-hbo-warner-bros-games-and-the-rest/) — Netflix left the bidding for Warner Bros. Discovery after a higher Paramount Skydance offer, so Warner Bros. Games is set to go to Paramount; the issue linked Game Developer's coverage, which could not be resolved. (not read: fetch limit)

### Tutorials

- [Build a highly customizable mobile-friendly HTML5 level selection screen (Emanuele Feronato)](https://emanueleferonato.com/2026/02/25/build-a-highly-customizable-mobile-friendly-html5-level-selection-screen-controllable-by-tap-swipe-and-mouse-wheel-written-in-typescript-and-powered-by-phaser/) — A paged level-select screen driven by tap, swipe and mouse wheel, written in TypeScript on Phaser. (not read: fetch limit)

### Tools

- [Phaser PixUI](https://phaser.io/news/2026/02/phaser-pixel-art-ui-library) — MIT-licensed UI library for Phaser 4 that keeps pixel art sharp with integer scaling and ships typed components (buttons, progress bars, text areas) via npm.
- Wonderland Engine 1.5.3 with AR templates — WebXR engine release adding augmented-reality project templates. (not read: link not resolved)

### Competitions, demos and games

- js13kGames 2025 t-shirts shipped, the OctaVase and Elevator visual demos, the café wall illusion "dweet of the week" and the game Cannon Balls are listed without descriptions. (not read: link not resolved)

## Packages and tools

- [phaser](https://www.npmjs.com/package/phaser) — HTML5 2D game framework used by the tutorial and PixUI. · area: frontend-ui
- [Phaser PixUI](https://skhoroshavin.itch.io/phaser-pixui) — Pixel-art UI component library for Phaser 4 with integer scaling. · area: frontend-ui
- [Wonderland Engine](https://wonderlandengine.com/) — WebXR/3D engine for the browser; 1.5.3 adds AR templates. · area: frontend-ui
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent driving the dog-game experiment. · area: ai-llm
- [Godot](https://github.com/godotengine/godot) — Open-source game engine the generated games were built in. · area: frontend-ui

## Worth learning next

- Building an agent harness: requirement checklists, screenshot and test tools, and linters as feedback for coding agents.
- Input sanitisation for agent tools, by analogy with filtering keystrokes before they reach the agent.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ca48e3d1bef40d)
