---
title: "Issue #638: Wonderland Engine 1.6, Phaser 4 RC 7, and TypeScript 6.0"
source: "Gamedev.js Weekly"
date: 2026-03-27
topic: nodejs
tags: [javascript, digest, game-development, phaser, typescript]
link: ""
gmail_thread: "19d2f461f91087f6"
---

## Summary

Gamedev.js Weekly #638 covers web game development news and tools. Articles include the backlash against NVIDIA's DLSS 5 generative "glow-ups", the bankruptcy order against the organiser of the Reboot Develop conference, Fortnite's return to Google Play after Epic and Google settled, and a veteran game composer's struggle to find work as AI hits audio production. The tutorial is GDevelop's guide to finite state machines, and the tools section lists Wonderland Engine 1.6.0 (meshlets and SSAO), Phaser 4 Release Candidate 7 (light, noise and colour features) and the TypeScript 6.0 release.

## Key takeaways

- TypeScript 6.0 shipped (announced 23 March 2026), the last JavaScript-based release before the Go-native compiler line, so it is the version to move to before the bigger jump.
- A finite state machine (one state variable plus transitions) keeps player and enemy logic manageable as behaviours multiply; the same pattern helps any backend workflow with many statuses.
- Phaser 4 is near release: RC 7 adds lighting, noise and colour features on the new renderer.
- Generative frame tech such as DLSS 5 changes how a game looks, not just its resolution, and players pushed back hard against the altered art.

## Links

### Articles

- [Gamers react with overwhelming disgust to DLSS 5's generative AI glow-ups](https://gamedev.net/news/2267-gamers-react-with-overwhelming-disgust-to-dlss-5s-generative-ai-glow-ups/) — Kyle Orland's Ars Technica piece (syndicated copy found by search) on NVIDIA's frame-generation tech going beyond upscaling to restyle scenes, and the negative reaction. (not read: fetch limit)
- Organiser of Reboot Develop issued with bankruptcy order (GamesIndustry.biz) — The Dubrovnik venue confirms the Croatian developer conference won't return in 2026. (not read: link not resolved)
- Fortnite back on Google Play worldwide after Epic and Google settle (Game Developer) — The settlement came in early March, months after a court questioned its terms. (not read: link not resolved)
- Deus Ex and Unreal composer has sent 50 resumes for one interview in a year (PC Gamer) — On the job market for game composers as AI changes audio production. (not read: link not resolved)

### Tutorials

- [How to handle complex logic in GDevelop 5: the finite state machine](https://wiki.gdevelop.io/gdevelop5/tutorials/finite_state_machine/) — GDevelop's guide to structuring player, enemy and other object logic as a state machine. (not read: fetch limit)

### Tools

- Wonderland Engine 1.6.0: meshlets and SSAO — New release of the WebXR/WebGL engine adding meshlet rendering and screen-space ambient occlusion. (not read: link not resolved)
- [Phaser v4 Release Candidate 7](https://phaser.io/news/2026/03/phaser-v4-release-candidate-7) — The seventh RC of Phaser 4, focused on light, noise and colour features. (not read: fetch limit)
- [Announcing TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6.0/) — Microsoft's release post for TypeScript 6.0. (not read: fetch limit)

### Demos and games

- Demos Geeko-swaying, Dark cubes reflections and the dweet of the week (3D gears); games Scores and Piroot. (not read: link not resolved)

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — TypeScript compiler; 6.0 released. · area: build-tooling
- [phaser](https://www.npmjs.com/package/phaser) — HTML5 game framework; v4 RC 7 adds light, noise and colour features. · area: frontend-ui
- [Wonderland Engine](https://wonderlandengine.com/) — Web-based 3D/WebXR engine; 1.6.0 adds meshlets and SSAO. · area: frontend-ui
- [GDevelop](https://gdevelop.io/) — No-code/low-code game engine with HTML5 export. · area: frontend-ui

## Worth learning next

- Read the TypeScript 6.0 deprecations and turn them on in a Node.js project before TypeScript 7.
- Model an order or payment lifecycle in a backend as an explicit state machine (for example with XState) instead of scattered status checks.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d2f461f91087f6)
