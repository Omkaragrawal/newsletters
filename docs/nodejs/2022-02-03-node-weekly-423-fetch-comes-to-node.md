---
title: "Node Weekly #423: That's so fetch"
source: "Node Weekly"
date: 2022-02-03
topic: nodejs
tags: [node-weekly, fetch-api, npm, supply-chain-security, streams]
link: "https://nodeweekly.com/issues/423"
gmail_thread: "17ec0a5707257e77"
---

## Summary

The Fetch API landed in Node core behind an experimental flag, with hopes of it being on by default in Node 18. npm now requires two-factor auth for its top 100 maintainers, and a developer reverse-engineers Node-based malware spread on Discord. LTS updates for Node 12 and 14 (with Corepack) and Electron 17 round out the issue.

## Key takeaways

- fetch() is now in Node core behind an experimental flag, built on Undici; the aim was to enable it by default in Node 18.
- npm requires 2FA for the top 100 package maintainers as the first phase of a wider rollout to all maintainers.
- Node 14.19.0 adds Corepack (for managing Yarn and pnpm versions), ICU 70.1 and updated root certificates; 12.22.10 updates npm and time zone data.
- Malware can be shipped as a packaged Node app in a plain .exe, and its JavaScript can be recovered and analysed.
- Keep a cross-account backup of S3 assets so a compromised account can't delete both copies.
- Electron 17 moves to Chromium 98, Node 16.13.0 and V8 9.8; Commander 9.0 is a new major.

## Links

- [The Fetch API Comes to Node Core (and Why You Should Care)](https://fusebit.io/blog/node-fetch/) — Explains the experimental fetch() support that has landed in Node and why it matters. (summary from the issue)
- [How I Reversed a Node.js Malware and Found The Author](https://itnext.io/how-i-reversed-a-nodejs-malware-and-found-the-author-7dd9531b389f) — A malicious .exe shared on Discord turns out to be a packaged Node app, which the author unpacks and traces to its creator. (summary from the issue)
- [Top 100 npm Package Maintainers Now Must Use 2FA](https://github.blog/2022-02-01-top-100-npm-package-maintainers-require-2fa-additional-security/) — GitHub announces mandatory 2FA for the top 100 maintainers, with more changes coming for everyone. (summary from the issue)
- [Using Streams to Build High-Performing Node Apps](https://blog.appsignal.com/2022/02/02/use-streams-to-build-high-performing-nodejs-applications.html) — Guide to using Node's stream module to handle data more efficiently. (summary from the issue)

### In brief

- [Node 12.22.10](https://nodejs.org/en/blog/release/v12.22.10/) — Node 12 LTS release with npm and time zone data updates. (summary from the issue)
- [Node 14.19.0](https://nodejs.org/en/blog/release/v14.19.0/) — Node 14 LTS release adding Corepack, ICU 70.1 and updated root certificates. (summary from the issue)
- [Azure App Service Node.js version policy (Windows)](https://techcommunity.microsoft.com/t5/apps-on-azure-blog/windows-azure-app-service-nodejs-version/ba-p/3102319) — Clarifies which Node versions Azure App Service on Windows supports and for how long. (summary from the issue)
- [V8 release v9.9](https://v8.dev/blog/v8-release-99) — Upcoming V8 release focused mainly on Intl improvements. (summary from the issue)

### Articles

- [Securing AWS S3 Assets with Cross-Account Backups](https://pawelurbanek.com/s3-secondary-backup) — Advice on keeping a secondary backup of S3 app assets in a separate AWS account. (summary from the issue)
- [I Built a Blog with RemixJS so You Don't Have To](https://blog.openreplay.com/i-built-a-blog-with-remixjs-so-you-don-t-have-to-you-re-welcome) — First impressions of Remix as a full-stack framework from building a blog. (summary from the issue)
- [Create a Harry Potter API with Express, MySQL, and PlanetScale](https://planetscale.com/blog/create-a-harry-potter-api-with-node-js-express-mysql-and-planetscale) — Tutorial building an Express API on MySQL, showcasing PlanetScale but usable with any MySQL database. (summary from the issue)

### Code & Tools

- [Electron 17 Released](https://www.electronjs.org/blog/electron-17-0) — Electron 17 upgrades to Chromium 98, Node 16.13.0 and V8 9.8. (summary from the issue)
- [Commander 9.0](https://github.com/tj/commander.js) — New major of the long-running library for building Node command-line interfaces. (summary from the issue)
- [InkPaint](https://github.com/drawcall/inkpaint) — Lightweight canvas graphics library derived from Pixi.js for server-side image generation. (summary from the issue)
- [Prisma 3.9.0 Released](https://github.com/prisma/prisma/releases/tag/3.9.0) — Release notes for this version of the Prisma ORM. (summary from the issue)
- [Traverson](https://github.com/traverson/traverson) — Client for navigating hypermedia (HATEOAS) APIs from Node and browsers. (summary from the issue)
- [serialog](https://www.npmjs.com/package/serialog) — Small package that logs a serial device's output. (summary from the issue)
- [ssh2 v1.6](https://github.com/mscdex/ssh2) — Pure-JavaScript SSH2 client and server modules for Node. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; experimental fetch() in core, plus LTS releases 14.19.0 (with Corepack) and 12.22.10. · area: runtime
- [undici](https://www.npmjs.com/package/undici) — HTTP client that powers Node's built-in fetch(). · area: http-networking
- [Corepack](https://www.npmjs.com/package/corepack) — Manages package manager versions such as Yarn and pnpm; now bundled with Node 14.19.0. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Registry now requires 2FA for its top 100 maintainers. · area: security
- [V8](https://v8.dev/) — JavaScript engine; 9.9 focuses on Intl. · area: runtime
- [Remix](https://remix.run/) — Full-stack React framework reviewed by building a blog. · area: web-frameworks
- [PlanetScale](https://planetscale.com/) — Serverless MySQL platform used in the Express tutorial. · area: databases-orms
- [Express](https://www.npmjs.com/package/express) — Web framework used in the Harry Potter API tutorial. · area: web-frameworks
- [Electron](https://www.electronjs.org/) — Desktop app framework; 17 moves to Chromium 98 and Node 16.13.0. · area: frontend-ui
- [commander](https://github.com/tj/commander.js) — CLI argument library; 9.0 released. · area: cli-terminal
- [inkpaint](https://github.com/drawcall/inkpaint) — Server-side canvas graphics library. · area: utilities
- [prisma](https://github.com/prisma/prisma) — ORM for Node and TypeScript; 3.9.0 released. · area: databases-orms
- [traverson](https://github.com/traverson/traverson) — Hypermedia API client. · area: http-networking
- [serialog](https://www.npmjs.com/package/serialog) — Logs serial device output. · area: utilities
- [ssh2](https://github.com/mscdex/ssh2) — SSH2 client and server in pure JavaScript; 1.6 released. · area: http-networking

## Worth learning next

- How Node's built-in fetch() differs from node-fetch and axios (streams, errors, keep-alive).
- Corepack and pinning a package manager version in packageManager.
- Backpressure and pipeline() when building stream-based services.

## Source

- Issue on the web: https://nodeweekly.com/issues/423
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17ec0a5707257e77)
