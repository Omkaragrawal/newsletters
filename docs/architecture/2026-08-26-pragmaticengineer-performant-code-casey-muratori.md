---
title: "Why performant code matters (but gets widely ignored), with Casey Muratori"
source: "The Pragmatic Engineer"
date: 2026-08-26
topic: architecture
tags: [performance, cpu, clean-code, tdd, profiling, game-development]
link: "https://newsletter.pragmaticengineer.com/p/why-performant-code-matters-but-gets"
gmail_thread: "1a03ed54a18bcf69"
---

## Summary

A podcast episode with Casey Muratori (game developer, founder of Molly Rocket, creator of Handmade Hero and the Computer, Enhance performance course) on why software performance matters to businesses yet keeps getting dismissed. The email lists twelve takeaways: why profiler-driven tuning finds only a local optimum, why performance has to be designed in, which few CPU concepts are enough to reason about speed, why reading assembly is worth it, his critiques of "clean code" and test-first design, and history from Microsoft's games group and the game industry, plus why he writes code by hand rather than with AI.

## Key takeaways

- Start optimisation from what the hardware can theoretically do and close the gap to it; profile-then-tweak-hotspots only finds a local minimum, and the best optimisers he worked with always began from the theoretical limit.
- "Premature optimisation is the root of all evil" is often used as an excuse: if performance isn't considered in the architecture, later work can only fix hotspots, and architectural slowness needs a rewrite.
- Three pillars are enough to judge a CPU: how data moves in and out (load/store units, L1 to L3 caches), how instructions flow (branch prediction, instruction cache), and execution-unit scheduling (throughput per operation type).
- Learn to read (not write) assembly; about 20 to 30 instructions cover most of what you'll see.
- Tests should be a cost/benefit decision per project, not a default that drives the design; and received programming wisdom deserves to be tested against real results before it's followed.
- Performance can win markets even when enterprise buyers rank cost, compliance and features first: File Pilot and the Blick video editor are cited as products growing because they're fast.
- Game industry lessons: licensable engines (Unity, Unreal) plus Steam flooded the market and killed organic discovery, a preview of what AI may do to software; and since graphics no longer date games, new releases compete with nine-year-old ones.

## Links

### Referenced pieces

- [Computer, Enhance (Casey Muratori's Substack)](https://substack.com/@cmuratori) — Casey's performance-focused publication, home of his "Performance Excuses Debunked" article cataloguing evidence from large software companies that speed affects revenue. (not read: fetch limit)
- [TDD, AI agents and coding with Kent Beck](https://newsletter.pragmaticengineer.com/p/tdd-ai-agents-and-coding-with-kent) — Earlier Pragmatic Engineer episode, the counterpoint on test-driven development and AI agents. (not read: fetch limit)
- [Python, Go, Rust, TypeScript and AI with Armin Ronacher](https://newsletter.pragmaticengineer.com/p/python-go-rust-typescript-and-ai) — Earlier episode on language trade-offs and AI-assisted coding. (not read: fetch limit)
- [Napkin math](https://github.com/sirupsen/napkin-math) — Simon Eskildsen's reference numbers and method for estimating system performance from first principles, tied to the issue's "napkin math" deepdive. (not read: fetch limit)

### History mentioned in the episode

- [WinG](https://en.wikipedia.org/wiki/WinG) — Chris Hecker's unofficial Microsoft library for fast screen drawing on Windows, a forerunner of DirectX. (not read: fetch limit)
- [DirectX](https://en.wikipedia.org/wiki/DirectX) — Microsoft's multimedia and GPU rendering APIs for games, whose founders had tested WinG. (not read: fetch limit)
- [Chris Hecker's website](https://www.chrishecker.com/Homepage) — Home page of WinG's creator. (not read: fetch limit)
- [Eric Engstrom](https://en.wikipedia.org/wiki/Eric_Engstrom) — One of the DirectX founders. (not read: fetch limit)
- [Alex St. John](https://en.wikipedia.org/wiki/Alex_St._John) — Another DirectX co-founder at Microsoft. (not read: fetch limit)
- [Todd Laney on Tumblr](https://toddla.tumblr.com) — Blog of a Microsoft graphics engineer from that era. (not read: fetch limit)
- [Digital Equipment Corporation](https://en.wikipedia.org/wiki/Digital_Equipment_Corporation) and [VAX 9000](https://en.wikipedia.org/wiki/VAX_9000) — Minicomputer maker and its high-end mainframe, from the early-computing part of the talk. (not read: fetch limit)
- [Doom](https://en.wikipedia.org/wiki/Doom_(franchise)), [Wolfenstein 3D](https://en.wikipedia.org/wiki/Wolfenstein_3D) and [id Software](https://www.idsoftware.com) — Games and studio that set the bar for fast software rendering on PCs. (not read: fetch limit)
- [Ken Silverman's website](https://advsys.net/ken) — Home of the Build engine author, another performance-focused engine programmer. (not read: fetch limit)
- [Ron Gilbert](https://en.wikipedia.org/wiki/Ron_Gilbert), [Humongous Entertainment](https://en.wikipedia.org/wiki/Humongous_Entertainment) and [The Secret of Monkey Island](https://en.wikipedia.org/wiki/The_Secret_of_Monkey_Island) — Adventure-game designer, his studio and his best-known game, from Casey's early career. (not read: fetch limit)
- [Dungeon Siege](https://en.wikipedia.org/wiki/Dungeon_Siege), [Thief: The Dark Project](https://en.wikipedia.org/wiki/Thief:_The_Dark_Project), [Death Rally](https://en.wikipedia.org/wiki/Death_Rally) and [Bullfrog Productions](https://en.wikipedia.org/wiki/Bullfrog_Productions) — Games and studio cited when discussing studio-built engines as core IP. (not read: fetch limit)
- [Grand Theft Auto V](https://www.rockstargames.com/gta-v) and [GTA Online](https://www.rockstargames.com/gta-online) — Long-lived titles used to explain why new games compete with old ones and why GTA 6 takes so long. (not read: fetch limit)
- [Fortnite](https://www.fortnite.com), [Minecraft](https://www.minecraft.net) and [Roblox](https://www.roblox.com) — Platform games that keep players for years, part of the same point. (not read: fetch limit)

## Packages and tools

- [Bun](https://bun.com) — Fast JavaScript runtime and toolkit, mentioned as a performance-driven success. · area: runtime
- [npm](https://www.npmjs.com) — The npm registry and CLI, mentioned in the same discussion. · area: build-tooling
- [File Pilot](https://filepilot.tech) — Fast next-generation file explorer gaining users on performance. · area: utilities
- [Unreal Engine](https://www.unrealengine.com) — Licensable game engine; Casey's point is he'd just use it if he only wanted output. · area: frontend-ui
- [RAD Game Tools](https://www.radgametools.com) — Maker of performance-focused game middleware. · area: utilities
- [Molly Rocket](https://mollyrocket.com) — Casey's company, behind Handmade Hero. · area: utilities

## Worth learning next

- CPU caches and memory access patterns, and how they show up in Node.js (V8 hidden classes, array layout, avoiding megamorphic call sites).
- Napkin-math estimates for backend services: expected throughput of a Postgres query, a Kafka partition or a Node.js event loop before you profile.
- Reading V8's generated code (`--print-opt-code`) or Linux `perf` output as a first step into assembly.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/why-performant-code-matters-but-gets
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a03ed54a18bcf69)
