---
title: "What was your win this week?! - DEV Digest"
source: "DEV Community Digest"
date: 2026-03-17
topic: engineering-career
tags: [ai-coding, career, webgpu, react, community-digest]
link: ""
gmail_thread: "19cf7e9aa21ba4c0"
---

## Summary

A DEV Community digest with a mix of career reflection and frontend engineering: what developers should do if most code becomes AI-generated, a JavaScript versus WebGPU benchmark, a piece on missing the older, more personal internet, a WeCoded story about being let go and rebuilding, and an argument for why two disliked React APIs are unavoidable.

## Key takeaways

- If AI writes most code, the risk is shipping code you don't understand: keep coding without AI sometimes, review AI output like a security auditor, and invest in system design and in writing down your reasoning.
- WebGPU beat plain JavaScript by "a couple of times" on matrix multiplication and image processing (gap grows with size) but gave almost no gain on a particle simulation; use it for large, simple parallel workloads, not general app logic.
- React's deferred state commits and effect dependency arrays follow from async rendering: uncommitted state can't be exposed safely, and effects must know their dependencies up front so they run after async values settle.

## Links

- [What was your win this week?!](https://dev.to/devteam/what-was-your-win-this-week-ilf) — DEV's weekly community thread inviting members to share something they are proud of from the week. (not read: fetch limit)
- [Meme Monday](https://dev.to/ben/meme-monday-cc9) — DEV's weekly humour thread for developer memes. (not read: fetch limit)
- [90% of Code Will Be AI-Generated — So What the Hell Do We Actually Do?](https://dev.to/harsh2644/90-of-code-will-be-ai-generated-so-what-the-hell-do-we-actually-do-2kg3) — Argues the real danger is engineers shipping code they don't understand; advises periodic AI-free coding, auditor-style review of AI output, deeper system design skills, learning how the tools work and documenting decisions, so engineers who direct AI become more valuable.
- [Why Are We Still Doing GPU Work in JavaScript? (Live WebGPU Benchmark & Demo)](https://dev.to/sylwia-lask/why-are-we-still-doing-gpu-work-in-javascript-live-webgpu-benchmark-demo-4j6i) — Benchmarks JS against WebGPU on particles, matrix multiplication and an image pipeline; WebGPU wins on the last two and the gap widens with size, but boilerplate and young browser support keep JS the default for ordinary logic.
- [I Think a Lot of Developers Are Quietly Grieving the Old Internet](https://dev.to/the_nortern_dev/i-think-a-lot-of-developers-are-quietly-grieving-the-old-internet-3d8) — Reflects on losing a messier, passion-made web to polished, engagement-optimised content that AI accelerates, and admits developers feed this by tuning their own work for reach.
- [I Was One Day Away From Quitting — And Then My Career Took An Unexpected Turn](https://dev.to/dev-in-progress/i-was-one-day-away-from-quitting-and-then-my-career-took-an-unexpected-turn-o1k) — A frontend developer let go from a job in an unfamiliar city rebuilds confidence through small projects, learning AI and sharing progress publicly.
- [Two React Design Choices Developers Don’t Like—But Can’t Avoid](https://dev.to/playfulprogramming/two-react-design-choices-developers-dont-like-but-cant-avoid-d6g) — Explains deferred state commits and effect dependency arrays as consequences of commit isolation and async dependencies, not arbitrary API choices.

## Packages and tools

- [WebGPU](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API) — Browser GPU compute and graphics API benchmarked against plain JavaScript · area: frontend-ui

## Worth learning next

- When GPU or worker-thread offload pays off versus plain JS (data size, parallelism, setup cost) — the same reasoning applies to Node worker_threads.
- Habits for reviewing AI-generated backend code: security, error paths and design fit.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cf7e9aa21ba4c0)
