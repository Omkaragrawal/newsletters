---
title: "Node Weekly #411: Node v16 goes LTS"
source: "Node Weekly"
date: 2021-10-28
topic: nodejs
tags: [node-weekly, lts-releases, rust, supply-chain-security, nextjs]
link: "https://nodeweekly.com/issues/411"
gmail_thread: "17cc7f151776d05c"
---

## Summary

Node 16.13.0 makes the 16.x "Gallium" line Active LTS, and an introductory post shows how to call Rust code from Node for speed. The issue also reports the brief compromise of ua-parser-js with cryptomining malware, Next.js 12's Rust compiler and middleware, and releases of Bull 4.0, pkg 5.4 and memoize-one 6.0.

## Key takeaways

- Node 16.13.0 moves Node 16 to Active LTS; plan production upgrades to 16.
- ua-parser-js, with over 8 million weekly downloads, was briefly published with cryptomining and password-stealing malware; check lockfiles for the bad versions.
- Neon lets you write Node native modules in Rust, with a 1.0 expected soon.
- Next.js 12 adds beta middleware, React 18 support, native ESM and a Rust-based compiler for faster builds.
- git bisect binary-searches history to find the commit that introduced a bug.
- Bull 4.0 is a new major version of the Redis-backed queue; pkg 5.4 packages a Node project as a single executable.

## Links

### Top stories

- [Supercharging Node with Rust](https://yieldcode.blog/supercharge-nodejs-with-rust/) — Basic introduction to calling Rust from Node for performance, noting Neon is nearing 1.0. (summary from the issue)
- [Node v16.13.0 (LTS) Released](https://nodejs.org/en/blog/release/v16.13.0/) — Node 16 "Gallium" becomes the Active LTS line. (summary from the issue)
- [How ua-parser-js Was (Briefly) Compromised](https://portswigger.net/daily-swig/popular-npm-package-ua-parser-js-poisoned-with-cryptomining-password-stealing-malware) — The popular browser-detection package was briefly shipped with cryptomining and password-stealing malware. (summary from the issue)
- [Next.js 12 Released](https://nextjs.org/blog/next-12) — Beta middleware, React 18 support, native ESM and a Rust-powered compiler. (summary from the issue)
- [How to Do TypeScript without TypeScript](https://youtu.be/xLDVfBUgD8U?t=114) — Video asking whether full TypeScript is needed to get its benefits, with an alternative approach. (summary from the issue)
- [The Talk That Made Me Finally Understand How the Event Loop Works](https://maximorlov.com/javascript-event-loop-talk/) — Maxim Orlov on the talk that made the event loop click for him. (summary from the issue)
- [Desktop Automation with RobotJS](https://blog.zt4ff.dev/nodejs-desktop-automation-with-robotjs-but-with-a-program-that-could-get-you-hired-fired) — Using RobotJS to control the mouse and keyboard and read the screen from Node. (summary from the issue)
- [Git Bisect: Travel Through Time and Bugs](https://remimercier.com/how-to-use-git-bisect/) — Using git bisect's binary search to find the commit that introduced a bug. (summary from the issue)

### Code and tools

- [memoize-one 6.0](https://github.com/alexreardon/memoize-one/releases/tag/v6.0.0) — Memoization that caches only the latest arguments and result. (summary from the issue)
- [WildBeast](https://docs.wildbeast.guide/) — Full-featured Discord bot framework that you mostly extend. (summary from the issue)
- [WildBeast GitHub repo](https://github.com/TheSharks/WildBeast) — Source for WildBeast. (summary from the issue)
- [Commander 8.3](https://github.com/tj/commander.js) — Long-standing toolkit for Node command-line interfaces. (summary from the issue)
- [Dust.js 3.0](https://github.com/linkedin/dustjs) — LinkedIn's asynchronous templating for browser and server in a new major version. (summary from the issue)
- [reveal-md](https://github.com/webpro/reveal-md) — Builds Reveal.js presentations from Markdown files. (summary from the issue)
- [pkg 5.4.0](https://github.com/vercel/pkg) — Packages a Node project into a standalone executable. (summary from the issue)
- [Mercurius 8.8](https://github.com/mercurius-js/mercurius) — GraphQL servers and gateways on Fastify. (summary from the issue)
- [Bull 4.0](https://github.com/OptimalBits/bull) — New major release of the Redis-based job queue. (summary from the issue)

## Packages and tools

- [neon](https://www.npmjs.com/package/neon-cli) — Neon CLI for writing Node native modules in Rust. · area: runtime
- [Node.js](https://nodejs.org/) — Runtime; 16.13.0 makes Node 16 Active LTS. · area: runtime
- [ua-parser-js](https://www.npmjs.com/package/ua-parser-js) — User-agent parser briefly compromised with malware. · area: security
- [next](https://www.npmjs.com/package/next) — Next.js 12 with middleware and a Rust compiler. · area: frontend-ui
- [robotjs](https://www.npmjs.com/package/robotjs) — Desktop automation from Node. · area: utilities
- [memoize-one](https://github.com/alexreardon/memoize-one) — Single-entry memoization; 6.0. · area: utilities
- [WildBeast](https://github.com/TheSharks/WildBeast) — Discord bot framework. · area: utilities
- [commander](https://github.com/tj/commander.js) — CLI framework; 8.3. · area: cli-terminal
- [dustjs-linkedin](https://github.com/linkedin/dustjs) — Async templating; 3.0. · area: web-frameworks
- [reveal-md](https://github.com/webpro/reveal-md) — Markdown to Reveal.js slides. · area: utilities
- [pkg](https://github.com/vercel/pkg) — Node project to executable; 5.4.0. · area: build-tooling
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL for Fastify; 8.8. · area: web-frameworks
- [bull](https://github.com/OptimalBits/bull) — Redis job queue; 4.0. · area: messaging-queues

## Worth learning next

- Writing a small native add-on in Rust with Neon or napi-rs.
- Lockfile hygiene and pinning to limit the blast radius of hijacked packages.

## Source

- Issue on the web: https://nodeweekly.com/issues/411
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17cc7f151776d05c)
