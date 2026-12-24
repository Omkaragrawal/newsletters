---
title: "My daughter asked if developers used to write code by hand, but it was the follow-up question that surprised me. | DEV Digest"
source: "DEV Community"
date: 2026-06-15
topic: engineering-career
tags: [ai-era, backpressure, load-testing, community-digest]
link: ""
gmail_thread: "19ecc60803714762"
---

## Summary

A DEV Community digest led by a Google AI post on software development moving from hand-written syntax to AI power tools, where the hard part becomes conceptualising what to build. The most useful technical item is a post on adaptive backpressure in load-testing tools. The rest are community threads, Google I/O writing-challenge winners and a solstice game.

## Key takeaways

- As AI writes the syntax, the scarce skill moves to framing problems and concepts, which also lowers the barrier for new builders.
- Closed-model load tests (a fixed pool of virtual users waiting on responses) can create artificial deadlocks during latency spikes; an open model that decouples request generation from waiting, with adaptive local throttling, keeps the target stable and gives more goodput with less memory.
- Google I/O 2026 write-ups flag the AppFunctions API for agents, a Managed Agents API, a Gemini CLI deprecation that needs migration, and a push toward on-device models.

## Links

- [My daughter asked if developers used to write code by hand, but it was the follow-up question that surprised me](https://dev.to/googleai/my-daughter-asked-if-developers-used-to-write-code-by-hand-but-it-was-the-follow-up-question-that-1bh8) — Reflection on coding moving from craft to automated tools and what expertise means when AI handles syntax. (not read: fetch limit)
- [Beyond Brute Force: Adaptive Backpressure in API Traffic Simulation](https://dev.to/shyam-s00/beyond-brute-force-adaptive-backpressure-in-api-traffic-simulation-2h7i) — Argues for open-model load generation with adaptive backpressure instead of closed-model virtual users that pile up during latency spikes. (not read: fetch limit)
- [Congrats to the Google I/O 2026 Writing Challenge Winners!](https://dev.to/devteam/congrats-to-the-google-io-writing-challenge-winners-1364) — Winning posts on AppFunctions, the Managed Agents API, migrating off the deprecated Gemini CLI and Gemini 3.5 Flash in production. (not read: fetch limit)
- [Meme Monday](https://dev.to/ben/meme-monday-14pc) — Weekly community humour thread. (not read: fetch limit)
- [Letters to Tomorrow: A June Solstice Game](https://dev.to/hemapriya_kanagala/letters-to-tomorrow-a-june-solstice-game-about-the-things-we-carry-into-tomorrow-1lnf) — Small narrative web game built for a community challenge. (not read: fetch limit)
- [What was your win this week?](https://dev.to/devteam/what-was-your-win-this-week-4k11) — Weekly thread for sharing wins. (not read: fetch limit)
- [What are your goals for the week? #183](https://dev.to/jarvisscript/what-are-your-goals-for-the-week-183-2hp3) — Weekly goal-setting thread. (not read: fetch limit)

## Worth learning next

- Read up on open vs closed workload models in load testing (k6 arrival-rate executors, coordinated omission) before your next API performance test.
- Check whether your Node.js services apply backpressure on outbound calls during latency spikes.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ecc60803714762)
