---
title: "The up to 8x faster Rust port of TypeScript"
source: "JavaScript Weekly"
date: 2026-10-20
topic: nodejs
tags: [javascript-weekly, typescript, rust, security-releases, nodejs-releases, testing]
link: "https://javascriptweekly.com/issues/807"
---

## Summary

Issue #807 of JavaScript Weekly leads with tsrs, an experimental Rust port of the Go-based TypeScript 7 compiler from Cloudflare and VoidZero, which claims up to 8x the speed of TypeScript 7.0, runs in WebAssembly and is heading into Oxc. It also covers two critical Next.js remote-code-execution fixes, upcoming Node.js security releases, and new Node.js versions. Articles include Miro's move of about 70,000 tests from Jest to Vitest with AI agents, and a Zod 3 to 4 upgrade that cut worker CPU by a third. Tool releases include Chokidar 6.0 and p-queue 10.0.

## Key takeaways

- tsrs is experimental but usable via `npx tsrs`; one early adopter reports typecheck time dropping from 80 seconds to 7.
- Next.js patched two critical RCE flaws (in `use cache` functions via a React Server Components bug, and in the image optimizer's SVG handling); upgrade to 16.4.1 or 15.5.28, as a public proof of concept exists.
- Node.js security releases were scheduled for the 26.x, 24.x and 22.x lines, with the top issue rated high.
- Node.js 26.12 can synchronously load most ES modules and marks the config file as stable; 24.22 LTS adds `util.throttle` and `util.debounce`.
- Zod 4 cut CPU by about a third for a service doing 100 million parses a day, so validation library choice matters at high volume.
- Chokidar 6.0 checks changes against the disk before reporting them, avoiding stray events after bursts of edits; p-queue 10.0 is dependency-free and an EventTarget.

## Worth learning next

- Planning Node.js security-release upgrades across LTS lines in Docker base images
- Measuring runtime validation overhead (Zod) in hot Node.js API paths
