---
title: "Issue #640: Fake 3D characters in a 2D engine, Crashcat, and Sticker Truck"
source: "Gamedev.js Weekly"
date: 2026-04-10
topic: nodejs
tags: [javascript, digest, game-development, physics, agent-memory]
link: ""
gmail_thread: "19d777bfa68830aa"
---

## Summary

A light web-game-dev issue: how games implement pausing, building a business on Roblox, Hazelight passing 50M sales, and replaying Wolfenstein 3D one-handed. The tutorial shows faking 3D characters in a 2D top-down shooter. Tools include a JavaScript physics engine (Crashcat), a file-upload security library for Node.js (Pompelmi) and an AI memory system (MemPalace), plus the YouTube Playables challenge in Gamedev.js Jam 2026. All links in the mail are Mailchimp tracking redirects, so items are summarised from the issue text.

## Key takeaways

- For backend readers the useful item is Pompelmi: scanning and validating uploaded files in Node.js before they reach storage, a common gap in upload endpoints.
- "Pausing" is rarely a single flag: games have to stop simulation, physics, audio and timers selectively while UI keeps running, which is why it gets weird.
- You can fake depth in a 2D engine by layering and offsetting sprite slices, avoiding a full 3D engine for a top-down game.
- Treating Roblox as just another distribution channel misses how its economy and audience work.

## Links

### Articles

- Video game devs explain how pausing works and sometimes it gets weird (Kotaku) — Developers explain how they stop and resume their games. (not read: link not resolved)
- How to build a real business on Roblox in 2026 (Deconstructor of Fun) — What operators miss when they treat Roblox as just another platform. (not read: link not resolved)
- Split Fiction dev Hazelight Studios accrues 50M total sales (Game Developer) — It Takes Two accounts for 30M of them. (not read: link not resolved)
- Playing Wolfenstein 3D with one hand in 2026 (Ars Technica) — Revisiting the original control scheme three decades on. (not read: link not resolved)

### Tutorials

- Creating fake 3D characters in a 2D engine (Rémi Vansteelandt's Substack) — Making a top-down shooter look somewhat 3D without a 3D engine. (not read: link not resolved)

### Competitions

- YouTube Playables challenge in Gamedev.js Jam 2026 — One of the jam's optional challenges. (not read: link not resolved)

### Tools, demos and games

- Crashcat (JavaScript physics engine), Pompelmi (file upload security for Node.js), MemPalace (an AI memory system claiming top benchmark scores); demos Pylon terrain, String theory and the dweet of the week; games Sticker Truck and Rowdle. (not read: link not resolved)

## Packages and tools

- [pompelmi](https://www.npmjs.com/package/pompelmi) — File upload scanning and validation for Node.js · area: security

## Worth learning next

- Hardening a Node.js upload endpoint: type sniffing, size limits, malware scanning and storing outside the web root.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d777bfa68830aa)
