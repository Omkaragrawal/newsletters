---
title: "JavaScript Weekly #812: Bundler-free npm imports in the browser"
source: "JavaScript Weekly"
date: 2026-11-25
topic: nodejs
tags: [javascript, import-maps, npm, tooling, supply-chain-security]
link: "https://javascriptweekly.com/issues/812"
---

## Summary

This week's lead is nudeps, a tool from Lea Verou and Dmitry Sharabin that lets you npm install a package and import it by name in the browser with no bundler, by generating and maintaining an import map. The rest covers JS engines vs runtimes, the TC39 agenda, runtime and tooling releases (Bun 1.4.5 security fixes, webpack 5.113, NestJS 12.6, Solid 2.0), vlt's public npm mirror, and an active campaign exploiting unpatched React/Next.js servers.

## Key takeaways

- nudeps (`npx nudeps install` plus an import map script tag) gives bundler-like bare-specifier imports in the browser while keeping the import map up to date.
- A JavaScript engine (the language) differs from its host runtime (I/O, timers, modules); implementations draw that line in different places.
- TC39's next meeting has text imports up for stage 4, immutable ArrayBuffers for stage 3 and AbortController-based cancellation for stage 2.
- Bun 1.4.5 is a security release (HTTP/3, TLS, DNS, Zstandard) touching Bun.serve, fetch and several `node:` modules; NestJS 12.6 also shipped.
- vlt's npm mirror is now open with no account; serving slimmer package metadata reportedly cuts clean installs by 20-70%.
- Hijacked GitHub accounts are being used to exploit servers unpatched against React/Next.js flaws and publish stolen credentials; check your exposure.
- Replay Node 26 is a time-travel build of Node.js that records a run for later debugging (Linux x86-64 only).

## Worth learning next

- The TC39 cancellation proposal and how it compares with AbortController patterns in Node.js services.
- Faster CI installs with alternative registries and mirrors, and the supply-chain risks of switching.
